#!/usr/bin/env python3
"""0344 repro -- the page can emit a tile with spent > armies (or immobile +
spent > armies), which the bridge refuses with HTTP 400.

Two deterministic scenarios, both driven through the page's OWN code paths
(doMove -> assault -> finishAssault, then endPly -> barbarianPhase ->
barbarianAssault); only the dice are fixed so the run is repeatable.

  A  a stack fights and CAPTURES a tile (finishAssault marks the survivors
     spent), then the barbarian phase wounds that same stack after the turn
     ended -> armies drop under `spent`.
  B  a stack that was BUILT this turn (immobile = armies) is wounded by the
     barbarian phase -> immobile outlives the armies it counted.

Each scenario posts the page's own statePayload('nord') to a live bridge and
prints the status. It also posts an explicitly clamped copy of the same
position, which is what shows the refusal is caused by the count and nothing
else (pre-fix: raw 400 / clamped 200; post-fix: raw 200).

Usage: /usr/bin/python3 repro_spent_clamp.py --page-dir DIR --bridge-dir DIR
       [--port-base 8995] [--bridge-port 8771]
"""
import argparse
import functools
import http.server
import json
import os
import socket
import subprocess
import sys
import threading
import time
import urllib.error
import urllib.request

from playwright.sync_api import sync_playwright

FIXED_DICE = "() => { var q = [6, 1, 6, 1, 6, 1, 6, 1]; window.d6 = function () { return q.length ? q.shift() : 1; }; }"

# A deterministic 7x7 board: only the tiles the scenario needs carry anything.
BOARD = """() => {
  S = newState({shape: {cols: 7, rows: 7}, capitals: {nord: 'A1', ember: 'G7'}, towns: {}});
  Object.keys(S.tiles).forEach(function (id) {
    var t = S.tiles[id];
    t.owner = null; t.armies = 0; t.immobile = 0; t.spent = 0; t.militia = 0;
    t.barbarians = 0; t.camp = false; t.treasure = null; t.acquiredPly = 0;
  });
  S.tiles.A1.owner = 'nord';  S.tiles.A1.armies = 3;  S.tiles.A1.terrain = 'capital'; S.tiles.A1.capitalSide = 'nord';
  S.tiles.G7.owner = 'ember'; S.tiles.G7.armies = 4;  S.tiles.G7.terrain = 'capital'; S.tiles.G7.capitalSide = 'ember';
  S.gold = {nord: 10, ember: 10};
  S.turn = 'nord'; S.ply = 1; S.winner = null;
  S.techs = {nord: [], ember: []}; S.map = {nord: [], ember: []};
  S.fogOn = true; S.fog = {nord: ['A1', 'C2', 'C3', 'C4', 'B4'], ember: ['C4']};
  S.log = [];
}"""

SCENARIO_A = """() => {
  // C3 is Ember's 1 army; C2 is a Nord stack of 8; C4 is a barbarian camp of 4.
  S.tiles.C3.owner = 'ember'; S.tiles.C3.armies = 1;
  S.tiles.C2.owner = 'nord';  S.tiles.C2.armies = 8;
  S.tiles.C4.camp = true;     S.tiles.C4.barbarians = 4;
  var captured = doMove('nord', 'C2', 'C3', 8);
  var afterFight = {armies: S.tiles.C3.armies, spent: S.tiles.C3.spent, immobile: S.tiles.C3.immobile};
  endPly();  // the barbarian phase wounds the just-spent stack
  return {captured: captured, afterFight: afterFight,
          tile: {owner: S.tiles.C3.owner, armies: S.tiles.C3.armies,
                 spent: S.tiles.C3.spent, immobile: S.tiles.C3.immobile},
          turn: S.turn, ply: S.ply};
}"""

SCENARIO_B = """() => {
  // D4 is a Nord stack of 4 raised this turn (immobile 4); D5 is a camp of 2.
  S.tiles.D4.owner = 'nord'; S.tiles.D4.armies = 4; S.tiles.D4.immobile = 4; S.tiles.D4.spent = 0;
  S.tiles.D5.camp = true;    S.tiles.D5.barbarians = 2;
  S.fog = {nord: ['A1', 'D4', 'D5', 'E5'], ember: ['D5']};
  endPly();  // barbarians wound the stack that was built this turn
  return {tile: {owner: S.tiles.D4.owner, armies: S.tiles.D4.armies,
                 spent: S.tiles.D4.spent, immobile: S.tiles.D4.immobile},
          turn: S.turn, ply: S.ply};
}"""

PAYLOAD = """() => statePayload('nord')"""
CLAMP = """() => {
  var p = statePayload('nord');
  Object.keys(p.board).forEach(function (id) {
    var c = p.board[id];
    if (!c || typeof c.armies !== 'number') return;
    if (c.spent > c.armies) c.spent = c.armies;
    if (c.immobile + c.spent > c.armies) c.immobile = Math.max(0, c.armies - c.spent);
  });
  return p;
}"""
VIOLATIONS = """() => {
  var out = [];
  Object.keys(S.tiles).forEach(function (id) {
    var t = S.tiles[id];
    var spent = t.spent || 0, immobile = t.immobile || 0;
    if (spent > t.armies || immobile + spent > t.armies) {
      out.push({id: id, armies: t.armies, spent: spent, immobile: immobile});
    }
  });
  return out;
}"""


def free_port(start):
    p = start
    while p < start + 50:
        with socket.socket() as s:
            try:
                s.bind(("127.0.0.1", p))
                return p
            except OSError:
                p += 1
    raise RuntimeError("no free port")


def post(url, body):
    req = urllib.request.Request(url + "/games", data=json.dumps(body).encode(),
                                 headers={"Content-Type": "application/json"}, method="POST")
    try:
        with urllib.request.urlopen(req, timeout=15) as r:
            return r.status, json.loads(r.read().decode() or "{}")
    except urllib.error.HTTPError as e:
        return e.code, json.loads(e.read().decode() or "{}")


def wait_health(url, timeout=20):
    end = time.time() + timeout
    while time.time() < end:
        try:
            with urllib.request.urlopen(url + "/health", timeout=2) as r:
                if r.status == 200:
                    return True
        except Exception:
            time.sleep(0.25)
    return False


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--page-dir", required=True)
    ap.add_argument("--bridge-dir", required=True)
    ap.add_argument("--port-base", type=int, default=8995)
    ap.add_argument("--bridge-port", type=int, default=8771)
    ap.add_argument("--state-file", default="/tmp/pc0344-repro-state.json")
    args = ap.parse_args()

    page_port = free_port(args.port_base)
    handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=args.page_dir)
    httpd = http.server.ThreadingHTTPServer(("127.0.0.1", page_port), handler)
    threading.Thread(target=httpd.serve_forever, daemon=True).start()

    if os.path.exists(args.state_file):
        os.unlink(args.state_file)
    env = {"PC_BRIDGE_PORT": str(args.bridge_port), "PC_BRIDGE_STATE_FILE": args.state_file,
           "DEEPSEEK_API_KEY": "dummy", "PC_BRIDGE_RATE_PER_MIN": "600",
           "PATH": "/usr/bin:/bin:/usr/local/bin"}
    log = open("/tmp/pc0344-repro-bridge.log", "ab")
    proc = subprocess.Popen([sys.executable, "server.py"], cwd=args.bridge_dir, env=env,
                            stdout=log, stderr=subprocess.STDOUT)
    bridge = "http://127.0.0.1:%d" % args.bridge_port
    page_url = "http://127.0.0.1:%d/index.html" % page_port
    rc = 0
    try:
        if not wait_health(bridge):
            print("FAIL  bridge did not come up on " + bridge)
            return 1
        print("page:   %s (%s)" % (page_url, args.page_dir))
        print("bridge: %s (%s)" % (bridge, args.bridge_dir))
        with sync_playwright() as pw:
            browser = pw.chromium.launch()
            ctx = browser.new_context()
            p = ctx.new_page()
            errs = []
            p.on("pageerror", lambda e: errs.append(str(e)))
            p.goto(page_url + "#/play")
            p.wait_for_function("() => !!window.S || !!document.getElementById('modeBadge')", timeout=20000)
            for name, script in (("A", SCENARIO_A), ("B", SCENARIO_B)):
                p.evaluate(BOARD)
                p.evaluate(FIXED_DICE)
                out = p.evaluate(script)
                print("\nSCENARIO %s  %s" % (name, json.dumps(out, sort_keys=True)))
                viol = p.evaluate(VIOLATIONS)
                print("  payload-violating tiles after the turn: %s" % json.dumps(viol))
                raw = p.evaluate(PAYLOAD)
                code, body = post(bridge, {"game": "pocket-conquest", "mode": "juno", "state": raw})
                print("  POST raw page payload     -> HTTP %s %s" % (code, body.get("error", "")))
                clamped = p.evaluate(CLAMP)
                code2, body2 = post(bridge, {"game": "pocket-conquest", "mode": "juno", "state": clamped})
                print("  POST clamped same position -> HTTP %s %s" % (code2, body2.get("error", "")))
                if name == "A" and not out["captured"]:
                    print("  WARN  scenario A did not capture; the fight did not run as scripted")
                    rc = 1
            if errs:
                print("\npage errors: %s" % errs[:3])
                rc = 1
            browser.close()
    finally:
        httpd.shutdown()
        proc.terminate()
        try:
            proc.wait(timeout=10)
        except subprocess.TimeoutExpired:
            proc.kill()
    return rc


if __name__ == "__main__":
    sys.exit(main())

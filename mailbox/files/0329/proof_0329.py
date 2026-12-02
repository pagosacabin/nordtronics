#!/usr/bin/env python3
"""0329 proof -- the saved game carries the opponent it is against.

The failure being fixed: the save was the bare game code, so a vs Juno game
resumed as vs Computer and Ember's turns went to the built-in bot instead of the
bridge. Every check below drives the real page in Chromium; the opponent turns
are driven through the page's own functions so the check is "which endpoint did
this turn reach", not a re-implementation of it.

  A  mode round-trips per mode (computer / juno / agent / friend)
  B  the Continue affordance names the mode it will resume
  C  a pre-0329 save (bare code bytes) resumes as vs Computer -- the old behaviour
  D  a finished game still offers no resume (0314)
  E  vs Juno end to end: create on the real preview bridge, reload, resume, badge
     reads vs Juno, the next turn posts to the SAME game id, Juno replies, the
     game continues
  F  vs Agent: the endpoint survives the reload and Ember's next turn reaches it
  G  vs Computer: difficulty survives the resume
  H  no page errors

Usage: /usr/bin/python3 proof_0329.py [page_url] [junobase]
"""
import http.server
import json
import os
import socketserver
import subprocess
import sys
import threading
import time

from playwright.sync_api import sync_playwright

PAGE = sys.argv[1] if len(sys.argv) > 1 else "http://127.0.0.1:8993/pocket-conquest-page/index.html"
JUNO = sys.argv[2] if len(sys.argv) > 2 else "http://127.0.0.1:8768/pocket-conquest-preview"
STUB_PORT = 8991
fails = []


def check(name, cond, detail=""):
    print(("PASS  " if cond else "FAIL  ") + name + ("  [%s]" % detail if detail else ""), flush=True)
    if not cond:
        fails.append(name)


# ---- a stub agent endpoint: answers one legal-looking plan -------------------
class Stub(http.server.BaseHTTPRequestHandler):
    hits = []

    def _cors(self):
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "POST, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")

    def do_OPTIONS(self):
        self.send_response(204)
        self._cors()
        self.send_header("Content-Length", "0")
        self.end_headers()

    def do_POST(self):
        n = int(self.headers.get("Content-Length") or 0)
        body = self.rfile.read(n)
        Stub.hits.append({"path": self.path, "bytes": len(body), "when": time.time()})
        payload = json.dumps({"moves": []}).encode()
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self._cors()
        self.send_header("Content-Length", str(len(payload)))
        self.end_headers()
        self.wfile.write(payload)

    def log_message(self, format, *args):
        pass


def start_stub():
    socketserver.TCPServer.allow_reuse_address = True
    srv = socketserver.TCPServer(("127.0.0.1", STUB_PORT), Stub)
    t = threading.Thread(target=srv.serve_forever, daemon=True)
    t.start()
    return srv


def new_page(pw):
    b = pw.chromium.launch()
    p = b.new_page()
    errs = []
    p.on("pageerror", lambda e: errs.append("pageerror: " + str(e)))
    p.on("console", lambda m: errs.append("console: " + m.text) if m.type == "error" else None)
    return b, p, errs


def reload_game(p, wait=600):
    """A REAL reload onto the game screen.

    Two traps this avoids: a goto to the same URL with a different hash only
    fires hashchange (no boot, so nothing is re-read), and setting the hash on
    the live page runs the page's own hashchange handler, which renders and
    re-saves over whatever the test just put in localStorage. Leaving the
    document first and loading the URL with the hash already on it gives a clean
    boot with nothing of the old page running.
    """
    p.goto("about:blank")
    p.goto(PAGE + "#/game")
    p.wait_for_timeout(wait)


def start_game(p, mode="computer"):
    """Enter a started game in `mode`, with a board the save can encode."""
    p.evaluate("""(mode) => {
      resetGame();
      ui.mode = mode;
      ui.started = true;
      markModePanes();
      render();
    }""", mode)


def main():
    stub = start_stub()
    try:
        with sync_playwright() as pw:
            # ================= A. mode round-trips ==========================
            for mode in ["computer", "juno", "agent", "friend"]:
                b, p, errs = new_page(pw)
                p.goto(PAGE)
                p.wait_for_timeout(400)
                start_game(p, mode)
                raw = p.evaluate("() => storageGet(SAVE_KEY)")
                ok_env = raw.startswith("{") and json.loads(raw).get("mode") == mode
                # reload: a fresh page load, then Continue
                reload_game(p, 700)
                got_mode = p.evaluate("() => ui.mode")
                badge = p.evaluate("() => ($('modeBadge') || {}).textContent || ''")
                cont = p.evaluate("() => $('introContinueBtn').textContent")
                check("A %s: the save records the mode" % mode, ok_env, raw[:60])
                check("A %s: the reload resumes in that mode" % mode, got_mode == mode, got_mode)
                check("A %s: the badge reads %s" % (mode, mode),
                      badge.lower().find(mode if mode != "computer" else "computer") >= 0, badge)
                check("A %s: Continue names the mode" % mode,
                      cont == "Continue vs " + {"computer": "Computer", "juno": "Juno",
                                                "agent": "Agent", "friend": "Friend"}[mode] + " game", cont)
                check("A %s: no page errors" % mode, not errs, errs[:2])
                b.close()

            # ================= C. a pre-0329 save ============================
            b, p, errs = new_page(pw)
            p.goto(PAGE)
            p.wait_for_timeout(400)
            start_game(p, "juno")
            old_code = p.evaluate("() => encodeState(S)")   # the pre-0329 save bytes
            p.evaluate("(code) => storageSet(SAVE_KEY, code)", old_code)
            reload_game(p, 700)
            check("C legacy save bytes are the bare code", old_code.startswith("PC"), old_code[:8])
            check("C a pre-0329 save resumes", p.evaluate("() => ui.started === true"), "")
            check("C it resumes as vs Computer (the old behaviour)",
                  p.evaluate("() => ui.mode") == "computer", p.evaluate("() => ui.mode"))
            check("C the badge agrees", "Computer" in p.evaluate("() => $('modeBadge').textContent"),
                  p.evaluate("() => $('modeBadge').textContent"))
            check("C Continue names Computer", p.evaluate("() => $('introContinueBtn').textContent")
                  == "Continue vs Computer game", p.evaluate("() => $('introContinueBtn').textContent"))
            check("C no page errors", not errs, errs[:2])
            b.close()

            # ================= D. a finished game ============================
            b, p, errs = new_page(pw)
            p.goto(PAGE)
            p.wait_for_timeout(400)
            start_game(p, "juno")
            p.evaluate("""() => { S.winner = 'nord'; storageSet(SAVE_KEY,
                JSON.stringify({v:2, code: encodeState(S), mode: 'juno'})); }""")
            check("D a save carrying a winner is not resumable", p.evaluate("() => hasSavedGame() === false"), "")
            reload_game(p, 700)
            check("D Continue stays hidden for it",
                  p.evaluate("() => $('introContinueBtn').classList.contains('hidden')"), "")
            b.close()

            # ================= E. vs Juno, real preview bridge ===============
            b, p, errs = new_page(pw)
            calls = []
            p.on("request", lambda r: calls.append(r.url) if "/games" in r.url else None)
            p.goto(PAGE)
            p.wait_for_timeout(400)
            p.evaluate("(base) => { $('junoUrl').value = base; }", JUNO)
            start_game(p, "juno")
            p.evaluate("() => junoStart()")
            p.wait_for_timeout(9000)
            gid = p.evaluate("() => ui.junoGameId")
            check("E a Juno game is created on the preview bridge", bool(gid), gid)
            created = [u for u in calls if u.rstrip("/").endswith("/games")]
            check("E the create reached the bridge", bool(created), created[:1])
            # Copilot 0329 pass 1: the id must reach the save as soon as the
            # bridge answers -- a refresh before the next render must not lose it.
            p.goto("about:blank")
            p.goto(PAGE + "#/game")
            p.wait_for_timeout(1200)
            check("E a refresh straight after the create keeps the game id",
                  p.evaluate("() => ui.junoGameId") == gid,
                  "%s vs %s" % (p.evaluate("() => ui.junoGameId"), gid))
            check("E and it is still a Juno game with the base URL",
                  p.evaluate("() => ui.mode") == "juno" and p.evaluate("() => $('junoUrl').value") == JUNO,
                  p.evaluate("() => ui.mode"))
            p.evaluate("() => nav('game')")
            p.wait_for_timeout(400)
            # play the Nord turn: End turn sends it and polls for the reply
            p.click("#endTurnBtn")
            p.wait_for_timeout(30000)
            moved = [u for u in calls if "/move" in u]
            check("E End turn posts the turn to the bridge", bool(moved), moved[:1])
            ply_before = p.evaluate("() => S.ply")
            reply = p.evaluate("() => S.turn")
            check("E Juno replied and the turn came back", reply == "nord", "turn=%s ply=%s" % (reply, ply_before))
            # ---- reload and resume ----
            reload_game(p, 1800)
            check("E the reload resumes the game", p.evaluate("() => ui.started === true"), "")
            check("E the resumed mode is juno", p.evaluate("() => ui.mode") == "juno",
                  p.evaluate("() => ui.mode"))
            check("E the badge reads vs Juno", p.evaluate("() => $('modeBadge').textContent") == "vs Juno",
                  p.evaluate("() => $('modeBadge').textContent"))
            check("E the bridge game id survived the reload", p.evaluate("() => ui.junoGameId") == gid,
                  "%s vs %s" % (p.evaluate("() => ui.junoGameId"), gid))
            check("E the base URL survived the reload", p.evaluate("() => $('junoUrl').value") == JUNO,
                  p.evaluate("() => $('junoUrl').value"))
            calls.clear()
            p.click("#endTurnBtn")
            p.wait_for_timeout(30000)
            after = [u for u in calls if "/move" in u]
            check("E the next turn posts to the SAME game id",
                  any(gid in u for u in after), after[:1])
            check("E the game continued rather than restarting",
                  p.evaluate("() => S.ply") > ply_before,
                  "ply %s -> %s" % (ply_before, p.evaluate("() => S.ply")))
            check("E no page errors", not errs, errs[:3])
            b.close()

            # ================= F. vs Agent ==================================
            b, p, errs = new_page(pw)
            p.goto(PAGE)
            p.wait_for_timeout(400)
            start_game(p, "agent")
            stub_url = "http://127.0.0.1:%d/pocket-move" % STUB_PORT
            p.evaluate("(u) => { $('agentUrl').value = u; render(); }", stub_url)
            reload_game(p, 900)
            check("F the resumed mode is agent", p.evaluate("() => ui.mode") == "agent",
                  p.evaluate("() => ui.mode"))
            check("F the badge reads vs Agent", p.evaluate("() => $('modeBadge').textContent") == "vs Agent",
                  p.evaluate("() => $('modeBadge').textContent"))
            check("F the endpoint survived the reload", p.evaluate("() => $('agentUrl').value") == stub_url,
                  p.evaluate("() => $('agentUrl').value"))
            before = len(Stub.hits)
            p.evaluate("() => { runAgentTurn(); }")
            p.wait_for_timeout(4000)
            check("F Ember's turn after the resume reached the stub", len(Stub.hits) > before,
                  "hits %s -> %s" % (before, len(Stub.hits)))
            check("F no page errors", not errs, errs[:2])
            b.close()

            # ================= G. vs Computer, difficulty ====================
            b, p, errs = new_page(pw)
            p.goto(PAGE)
            p.wait_for_timeout(400)
            p.evaluate("() => setDifficulty('advanced')")
            start_game(p, "computer")
            reload_game(p, 900)
            check("G the resumed mode is computer", p.evaluate("() => ui.mode") == "computer",
                  p.evaluate("() => ui.mode"))
            check("G the difficulty survived", p.evaluate("() => botDifficulty()") == "advanced",
                  p.evaluate("() => botDifficulty()"))
            check("G the badge names the difficulty",
                  p.evaluate("() => $('modeBadge').textContent") == "vs Computer \u00b7 Advanced",
                  p.evaluate("() => $('modeBadge').textContent"))
            check("G no page errors", not errs, errs[:2])
            b.close()
    finally:
        stub.shutdown()

    print("\nRESULT: " + ("ALL PASS" if not fails else "FAILURES: " + ", ".join(fails)))
    sys.exit(0 if not fails else 1)


if __name__ == "__main__":
    main()

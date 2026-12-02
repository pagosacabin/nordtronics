#!/usr/bin/env python3
"""Find the FIRST ply where a seeded fog-off game diverges between two pages."""
import sys, json
from playwright.sync_api import sync_playwright

TEST = sys.argv[1] if len(sys.argv) > 1 else "http://127.0.0.1:8995/pocket-conquest-page/index.html"
BASE = sys.argv[2] if len(sys.argv) > 2 else "http://127.0.0.1:8996/pocket-conquest-page/index.html"
SEED = int(sys.argv[3]) if len(sys.argv) > 3 else 20261209

GAME = r"""
(seedArg) => {
  function sr(n) { var s = (n >>> 0) || 1; Math.random = function () { s = (s * 1103515245 + 12345) % 2147483648; return s / 2147483648; }; }
  sr(seedArg);
  localStorage.setItem('pc-fog', 'off');
  ui.mode = 'computer'; ui.assault = null; ui.sel = null;
  resetGame(); ui.started = true;
  var rng = Math.random;
  var snaps = [];
  function snap(tag) {
    var tiles = {};
    Object.keys(S.tiles).sort().forEach(function (id) {
      var t = S.tiles[id];
      tiles[id] = [t.owner, t.armies, t.militia || 0, t.spent || 0];
    });
    return { tag: tag, ply: S.ply, turn: S.turn, gold: S.gold.nord + '/' + S.gold.ember,
             techs: S.techs.nord.join(",") + " | " + S.techs.ember.join(","),
             logLen: S.log.length, tiles: tiles };
  }
  snaps.push(snap("start"));
  var maxPly = 40;
  while (!S.winner && S.ply <= maxPly) {
    var side = S.turn;
    aiTakeTurn(side, side === 'nord' ? 'normal' : 'advanced', side === 'nord' ? undefined : 'economist');
    snaps.push(snap("after " + side + " ply " + S.ply));
    if (S.winner) break;
    endPly();
  }
  return { winner: S.winner || 'draw', ply: S.ply, snaps: snaps, log: S.log.map(function (l) { return l.ply + "|" + l.kind + "|" + l.text; }) };
}
"""

def run(pw, url):
    br = pw.chromium.launch(); pg = br.new_page()
    errs = []; pg.on("pageerror", lambda e: errs.append(str(e)))
    pg.goto(url); pg.wait_for_timeout(400)
    out = pg.evaluate(GAME, SEED)
    br.close(); return out, errs

with sync_playwright() as pw:
    t, te = run(pw, TEST)
    b, be = run(pw, BASE)

print("test:", t["winner"], t["ply"], "| base:", b["winner"], b["ply"], "| errors", te, be)
first = None
for i, (a, c) in enumerate(zip(t["snaps"], b["snaps"])):
    same = (a["ply"] == c["ply"] and a["turn"] == c["turn"] and a["gold"] == c["gold"]
            and a["techs"] == c["techs"] and a["logLen"] == c["logLen"] and a["tiles"] == c["tiles"])
    if not same:
        first = i
        print("\nFIRST DIVERGENCE at snapshot %d '%s' (base '%s')" % (i, a["tag"], c["tag"]))
        print("  test: ply=%s turn=%s gold=%s techs=%s logLen=%s" % (a["ply"], a["turn"], a["gold"], a["techs"], a["logLen"]))
        print("  base: ply=%s turn=%s gold=%s techs=%s logLen=%s" % (c["ply"], c["turn"], c["gold"], c["techs"], c["logLen"]))
        for tid in sorted(set(a["tiles"]) | set(c["tiles"])):
            if a["tiles"].get(tid) != c["tiles"].get(tid):
                print("  tile %s test=%s base=%s" % (tid, a["tiles"].get(tid), c["tiles"].get(tid)))
        break
if first:
    lo = max(0, first - 1)
    print("\n--- test log (last 14) ---")
    for l in t["log"][-14:]: print("  T", l)
    print("--- base log (last 14) ---")
    for l in b["log"][-14:]: print("  B", l)

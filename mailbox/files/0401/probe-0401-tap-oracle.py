#!/usr/bin/env python3
"""Probe 0401 review round-2 MAJOR: a view-legal 2-tile destination that the
engine refuses is a silent no-op and an oracle for the hidden defender.

Scenario: Logistics for nord, nord's capital holds a stack, a hidden ember
stack sits at an adjacent tile (mid). A tile two steps away (dst) is revealed
and is offered by moveDestinationsView. Tap dst: doMove refuses (true reach
excludes dst because mid is defended), the tap handler returns with no move,
no message, the selection unchanged and the highlight still painted.
"""
import sys
from playwright.sync_api import sync_playwright

PAGE = sys.argv[1] if len(sys.argv) > 1 else "http://127.0.0.1:8996/index.html"

SETUP = r"""() => {
  S = newState();
  S.fogOn = true;
  var cap = null, id;
  for (id in S.tiles) if (S.tiles[id].terrain === 'capital' && S.tiles[id].capitalSide === 'nord') { cap = id; break; }
  if (!cap) return { error: 'no nord capital' };
  var ct = S.tiles[cap];
  ct.owner = 'nord'; ct.armies = 30; ct.immobile = 0; ct.spent = 0;
  var nbrs = neighbors(cap);
  var mid = nbrs[0];
  var mt = S.tiles[mid];
  mt.owner = 'ember'; mt.armies = 7; mt.militia = 0; mt.immobile = 0; mt.spent = 0;
  mt.treasure = null; mt.camp = false; mt.barbarians = 0; mt.terrain = 'plains';
  // a tile two steps from the capital through mid, that is not a capital
  var dst = null;
  neighbors(mid).forEach(function (n) {
    if (dst || n === cap) return;
    if (nbrs.indexOf(n) >= 0) return;   // must be reachable ONLY through mid
    if (S.tiles[n].terrain === 'capital') return;
    dst = n;
  });
  if (!dst) return { error: 'no dst' };
  var dt = S.tiles[dst];
  dt.owner = null; dt.armies = 0; dt.militia = 0; dt.terrain = 'plains';
  dt.treasure = null; dt.camp = false; dt.barbarians = 0; dt.immobile = 0; dt.spent = 0;
  S.techs = { nord: ['logistics'], ember: [] };
  S.turn = 'nord'; S.ply = 4; S.winner = null;
  S.gold = { nord: 40, ember: 40 };
  S.fog = { nord: [cap, dst], ember: [cap] };
  S.barbSeen = {};
  ui.started = true; ui.mode = 'friend'; ui.localSide = 'nord'; ui.assault = null;
  ui.sel = null; ui.pendingAttack = null; ui.online = null; ui.busy = false; ui.locked = false;
  ui.moveCount = 5;
  render();
  return { cap: cap, mid: mid, dst: dst,
           midHidden: !isRevealed('nord', mid), dstRevealed: isRevealed('nord', dst) };
}"""

PROBE = r"""(ids) => {
  var trueReach = moveDestinations(ids.cap, 'nord');
  var viewReach = moveDestinationsView(ids.cap, 'nord');
  ui.sel = ids.cap; ui.moveCount = 5;
  render();
  var before = {
    armiesCap: S.tiles[ids.cap].armies, ownerDst: S.tiles[ids.dst].owner,
    ply: S.ply, sel: ui.sel, logLen: document.getElementById('log').children.length,
    logText: document.getElementById('log').textContent,
    dstClass: (document.querySelector('#board [data-tile="' + ids.dst + '"]') || {}).className || null
  };
  var threw = null;
  try { onTileTap(ids.dst); } catch (e) { threw = String(e); }
  var after = {
    armiesCap: S.tiles[ids.cap].armies, ownerDst: S.tiles[ids.dst].owner,
    ply: S.ply, sel: ui.sel, pendingAttack: ui.pendingAttack,
    logLen: document.getElementById('log').children.length,
    logText: document.getElementById('log').textContent,
    dstClass: (document.querySelector('#board [data-tile="' + ids.dst + '"]') || {}).className || null,
    selText: (document.getElementById('selPanel') || document.body).textContent.slice(0, 300)
  };
  return { trueHasDst: !!trueReach[ids.dst], viewHasDst: !!viewReach[ids.dst],
           before: before, after: after, threw: threw };
}"""

fails = []
def check(name, cond, detail=""):
    print(("PASS  " if cond else "FAIL  ") + name + ("  [%s]" % detail if detail else ""), flush=True)
    if not cond:
        fails.append(name)

with sync_playwright() as pw:
    browser = pw.chromium.launch()
    ctx = browser.new_context(viewport={"width": 390, "height": 844})
    page = ctx.new_page()
    errs = []
    page.on("pageerror", lambda e: errs.append(str(e)))
    page.goto(PAGE)
    page.wait_for_timeout(600)
    ids = page.evaluate(SETUP)
    print("setup:", ids)
    check("s0 setup: mid hidden, dst revealed", "error" not in ids and ids["midHidden"] and ids["dstRevealed"], str(ids))
    r = page.evaluate(PROBE, ids)
    print("probe:", r)
    check("p1 view reach offers dst, true reach does not",
          r["viewHasDst"] and not r["trueHasDst"], str((r["viewHasDst"], r["trueHasDst"])))
    b, a = r["before"], r["after"]
    check("p2 dst is drawn as reachable before the tap", "reachable" in (b["dstClass"] or ""), str(b["dstClass"]))
    check("p3 tapping dst moves nothing and changes no state",
          a["armiesCap"] == b["armiesCap"] and a["ownerDst"] == b["ownerDst"] and a["ply"] == b["ply"],
          str((b["armiesCap"], a["armiesCap"], b["ply"], a["ply"])))
    check("p4 no message is shown and no assault prompt opens",
          a["logLen"] == b["logLen"] and not a["pendingAttack"] and "path contested" not in (a["logText"] or "").lower(),
          str((b["logLen"], a["logLen"], a["pendingAttack"])))
    check("p5 selection stays on the source and the highlight is still painted",
          a["sel"] == ids["cap"] and "reachable" in (a["dstClass"] or ""),
          str((a["sel"], a["dstClass"])))
    check("p6 the tap raised no JS error", r["threw"] is None and not errs, str((r["threw"], errs)))

print("\n%d checks, %d failures" % (len(fails) + (6 - len(fails)), len(fails)) if False else "")
print("FAILURES:", fails)
sys.exit(1 if fails else 0)

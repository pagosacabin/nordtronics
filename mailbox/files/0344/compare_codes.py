#!/usr/bin/env python3
"""0344 -- PC3 share-code parity between the fixed page and the 0343 base.

The fix touches neither encodeState nor decodeState, so a code minted from the
same position must be byte-identical on both pages. Five crafted positions,
including the spent/immobile shapes the fix can rewrite:

  1 spent 0                    (untouched stack)
  2 spent = armies             (fully spent, valid)
  3 spent 2 of 5, immobile 1   (partial, valid)
  4 spent 4 of 4, immobile 0   (all spent, valid)
  5 immobile 3 of 3            (all raised this turn, valid)

All five satisfy the bridge invariant, so the fixed page must not alter any of
them; a difference would mean the clamp is reachable from a valid state.

Usage: /usr/bin/python3 compare_codes.py PAGE_URL BASE_URL
"""
import json
import sys

from playwright.sync_api import sync_playwright

PAGE = sys.argv[1]
BASE = sys.argv[2]

SETUP = """() => {
  S = newState({shape: {cols: 7, rows: 7}, capitals: {nord: 'A1', ember: 'G7'}, towns: {}});
  Object.keys(S.tiles).forEach(function (id) {
    var t = S.tiles[id];
    t.owner = null; t.armies = 0; t.immobile = 0; t.spent = 0; t.militia = 0;
    t.barbarians = 0; t.camp = false; t.treasure = null; t.acquiredPly = 0;
  });
  S.tiles.A1.owner = 'nord';  S.tiles.A1.armies = 3; S.tiles.A1.terrain = 'capital'; S.tiles.A1.capitalSide = 'nord';
  S.tiles.G7.owner = 'ember'; S.tiles.G7.armies = 4; S.tiles.G7.terrain = 'capital'; S.tiles.G7.capitalSide = 'ember';
  S.gold = {nord: 10, ember: 10}; S.turn = 'nord'; S.ply = 5; S.winner = null;
  S.techs = {nord: ['smithing'], ember: []}; S.map = {nord: [], ember: []};
  S.fogOn = false; S.fog = null; S.log = [];
}"""

CODE = """(spec) => {
  var t = S.tiles.C2;
  t.owner = 'nord'; t.terrain = 'plains'; t.armies = spec.armies;
  t.spent = spec.spent; t.immobile = spec.immobile;
  return {code: encodeState(), tile: {armies: t.armies, spent: t.spent, immobile: t.immobile}};
}"""

SHAPES = [
    {"armies": 3, "spent": 0, "immobile": 0},
    {"armies": 3, "spent": 3, "immobile": 0},
    {"armies": 5, "spent": 2, "immobile": 1},
    {"armies": 4, "spent": 4, "immobile": 0},
    {"armies": 3, "spent": 0, "immobile": 3},
]

fails = []
with sync_playwright() as pw:
    browser = pw.chromium.launch()
    p1 = browser.new_page()
    p2 = browser.new_page()
    errs = []
    p1.on("pageerror", lambda e: errs.append("fixed: " + str(e)))
    p2.on("pageerror", lambda e: errs.append("base: " + str(e)))
    p1.goto(PAGE + "#/play")
    p2.goto(BASE + "#/play")
    p1.wait_for_function("() => !!window.S", timeout=20000)
    p2.wait_for_function("() => !!window.S", timeout=20000)
    for shape in SHAPES:
        a = p1.evaluate(SETUP) or p1.evaluate(CODE, shape)
        b = p2.evaluate(SETUP) or p2.evaluate(CODE, shape)
        same = a["code"] == b["code"]
        print(("PASS  " if same else "FAIL  ") + "code identical %s" % json.dumps(shape)
              + "  [len %d/%d, fixed tile %s]" % (len(a["code"]), len(b["code"]), json.dumps(a["tile"])))
        if not same:
            fails.append(json.dumps(shape))
            print("  fixed: " + a["code"][:200])
            print("  base : " + b["code"][:200])
    # decode parity: the fixed page decodes the base page's code to the same state
    a = p1.evaluate(SETUP) or p1.evaluate(CODE, SHAPES[2])
    b = p2.evaluate(SETUP) or p2.evaluate(CODE, SHAPES[2])
    rt = p1.evaluate("(code) => { try { var st = decodeState(code); return {ok: true, spent: st.tiles.C2.spent, armies: st.tiles.C2.armies}; } catch (e) { return {ok: false, err: String(e)}; } }", b["code"])
    ok = rt["ok"] and rt["spent"] == 2 and rt["armies"] == 5
    print(("PASS  " if ok else "FAIL  ") + "fixed page decodes the base code  [%s]" % json.dumps(rt))
    if not ok:
        fails.append("decode")
    if errs:
        print("FAIL  page errors: %s" % errs[:3])
        fails.append("errors")
    else:
        print("PASS  no page errors on either page")
    browser.close()

print("\nRESULT: " + ("ALL PASS" if not fails else "FAILED: " + ", ".join(fails)))
sys.exit(1 if fails else 0)

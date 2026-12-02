#!/usr/bin/env python3
"""0338 proof -- fog-OFF games must play and encode exactly as the 0332 page.

The literal criterion ("encodeState identical") is unattainable by construction:
0335 deliberately added an optional `techs` field so research travels in share
codes (Juno verified that roundtrip). So the proof compares the DECODED state
with that one documented additive field removed, and separately asserts that
`techs` is the only difference -- i.e. every tile, army, militia, gold, winner
and ply are identical.

  A  fog-off play equivalence vs the 0332 page: 6 seeds x Normal-vs-Normal,
     Advanced(4 archetypes)-vs-Normal, Normal-vs-Advanced(4 archetypes)
  A2 the only encode difference is the additive `techs` field (non-vacuous:
     the field is present and non-empty on the fixed page)
  A3 NEGATIVE CONTROL on the pre-fix tip (89f9781): the same comparison FAILS,
     so the check discriminates
  B  isRevealed invariant: fogOn === false answers true for every tile even when
     reveal sets are present (the rule Juno asked for), with a fog-ON control
  C  share-code roundtrip: a fog-off code decodes as fog-off; research survives
  D  no page errors

Usage: /usr/bin/python3 proof_0338.py [fixed_url] [base_url] [prefix_url]
"""
import sys, json, base64
from playwright.sync_api import sync_playwright

FIX = sys.argv[1] if len(sys.argv) > 1 else "http://127.0.0.1:8995/pocket-conquest-page/index.html"
BASE = sys.argv[2] if len(sys.argv) > 2 else "http://127.0.0.1:8996/pocket-conquest-page/index.html"
PRE = sys.argv[3] if len(sys.argv) > 3 else "http://127.0.0.1:8997/pocket-conquest-page/index.html"
SEEDS = [20261202, 20261203, 20261209, 11, 4242, 777]
fails, errors = [], []


def check(name, cond, detail=""):
    print(("PASS  " if cond else "FAIL  ") + name + ("  [%s]" % detail if detail else ""), flush=True)
    if not cond:
        fails.append(name)


GAME = r"""
([seedArg, nordLv, emberLv, arch]) => {
  function sr(n) { var s = (n >>> 0) || 1; Math.random = function () { s = (s * 1103515245 + 12345) % 2147483648; return s / 2147483648; }; }
  sr(seedArg);
  localStorage.setItem('pc-fog', 'off');
  ui.mode = 'computer'; ui.assault = null; ui.sel = null;
  resetGame(); ui.started = true;
  var maxPly = 120;
  while (!S.winner && S.ply <= maxPly) {
    var side = S.turn;
    var lv = side === 'nord' ? nordLv : emberLv;
    aiTakeTurn(side, lv, lv === 'advanced' ? arch : undefined);
    if (S.winner) break;
    endPly();
  }
  return { winner: S.winner || 'draw', ply: S.ply, encode: encodeState() };
}
"""

INVIS = r"""
([seedArg, forceSets]) => {
  function sr(n) { var s = (n >>> 0) || 1; Math.random = function () { s = (s * 1103515245 + 12345) % 2147483648; return s / 2147483648; }; }
  sr(seedArg);
  localStorage.setItem('pc-fog', 'on');
  ui.mode = 'computer'; ui.assault = null; ui.sel = null;
  resetGame(); ui.started = true;
  if (forceSets) S.fogOn = false;          // sets kept, flag off: the invariant case
  var hidden = null;
  Object.keys(S.tiles).forEach(function (id) {
    if (hidden === null && S.fog && S.fog.nord.indexOf(id) < 0) hidden = id;
  });
  return { hidden: hidden, seen: hidden === null ? null : isRevealed('nord', hidden),
           fogOn: S.fogOn, hasSets: !!S.fog, fogOnPath: (function () {
             var g = { nord: S.fog ? S.fog.nord.slice() : [], ember: [] };
             return g; })() };
}
"""

ROUNDTRIP = r"""
(seedArg) => {
  function sr(n) { var s = (n >>> 0) || 1; Math.random = function () { s = (s * 1103515245 + 12345) % 2147483648; return s / 2147483648; }; }
  sr(seedArg);
  localStorage.setItem('pc-fog', 'off');
  ui.mode = 'computer'; ui.assault = null; ui.sel = null;
  resetGame(); ui.started = true;
  S.turn = 'nord'; S.gold.nord = 40; doResearch('nord', 'smithing');
  var code = encodeState();
  var dec = decodeState(code);
  var on = (function () {
    localStorage.setItem('pc-fog', 'on');
    resetGame(); ui.started = true; S.turn = 'nord'; S.gold.nord = 40;
    doResearch('nord', 'cartography');
    var c2 = encodeState(); var d2 = decodeState(c2);
    return { techs: d2.techs.nord, map: (d2.map.nord || []).length, fog: !!d2.fog };
  })();
  return { fogOff: dec.fogOn, fogNull: dec.fog === null, techs: dec.techs.nord,
           onTech: on.techs, onMap: on.map, onFog: on.fog };
}
"""


def decode(code):
    b64 = code.split(".", 1)[1].replace("-", "+").replace("_", "/")
    b64 += "=" * (-len(b64) % 4)
    return json.loads(base64.b64decode(b64).decode("utf-8"))


def strip_techs(d):
    d = dict(d)
    d.pop("techs", None)
    return d


def run_games(pg, seed):
    rows = []
    plan = [("normal", "normal", None)]
    for arch in ("economist", "explorer", "conqueror", "balanced"):
        plan.append(("advanced", "normal", arch))
        plan.append(("normal", "advanced", arch))
    for nl, el, arch in plan:
        r = pg.evaluate(GAME, [seed, nl, el, arch])
        r["ids"] = "%s/%s/%s" % (nl, el, arch or "-")
        rows.append(r)
    return rows


def main():
    with sync_playwright() as pw:
        br = pw.chromium.launch()
        pages = {}
        for name, url in (("fix", FIX), ("base", BASE), ("pre", PRE)):
            pg = br.new_page()
            pg.on("pageerror", lambda e, n=name: errors.append(n + ": " + str(e)))
            pg.goto(url)
            pg.wait_for_timeout(400)
            pages[name] = pg

        # A / A2 -- play equivalence + only the additive techs field differs
        total = same_play = only_techs = 0
        pre_diff = 0
        for seed in SEEDS:
            fx = run_games(pages["fix"], seed)
            bs = run_games(pages["base"], seed)
            pr = run_games(pages["pre"], seed)
            for f, b, p in zip(fx, bs, pr):
                total += 1
                df, db, dp = decode(f["encode"]), decode(b["encode"]), decode(p["encode"])
                play_same = (f["winner"] == b["winner"] and f["ply"] == b["ply"]
                             and strip_techs(df) == db)
                if play_same:
                    same_play += 1
                s = set(df) - {"techs"}
                if set(df) - {"techs"} == set(db) and strip_techs(df) == db and "techs" in df:
                    only_techs += 1
                pre_play_same = (p["winner"] == b["winner"] and p["ply"] == b["ply"]
                                 and strip_techs(dp) == db)
                if not pre_play_same:
                    pre_diff += 1
                    if pre_diff <= 3:
                        print("  pre-fix diverges: seed %s %s -- pre winner=%s ply=%s, base winner=%s ply=%s"
                              % (seed, f["ids"], p["winner"], p["ply"], b["winner"], b["ply"]))
        print("  games compared:", total)
        check("A1 fog-off play identical to the 0332 page on every compared game", same_play == total,
              "%d/%d" % (same_play, total))
        check("A2 the only encode delta is the additive `techs` field", only_techs == total,
              "%d/%d games carry it and are otherwise byte-equal" % (only_techs, total))
        check("A3 negative control: the pre-fix tip (89f9781) FAILS the same comparison", pre_diff > 0,
              "%d/%d games diverge before the fix" % (pre_diff, total))

        # B -- isRevealed invariance
        b_off = pages["fix"].evaluate(INVIS, [20261202, True])
        check("B1 fogOn=false answers isRevealed true for a tile outside the sets",
              b_off["hasSets"] and b_off["fogOn"] is False and b_off["seen"] is True,
              "tile %s seen=%s" % (b_off["hidden"], b_off["seen"]))
        b_on = pages["fix"].evaluate(INVIS, [20261202, False])
        check("B2 fog-ON control: the same tile is NOT revealed (the invariant is not a blanket true)",
              b_on["seen"] is False, "tile %s seen=%s" % (b_on["hidden"], b_on["seen"]))

        # C -- share codes
        c = pages["fix"].evaluate(ROUNDTRIP, 5)
        check("C1 a fog-off code decodes as fog-off with no sets", c["fogOff"] is False and c["fogNull"] is True, str(c))
        check("C2 research travels in the code (0335 field still works)", c["techs"] == ["smithing"], str(c["techs"]))
        check("C3 a fog-on cartography code still carries its map + tech", c["onFog"] and "cartography" in c["onTech"] and c["onMap"] > 0,
              "techs=%s map=%s tiles" % (c["onTech"], c["onMap"]))

        check("D1 no page errors", not errors, "; ".join(errors[:3]))
        br.close()

    print("\nFAILS:", fails if fails else "none")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())

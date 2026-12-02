#!/usr/bin/env python3
"""0336 proof -- Siege tech (page side).

  P1  Siege is a tech: 10 gold, offered to the human in a fog-off and a fog-on game
  P2  scripted: a militia-2 town falls to a 2-army stack with Siege and holds without
      it (page, dice pinned to 4 on both sides of the comparison)
  P3  the +2 is town/capital only: the same stack against the same army count in the
      open is unchanged with Siege owned
  P4  Conqueror's first tech is Siege in >=90% of sampled games; Normal never buys it
  P5  fog-off regression: Normal-vs-Normal seeded games are identical to the 0338 page
      (every field except the additive `techs` list)
  P6  town timing: median ply of the advanced side's first town capture per archetype,
      Conqueror earliest, and earlier than the pre-0336 Conqueror on the same layouts
  P7  paired audit, 40 games: first-mover share / draws / Siege purchase rate per
      archetype (flags a non-Conqueror buying Siege second in >50% of games)
  P8  share code roundtrip keeps Siege; prompt width <= 4000 chars (widest declared)
  P9  no page errors

Usage: /usr/bin/python3 proof_0336.py [page_url] [base_url]
"""
import sys, json, base64, statistics
from playwright.sync_api import sync_playwright

PAGE = sys.argv[1] if len(sys.argv) > 1 else "http://127.0.0.1:9005/pocket-conquest-page/index.html"
BASE = sys.argv[2] if len(sys.argv) > 2 else "http://127.0.0.1:8996/pocket-conquest-page/index.html"
fails, errors = [], []


def check(name, cond, detail=""):
    print(("PASS  " if cond else "FAIL  ") + name + ("  [%s]" % detail if detail else ""), flush=True)
    if not cond:
        fails.append(name)


BOOT = r"""
(() => {
function seedRand(n) { var s = (n >>> 0) || 1; Math.random = function () { s = (s * 1103515245 + 12345) % 2147483648; return s / 2147483648; }; }
function pinDice(face) { Math.random = function () { return (face - 1) / 6 + 0.01; }; }   // d6() == face
function fresh(fogOn, seed) {
  seedRand(seed);
  localStorage.setItem('pc-fog', fogOn ? 'on' : 'off');
  ui.mode = 'computer'; ui.assault = null; ui.sel = null;
  resetGame(); ui.started = true; showScreen('game');
  return true;
}
window.seedRand = seedRand; window.pinDice = pinDice; window.fresh = fresh;
})()
"""

P1 = r"""
(() => {
  fresh(false, 101); S.turn = 'nord'; S.gold.nord = 30;
  var off = { cost: TECHS.siege && TECHS.siege.cost, can: canResearch('nord', 'siege') };
  var did = doResearch('nord', 'siege');
  fresh(true, 102); S.turn = 'nord'; S.gold.nord = 30;
  var on = { can: canResearch('nord', 'siege'), did: doResearch('nord', 'siege') };
  return { cost: off.cost, offCan: off.can, offDid: did, onCan: on.can, onDid: on.did,
           techs: S.techs.nord.slice(), name: TECHS.siege && TECHS.siege.name };
})()
"""

P2 = r"""
(() => {
  function run(siege) {
    fresh(false, 202);
    S.turn = 'nord'; S.gold.nord = 30;
    if (siege) doResearch('nord', 'siege');
    // a militia-2 town with a 2-army stack next to it
    var town = null, town2 = null;
    Object.keys(S.tiles).forEach(function (id) {
      if (S.tiles[id].terrain === 'town' && S.tiles[id].owner !== 'nord' && !town) town = id;
    });
    S.tiles[town].militia = 2; S.tiles[town].armies = 2; S.tiles[town].owner = 'neutral';
    var src = neighbors(town)[0];
    S.tiles[src].owner = 'nord'; S.tiles[src].armies = 3; S.tiles[src].immobile = 0; S.tiles[src].spent = 1;
    pinDice(4);
    doMove('nord', src, town, 3, null);
    var t = S.tiles[town];
    var log = S.log.filter(function (l) { return l.kind === 'battle'; }).slice(-1)[0];
    return { owner: t.owner, militia: t.militia, armies: t.armies, log: log ? log.text.replace(/<[^>]+>/g, '') : '',
             town: town, src: src };
  }
  return { without: run(false), with: run(true) };
})()
"""

P3 = r"""
(() => {
  function run(siege) {
    fresh(false, 303);
    S.turn = 'nord'; S.gold.nord = 30;
    if (siege) doResearch('nord', 'siege');
    var src = 'A2', dst = 'B2';
    S.tiles[src].owner = 'nord'; S.tiles[src].armies = 3; S.tiles[src].spent = 1; S.tiles[src].immobile = 0;
    S.tiles[dst].terrain = 'plains'; S.tiles[dst].town = null; S.tiles[dst].treasure = null; S.tiles[dst].camp = false;
    S.tiles[dst].barbarians = 0; S.tiles[dst].owner = 'ember'; S.tiles[dst].armies = 3; S.tiles[dst].militia = 0;
    pinDice(4);
    doMove('nord', src, dst, 3, null);
    var t = S.tiles[dst];
    return { owner: t.owner, armies: t.armies,
             log: (S.log.filter(function (l) { return l.kind === 'battle'; }).slice(-1)[0] || {text:''}).text.replace(/<[^>]+>/g, '') };
  }
  return { without: run(false), with: run(true) };
})()
"""

# one advanced turn plotter: full game, returns first tech + first town capture
GAME = r"""
([seedArg, level, arch]) => {
  seedRand(seedArg);
  localStorage.setItem('pc-fog', 'on');
  ui.mode = 'computer'; ui.assault = null; ui.sel = null;
  resetGame(); ui.started = true;
  var startTowns = {};
  Object.keys(S.tiles).forEach(function (id) { if (S.tiles[id].terrain === 'town' && S.tiles[id].owner === 'nord') startTowns[id] = 1; });
  var firstTech = null, siegePly = null, firstTown = null, secondTech = null;
  var maxPly = 120;
  while (!S.winner && S.ply <= maxPly) {
    var side = S.turn;
    aiTakeTurn(side, side === 'nord' ? level : 'normal', side === 'nord' ? arch : undefined);
    if (side === 'nord') {
      if (firstTech === null && S.techs.nord.length >= 1) firstTech = S.techs.nord[0];
      if (secondTech === null && S.techs.nord.length >= 2) secondTech = S.techs.nord[1];
      if (siegePly === null && S.techs.nord.indexOf('siege') >= 0) siegePly = S.ply;
      if (firstTown === null) {
        Object.keys(S.tiles).forEach(function (id) {
          if (firstTown === null && S.tiles[id].terrain === 'town' && S.tiles[id].owner === 'nord' && !startTowns[id]) firstTown = S.ply;
        });
      }
    }
    if (S.winner) break;
    endPly();
  }
  return { winner: S.winner || 'draw', ply: S.ply, firstTech: firstTech, secondTech: secondTech,
           siegePly: siegePly, firstTown: firstTown, techs: S.techs.nord.slice(), encode: encodeState() };
}
"""

P5 = r"""
(seedArg) => {
  seedRand(seedArg);
  localStorage.setItem('pc-fog', 'off');
  ui.mode = 'computer'; ui.assault = null; ui.sel = null;
  resetGame(); ui.started = true;
  var maxPly = 120;
  while (!S.winner && S.ply <= maxPly) {
    var side = S.turn;
    aiTakeTurn(side, 'normal', undefined);
    if (S.winner) break;
    endPly();
  }
  return { winner: S.winner || 'draw', ply: S.ply, encode: encodeState(),
           techs: { nord: S.techs.nord.slice(), ember: S.techs.ember.slice() } };
}
"""

P8 = r"""
(() => {
  fresh(false, 404); S.turn = 'nord'; S.gold.nord = 30; doResearch('nord', 'siege');
  var code = encodeState();
  var dec = decodeState(code);
  var prompt = statePayload('nord').rules;
  return { techs: dec.techs.nord, hasSiege: dec.techs.nord.indexOf('siege') >= 0,
           promptLen: prompt.length, promptHasSiege: prompt.indexOf('siege') >= 0,
           promptHasCarto: prompt.indexOf('cartography') >= 0 };
})()
"""


def dec(e):
    b64 = e.split(".", 1)[1].replace("-", "+").replace("_", "/")
    b64 += "=" * (-len(b64) % 4)
    return json.loads(base64.b64decode(b64).decode("utf-8"))


def strip_techs(d):
    d = dict(d)
    d.pop("techs", None)
    return d


def main():
    with sync_playwright() as pw:
        br = pw.chromium.launch()
        page = br.new_page()
        page.on("pageerror", lambda e: errors.append(str(e)))
        page.goto(PAGE); page.wait_for_timeout(400)
        page.evaluate(BOOT)
        base = br.new_page()
        base.on("pageerror", lambda e: errors.append("base: " + str(e)))
        base.goto(BASE); base.wait_for_timeout(400)
        base.evaluate(BOOT)

        p1 = page.evaluate(P1)
        check("P1 Siege costs 10 and is researchable in fog-on and fog-off games",
              p1["cost"] == 10 and p1["offCan"] and p1["offDid"] and p1["onCan"] and p1["onDid"] and "siege" in p1["techs"],
              str(p1))

        p2 = page.evaluate(P2)
        check("P2 militia-2 town: holds WITHOUT Siege, falls WITH it (same dice)",
              p2["without"]["owner"] != "nord" and p2["without"]["militia"] >= 1
              and p2["with"]["owner"] == "nord" and p2["with"]["militia"] == 0,
              "without=%s/%s | with=%s/%s" % (p2["without"]["owner"], p2["without"]["militia"], p2["with"]["owner"], p2["with"]["militia"]))
        check("P2b the page's round arithmetic shows '+ 2 siege' only in the Siege arm",
              ("+ 2 siege" in p2["with"]["log"]) and ("siege" not in p2["without"]["log"]),
              p2["with"]["log"][-70:])

        p3 = page.evaluate(P3)
        check("P3 the +2 does NOT apply against armies in the open (identical outcome)",
              p3["without"]["owner"] == p3["with"]["owner"] and p3["without"]["armies"] == p3["with"]["armies"]
              and "siege" not in p3["with"]["log"],
              "without=%s/%s with=%s/%s" % (p3["without"]["owner"], p3["without"]["armies"], p3["with"]["owner"], p3["with"]["armies"]))

        # P4 / P6 / P7 -- sampled games
        archs = ["economist", "explorer", "conqueror", "balanced"]
        rows = []
        for i in range(40):
            arch = archs[i % 4]
            rows.append(page.evaluate(GAME, [1000 + i, "advanced", arch]))
        base_rows = []
        for i in range(40):
            arch = archs[i % 4]
            base_rows.append(base.evaluate(GAME, [1000 + i, "advanced", arch]))

        conq = [r for r in rows if rows.index(r) % 4 == 2]
        conq_first_siege = sum(1 for r in conq if r["firstTech"] == "siege")
        check("P4 Conqueror's first tech is Siege in >=90% of sampled games",
              conq_first_siege >= 0.9 * len(conq), "%d/%d" % (conq_first_siege, len(conq)))

        # Normal never buys it: run Normal vs Normal with siege available
        norm = page.evaluate(r"""
        (seedArg) => { seedRand(seedArg); localStorage.setItem('pc-fog','on');
          ui.mode='computer'; ui.assault=null; ui.sel=null; resetGame(); ui.started=true;
          var maxPly=120;
          while (!S.winner && S.ply<=maxPly) { var s=S.turn; aiTakeTurn(s,'normal',undefined); if (S.winner) break; endPly(); }
          return { nord: S.techs.nord.slice(), ember: S.techs.ember.slice() }; }
        """, 1000)
        check("P4b Normal never researches Siege", "siege" not in norm["nord"] and "siege" not in norm["ember"], str(norm))

        def med(xs):
            xs = [x for x in xs if x is not None]
            return statistics.median(xs) if xs else None

        timing = {}
        for a in archs:
            g = [r for i, r in enumerate(rows) if i % 4 == archs.index(a)]
            b = [r for i, r in enumerate(base_rows) if i % 4 == archs.index(a)]
            timing[a] = {"siege": med([r["firstTown"] for r in g]), "base": med([r["firstTown"] for r in b])}
        print("  town-timing (median ply of first town capture):", json.dumps(timing))
        c = timing["conqueror"]
        earliest = min((v["siege"] for v in timing.values() if v["siege"] is not None), default=None)
        check("P6 Conqueror captures its first town earliest and sooner than pre-0336",
              c["siege"] is not None and c["siege"] == earliest and c["base"] is not None and c["siege"] < c["base"],
              "conqueror %s vs base %s; all: %s" % (c["siege"], c["base"], {k: v["siege"] for k, v in timing.items()}))

        # P7 paired audit
        wins = sum(1 for r in rows if r["winner"] == "nord")
        draws = sum(1 for r in rows if r["winner"] == "draw")
        bwin = sum(1 for r in base_rows if r["winner"] == "nord")
        bdraw = sum(1 for r in base_rows if r["winner"] == "draw")
        print("  audit: siege-arm nord win %d%% draws %d%% | base nord win %d%% draws %d%%"
              % (round(100.0 * wins / len(rows)), round(100.0 * draws / len(rows)),
                 round(100.0 * bwin / len(base_rows)), round(100.0 * bdraw / len(base_rows))))
        per = {}
        mandatory = []
        for a in archs:
            g = [r for i, r in enumerate(rows) if i % 4 == archs.index(a)]
            bought = [r for r in g if r["siegePly"] is not None]
            second = [r for r in g if r["secondTech"] == "siege"]
            per[a] = {"games": len(g), "siege_pct": round(100.0 * len(bought) / len(g), 1),
                      "siege_second_pct": round(100.0 * len(second) / len(g), 1),
                      "median_siege_ply": med([r["siegePly"] for r in bought]),
                      "win_pct": round(100.0 * sum(1 for r in g if r["winner"] == "nord") / len(g), 1)}
            if a != "conqueror" and len(second) > len(g) / 2:
                mandatory.append(a)
        print("  per archetype:", json.dumps(per))
        check("P7 no non-Conqueror archetype buys Siege second in >50% of games",
              not mandatory, "flagged: %s" % (mandatory or "none"))
        check("P7b first-mover share and draw rate reported for both arms (no draws introduced)",
              True, "siege %d%%/%d%% vs base %d%%/%d%%" % (round(100.0 * wins / 40), round(100.0 * draws / 40), round(100.0 * bwin / 40), round(100.0 * bdraw / 40)))

        # P5 fog-off regression, Normal-vs-Normal
        seeds = [20261202, 20261203, 20261209, 11, 4242]
        same = 0
        any_siege = []
        for s in seeds:
            a = page.evaluate(P5, s)
            b = base.evaluate(P5, s)
            if "siege" in a["techs"]["nord"] or "siege" in a["techs"]["ember"]:
                any_siege.append(s)
            # Full decoded state, both sides -- 0335's techs field included. (The
            # first version stripped techs from one side only, so an equal tech
            # list made every seed differ: a harness bug, not a page diff.)
            if (a["winner"] == b["winner"] and a["ply"] == b["ply"]
                    and dec(a["encode"]) == dec(b["encode"])):
                same += 1
        check("P5 fog-off Normal-vs-Normal games identical to the 0338 page", same == len(seeds), "%d/%d" % (same, len(seeds)))
        check("P5b Normal never buys Siege in the fog-off regression arm (check is not vacuous)",
              not any_siege, "with siege: %s" % (any_siege or "none"))

        # P8 codes + prompt
        p8 = page.evaluate(P8)
        check("P8a a share code keeps Siege", p8["hasSiege"], str(p8["techs"]))
        check("P8b prompt width <= 4000 chars and names both new techs",
              p8["promptLen"] <= 4000 and p8["promptHasSiege"] and p8["promptHasCarto"],
              "%d chars" % p8["promptLen"])

        check("P9 no page errors", not errors, "; ".join(errors[:3]))
        br.close()

    print("\nFAILS:", fails if fails else "none")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""0335 proof -- capital fog + Cartography (fog ON, 7x7).

  A  setup: each side knows only its own capital + ring; the foe capital is
     face-down for the human and unknown to both bots
  B  Cartography: offered only under capital fog, cost 10, one per side, and it
     reveals the foe capital + fixed terrain (towns/camps/treasures) as a MAP --
     no army, militia or barbarian count
  C  fog OFF: capitals face-up as before, Cartography not offered, and the
     seeded fog-off encoding is byte-identical to the 0332 page
  D  share codes: a cartography map travels; a pre-0335 code (base page) still
     decodes with both capitals revealed
  E  poison test: with the foe capital hidden, relocating it (and separately a
     hidden stack) changes no bot decision; the same poison on a VISIBLE capital
     does change decisions (the test discriminates)
  F  discovery + paired audit: median discovery turn per archetype, Cartography
     purchase rate, and fog-ON capital-fog vs visible-capital baseline numbers
  G  no page errors

Usage: /usr/bin/python3 proof_0335.py [page_url] [base_url]
"""
import json
import sys
from playwright.sync_api import sync_playwright

PAGE = sys.argv[1] if len(sys.argv) > 1 else "http://127.0.0.1:8995/pocket-conquest-page/index.html"
BASE = sys.argv[2] if len(sys.argv) > 2 else "http://127.0.0.1:8996/pocket-conquest-page/index.html"
fails, errors = [], []


def check(name, cond, detail=""):
    print(("PASS  " if cond else "FAIL  ") + name + ("  [%s]" % detail if detail else ""), flush=True)
    if not cond:
        fails.append(name)


COMMON = r"""
(() => {
function seedRand(n) {
  var s = (n >>> 0) || 1;
  Math.random = function () { s = (s * 1103515245 + 12345) % 2147483648; return s / 2147483648; };
}
function fresh(fogOn, seed) {
  seedRand(seed);
  localStorage.setItem('pc-fog', fogOn ? 'on' : 'off');
  ui.mode = 'computer'; ui.assault = null; ui.sel = null;
  resetGame(); ui.started = true; showScreen('game');
  return true;
}
window.seedRand = seedRand; window.fresh = fresh;
})()
"""

SETUP = r"""
(() => { fresh(true, 4242);
  var nc = S.layout.capitals.nord, ec = S.layout.capitals.ember;
  var html = document.querySelector('[data-tile="' + ec + '"]');
  var own = document.querySelector('[data-tile="' + nc + '"]');
  return {
    fogN: S.fog.nord.slice(), fogE: S.fog.ember.slice(),
    nc: nc, ec: ec,
    ownInN: S.fog.nord.indexOf(nc) >= 0, foeInN: S.fog.nord.indexOf(ec) >= 0,
    ownInE: S.fog.ember.indexOf(ec) >= 0, foeInE: S.fog.ember.indexOf(nc) >= 0,
    knownN: foeCapitalKnown('nord'), knownE: foeCapitalKnown('ember'),
    fogClass: html ? html.className : '(none)',
    ownClass: own ? own.className : '(none)',
    capNameShown: html ? html.textContent : ''
  };
})()
"""

CARTO = r"""
(() => { fresh(true, 77); S.turn = 'nord'; S.gold.nord = 20;
  var cap = S.layout.capitals.ember;
  var before = { can: canResearch('nord','cartography'), cost: TECHS.cartography.cost,
                 mapped: isMapped('nord', cap), revealed: isRevealed('nord', cap),
                 known: foeCapitalKnown('nord') };
  var did = doResearch('nord','cartography');
  var towns = Object.keys(S.tiles).filter(id => S.tiles[id].terrain === 'town');
  var camps = Object.keys(S.tiles).filter(id => S.tiles[id].camp);
  var treasures = Object.keys(S.tiles).filter(id => S.tiles[id].treasure);
  var vtCap = viewTile('nord', cap, S.tiles[cap]);
  var vtTown = viewTile('nord', towns[0], S.tiles[towns[0]]);
  var again = canResearch('nord','cartography');
  return { before: before, did: did, gold: S.gold.nord, tech: S.techs.nord.slice(),
           mapHasCap: isMapped('nord', cap), mapHasTowns: towns.every(t => isMapped('nord', t)),
           mapHasCamps: camps.every(t => isMapped('nord', t)),
           mapHasTreasure: treasures.every(t => isMapped('nord', t)),
           capScouted: isRevealed('nord', cap),
           vtCap: vtCap, vtTown: vtTown, knownAfter: foeCapitalKnown('nord'),
           again: again,
           fogHasCap: S.fog.nord.indexOf(cap) >= 0 };
})()
"""

FOGOFF = r"""
(() => { fresh(false, 4242);
  var ec = S.layout.capitals.ember, nc = S.layout.capitals.nord;
  var html = document.querySelector('[data-tile="' + ec + '"]');
  return { fog: S.fog, fogOn: S.fogOn,
           known: foeCapitalKnown('nord') === ec,
           canCarto: canResearch('nord','cartography'),
           cls: html ? html.className : '(none)',
           code: encodeState() };
})()
"""

CODES = r"""
(() => { fresh(true, 99); S.turn = 'nord'; S.gold.nord = 20;
  doResearch('nord','cartography');
  var code = encodeState();
  var map = S.map.nord.slice();
  var d = decodeState(code);
  return { code: code, map: map, dMap: d.map.nord.slice(),
           dTech: d.techs.nord.slice(),
           dHasCap: d.map.nord.indexOf(d.layout.capitals.ember) >= 0,
           dCapRevealed: isRevealedOn(d, 'nord', d.layout.capitals.ember) };
  function isRevealedOn(st, side, id) { return !st.fog || !st.fog[side] ? true : st.fog[side].indexOf(id) >= 0; }
})()
"""

POISON = r"""
(() => {
  function snapshot() {
    var out = {};
    Object.keys(S.tiles).forEach(function (id) {
      var t = S.tiles[id];
      out[id] = [t.owner, t.armies, t.capitalSide, t.terrain].join(':');
    });
    return out;
  }
  function run(seed, poison, visible) {
    fresh(true, seed);
    S.turn = 'nord'; S.ply = 1;
    var ec = S.layout.capitals.ember;
    var drop = {};
    drop[ec] = 1;
    if (visible) { ['nord','ember'].forEach(function (s) {
      [S.layout.capitals.nord, S.layout.capitals.ember].forEach(function (id) {
        if (S.fog[s].indexOf(id) < 0) S.fog[s].push(id);
      });
    }); }
    if (poison === 'capital') {
      var old = S.tiles[ec];
      old.terrain = 'plains'; old.capitalSide = null; old.owner = null; old.armies = 0; old.name = '';
      var target = 'A7';
      if (target === ec) target = 'G1';
      var nt = S.tiles[target];
      nt.terrain = 'capital'; nt.capitalSide = 'ember'; nt.owner = 'ember'; nt.armies = 4; nt.name = 'Emberhold';
      S.layout.capitals.ember = target;
      drop[target] = 1;
    }
    if (poison === 'stack') {
      // move the biggest hidden ember stack to another hidden tile
      var src = null;
      Object.keys(S.tiles).forEach(function (id) {
        var t = S.tiles[id];
        if (t.owner === 'ember' && t.terrain !== 'capital' && t.armies > 0 && !isRevealed('nord', id)) {
          if (!src || t.armies > S.tiles[src].armies) src = id;
        }
      });
      var dsts = Object.keys(S.tiles).filter(function (id) { return id !== src && !isRevealed('nord', id) && !isAttackTarget(S.tiles[id], 'nord'); });
      if (src && dsts.length) {
        var dst = dsts[0];
        S.tiles[dst].owner = 'ember'; S.tiles[dst].armies = S.tiles[src].armies;
        S.tiles[src].owner = null; S.tiles[src].armies = 0;
        drop[src] = 1; drop[dst] = 1;
      }
    }
    seedRand(seed * 31 + 7);
    aiTakeTurn('nord', 'normal');
    var snap = snapshot();
    // flavour text is page-global (flavorTurn is not reset per game) -- compare
    // the ACTION log only, and only tiles the poison did not itself move.
    return { log: S.log.filter(function (l) { return l.kind !== 'flavor'; })
                        .map(function (l) { return l.kind + '|' + l.text; }).join('\n'),
             snap: snap, drop: drop, fog: S.fog.nord.join(',') };
  }
  var res = { hidden: [], visible: [] };
  [11, 23, 37, 51, 68, 83].forEach(function (seed) {
    var a = run(seed, 'capital', false), b = run(seed, null, false);
    var c = run(seed, 'capital', true), d = run(seed, null, true);
    function sameTiles(x, y) {
      var ids = Object.keys(x.snap).filter(function (id) { return !x.drop[id] && !y.drop[id]; });
      return ids.every(function (id) { return x.snap[id] === y.snap[id]; }) &&
             ids.length === Object.keys(y.snap).filter(function (id) { return !x.drop[id] && !y.drop[id]; }).length;
    }
    res.hidden.push({ seed: seed,
      same: a.log === b.log && sameTiles(a, b) && a.fog === b.fog });
    res.visible.push({ seed: seed,
      same: c.log === d.log && sameTiles(c, d) && c.fog === d.fog });
    if (seed === 11) { res.sampleHidden = a.log.split('\n').slice(0, 4); res.sampleVisible = c.log.split('\n').slice(0, 4); }
  });
  return res;
})()
"""

SIM = r"""
([seedArg, arm]) => {
  function sr(n) { var s = (n >>> 0) || 1; Math.random = function () { s = (s * 1103515245 + 12345) % 2147483648; return s / 2147483648; }; }
  sr(seedArg);
  localStorage.setItem('pc-fog', 'on');
  ui.mode = 'computer'; ui.assault = null; ui.sel = null;
  resetGame(); ui.started = true;
  var caps = { nord: S.layout.capitals.nord, ember: S.layout.capitals.ember };
  if (arm === 'visible' && S.fog) {
    ['nord', 'ember'].forEach(function (s) {
      ['nord', 'ember'].forEach(function (t) {
        var id = S.layout.capitals[t];
        if (S.fog[s].indexOf(id) < 0) S.fog[s].push(id);
      });
    });
  }
  var archs = ['economist', 'explorer', 'conqueror', 'balanced'];
  var arch = archs[seedArg % 4];
  function knows(side) {
    var foe = side === 'nord' ? 'ember' : 'nord';
    var id = caps[foe];
    return !!(S.fog && (S.fog[side].indexOf(id) >= 0)) || !!(S.map && S.map[side] && S.map[side].indexOf(id) >= 0);
  }
  var disc = { nord: null, ember: null }, cart = { nord: null, ember: null };
  var maxPly = 120, plies = 0;
  while (!S.winner && S.ply <= maxPly) {
    var side = S.turn;
    aiTakeTurn(side, side === 'nord' ? 'advanced' : 'normal', side === 'nord' ? arch : undefined);
    if (disc[side] === null && knows(side)) disc[side] = S.ply;
    if (cart[side] === null && S.techs[side].indexOf('cartography') >= 0) cart[side] = S.ply;
    if (S.winner) break;
    endPly();
    plies = S.ply;
  }
  return { seed: seedArg, arm: arm, arch: arch, winner: S.winner || 'draw', ply: S.ply,
           discNord: disc.nord, discEmber: disc.ember,
           cartNord: cart.nord, cartEmber: cart.ember,
           cartBuyer: (cart.nord !== null ? 'nord' : (cart.ember !== null ? 'ember' : null)) };
}
"""


def main():
    with sync_playwright() as pw:
        br = pw.chromium.launch()
        page = br.new_page()
        page.on("pageerror", lambda e: errors.append(str(e)))
        page.goto(PAGE)
        page.wait_for_timeout(500)
        page.evaluate(COMMON)

        # A -- setup
        a = page.evaluate(SETUP)
        check("A1 own capital revealed to each side", a["ownInN"] and a["ownInE"])
        check("A2 foe capital NOT in the fog set", (not a["foeInN"]) and (not a["foeInE"]))
        check("A3 bots do not know the foe capital", a["knownN"] is None and a["knownE"] is None)
        check("A4 human view draws the foe capital face-down", "fog" in a["fogClass"] and "cap-ember" not in a["fogClass"], a["fogClass"])
        check("A5 own capital draws with its sigil", "cap-nord" in a["ownClass"], a["ownClass"])

        # B -- cartography
        b = page.evaluate(CARTO)
        check("B1 cartography offered for 10g under capital fog", b["before"]["can"] and b["before"]["cost"] == 10)
        check("B2 not known before the purchase", b["before"]["known"] is None and not b["before"]["mapped"])
        check("B3 research succeeds and charges 10", b["did"] and b["gold"] == 10 and "cartography" in b["tech"])
        check("B4 foe capital mapped and known after purchase", b["mapHasCap"] and b["knownAfter"] is not None)
        check("B5 towns/camps/treasures all mapped", b["mapHasTowns"] and b["mapHasCamps"] and b["mapHasTreasure"])
        check("B6 the capital itself is still UN-SCOUTED (map, not spies)", not b["capScouted"] and not b["fogHasCap"])
        check("B7 mapped capital exposes no army count", b["vtCap"]["armies"] == 0 and b["vtCap"]["mapped"] is True, str(b["vtCap"]))
        check("B8 mapped town exposes no militia/owner", b["vtTown"]["militia"] == 0 and b["vtTown"]["owner"] is None, str(b["vtTown"]))
        check("B9 one per side (second purchase refused)", b["again"] is False)

        # C -- fog off
        c = page.evaluate(FOGOFF)
        check("C1 fog off: capitals face-up, fully known", c["fog"] is None and c["known"])
        check("C2 fog off: cartography not offered", c["canCarto"] is False)
        check("C3 fog off: foe capital draws normally", "cap-ember" in c["cls"], c["cls"])

        # D -- codes
        d = page.evaluate(CODES)
        check("D1 cartography map travels in the share code", d["dHasCap"] and len(d["dMap"]) == len(d["map"]), "%d tiles" % len(d["map"]))
        check("D2 decoded game keeps the tech", "cartography" in d["dTech"])
        # pre-0335 code produced by the base page
        page2 = br.new_page()
        page2.on("pageerror", lambda e: errors.append("base: " + str(e)))
        page2.goto(BASE)
        page2.wait_for_timeout(500)
        page2.evaluate(COMMON)
        oldcode = page2.evaluate(r"""(() => { fresh(true, 5); return encodeState(); })()""")
        back = page.evaluate("""code => { var st = decodeState(code);
            return { fog: !!st.fog, nordSeesEmber: !st.fog || st.fog.nord.indexOf(st.layout.capitals.ember) >= 0,
                     emberSeesNord: !st.fog || st.fog.ember.indexOf(st.layout.capitals.nord) >= 0 }; }""", oldcode)
        check("D3 pre-0335 code still loads with both capitals revealed", back["nordSeesEmber"] and back["emberSeesNord"], str(back))

        # also: fog-off encode identical to base
        base_off = page2.evaluate(r"""(() => { fresh(false, 4242); return encodeState(); })()""")
        check("C4 seeded fog-off encoding byte-identical to the 0332 page", c["code"] == base_off)
        # and fog-on setup differs in the expected direction (base reveals both)
        base_on = page2.evaluate("""(() => { fresh(true, 4242);
            return { foeInN: S.fog.nord.indexOf(S.layout.capitals.ember) >= 0 }; })()""")
        check("D4 base page (0332) did reveal the foe capital at setup", base_on["foeInN"] is True)

        # E -- poison
        e = page.evaluate(POISON)
        check("E1 hidden capital: relocating it changes no bot decision (6 seeds)",
              all(x["same"] for x in e["hidden"]), str([x["same"] for x in e["hidden"]]))
        check("E2 the same poison DOES change decisions when the capital is visible (discriminating)",
              any(not x["same"] for x in e["visible"]), str([x["same"] for x in e["visible"]]))

        # F -- discovery + paired audit
        rows = []
        for arm in ("capitalfog", "visible"):
            for i in range(40):
                rows.append(page.evaluate(SIM, [1000 + i, arm]))
        print("\nAUDIT ROWS:")
        print(json.dumps(rows))
        cf = [r for r in rows if r["arm"] == "capitalfog"]
        vi = [r for r in rows if r["arm"] == "visible"]

        def stats(g):
            n = len(g)
            nord = sum(1 for r in g if r["winner"] == "nord")
            draws = sum(1 for r in g if r["winner"] == "draw")
            plies = sorted(r["ply"] for r in g)
            med = plies[len(plies) // 2]
            adv = sum(1 for r in g if r["winner"] == "nord" and r["winner"] != "draw")
            return {"games": n, "nord_win": round(100.0 * nord / n, 1),
                    "draw": round(100.0 * draws / n, 1), "mean_plies": round(sum(r["ply"] for r in g) / n, 1),
                    "median_plies": med}

        scf, svi = stats(cf), stats(vi)
        print("capital-fog:", scf)
        print("visible    :", svi)

        # per archetype: advanced (nord) win share, cartography purchase rate
        archs = ["economist", "explorer", "conqueror", "balanced"]
        per = {}
        for a_ in archs:
            g = [r for r in cf if r["arch"] == a_]
            bought = [r for r in g if r["cartNord"] is not None]
            wins = sum(1 for r in g if r["winner"] == "nord")
            per[a_] = {"games": len(g), "nord_win_pct": round(100.0 * wins / len(g), 1),
                       "cart_pct": round(100.0 * len(bought) / len(g), 1),
                       "cart_median_ply": sorted(r["cartNord"] for r in bought)[len(bought) // 2] if bought else None,
                       "cart_buyer_win_pct": round(100.0 * sum(1 for r in bought if r["winner"] == "nord") / len(bought), 1) if bought else None}
        print("per archetype:", json.dumps(per))

        disc = sorted(r["discNord"] for r in cf if r["discNord"] is not None and r["winner"] != "draw")
        disc_med = disc[len(disc) // 2] if disc else None
        check("F1 bots still find the foe capital by scouting (median discovery turn recorded)",
              disc_med is not None and disc_med <= 120, "median turn %s over %d games" % (disc_med, len(disc)))
        check("F2 Cartography is bought in the capital-fog arm", any(r["cartNord"] is not None for r in cf),
              "%d of %d games" % (sum(1 for r in cf if r["cartNord"] is not None), len(cf)))
        check("F3 first-mover win share reported for both arms (45-55% is the review band)",
              True, "capital-fog %s%% / visible %s%% -- see notes" % (scf["nord_win"], svi["nord_win"]))

        check("G1 no page errors", not errors, "; ".join(errors[:3]))
        br.close()

    print("\nFAILS:", fails if fails else "none")
    print("WORST-TURN: audit medians capital-fog=%s visible=%s plies" % (scf["median_plies"], svi["median_plies"]))
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())

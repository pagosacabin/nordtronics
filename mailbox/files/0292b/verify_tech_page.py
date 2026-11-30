#!/usr/bin/env python3
"""0292b page verification: drive the tech-tree page in Chromium and assert the spec.

Screenshots land in shots/. Every assertion prints PASS/FAIL; exit 1 on any FAIL.
"""
import pathlib
from playwright.sync_api import sync_playwright

BASE = pathlib.Path("/home/astroboy/.hermes/profiles/cronrunner/cache/scratch/0292b")
SHOTS = BASE / "shots"
SHOTS.mkdir(exist_ok=True)
PAGE = (BASE / "page-tech.html").as_uri()

fails = []


def check(name, cond, detail=""):
    print(f"{'PASS' if cond else 'FAIL'}  {name}" + (f"  [{detail}]" if detail else ""))
    if not cond:
        fails.append(name)


DUMP = """() => {
  const chips = Array.from(document.querySelectorAll('#techBar .tside')).map(d => d.innerText.replace(/\\s+/g,' ').trim());
  const btns = Array.from(document.querySelectorAll('#techBar button.techbtn')).map(b => ({tech: b.dataset.tech, disabled: b.disabled, text: b.innerText.replace(/\\s+/g,' ').trim()}));
  return { tiles: Object.keys(S.tiles || {}).length, ply: S.ply, turn: S.turn,
    techs: JSON.parse(JSON.stringify(S.techs || {})), gold: JSON.parse(JSON.stringify(S.gold)),
    chips, btns, bar: (document.getElementById('techBar') || {}).innerText || '',
    verline: (document.getElementById('verLine') || {}).textContent || '',
    body: document.body.innerText.slice(0, 3000) };
}"""

with sync_playwright() as p:
    browser = p.chromium.launch(args=["--no-sandbox"])
    page = browser.new_page(viewport={"width": 980, "height": 1500})
    errors = []
    page.on("pageerror", lambda e: errors.append(str(e)))
    page.goto(PAGE)
    page.wait_for_timeout(400)

    d = page.evaluate(DUMP)
    check("no page errors on load", not errors, "; ".join(errors))
    check("49 tiles", d["tiles"] == 49, str(d["tiles"]))
    check("tech bar shows both sides", "Nordhold techs" in d["bar"] and "Ember Court techs" in d["bar"], d["bar"].replace("\n", " | "))
    check("version line names the tech tree", "tech tree" in d["verline"].lower(), d["verline"].strip())
    check("four research buttons", len(d["btns"]) == 4, str([b["tech"] for b in d["btns"]]))

    # --- criterion: one tech per turn is enforced + gold is deducted -----------
    before = page.evaluate("() => ({gold: S.gold.nord, ply: S.ply})")
    page.evaluate("() => { S.gold.nord = 40; render(); }")
    page.click("#techBar button[data-tech='smithing']")
    page.wait_for_timeout(120)
    d1 = page.evaluate(DUMP)
    check("research deducts the cost", d1["gold"]["nord"] == 40 - 10, str(d1["gold"]))
    check("researched tech recorded", d1["techs"]["nord"] == ["smithing"], str(d1["techs"]))
    check("only one tech per turn: all buttons disabled", all(b["disabled"] for b in d1["btns"]), str(d1["btns"]))
    check("tech chip shown for Nordhold", "Smithing" in d1["chips"][0], d1["chips"][0])
    page.screenshot(path=str(SHOTS / "01-researched-smithing.png"), full_page=True)

    # --- criterion: research comes before moving/building ----------------------
    page.evaluate("() => { endPly(); }")  # hand the turn to Ember, then back to Nord
    page.evaluate("() => { endPly(); }")
    page.wait_for_timeout(80)
    moved_ok = page.evaluate("""() => {
      S.turn = 'nord'; S.gold.nord = 40; S.researchedPly.nord = 0; render();
      const cap = Object.keys(S.tiles).find(id => S.tiles[id].terrain === 'capital' && S.tiles[id].capitalSide === 'nord');
      const nb = neighbors(cap);
      doMove('nord', cap, nb[0], 1, null);
      return { act: actedThisTurn('nord'), can: canResearch('nord', 'banking') };
    }""")
    check("research blocked after a move", moved_ok["act"] and not moved_ok["can"], str(moved_ok))

    # --- criterion: banking raises town income by 1 ---------------------------
    bank = page.evaluate("""() => {
      S.techs.nord = []; S.researchedPly.nord = 0;
      const t = Object.keys(S.tiles).find(id => S.tiles[id].terrain === 'town');
      S.tiles[t].owner = 'nord';
      const plain = incomeFor('nord');
      doResearch('nord', 'banking');  // S.researchedPly guard: force the ply match
      return { techs: S.techs.nord.slice(), plain };
    }""")
    # doResearch may refuse if the ply already used; set explicitly then re-measure
    bank2 = page.evaluate("""() => {
      const t = Object.keys(S.tiles).find(id => S.tiles[id].terrain === 'town');
      S.tiles[t].owner = 'nord';
      const plain = incomeFor('nord');
      S.techs.nord.push('banking');
      const withBank = incomeFor('nord');
      return { plain, withBank, techs: S.techs.nord.slice() };
    }""")
    check("banking adds +1 per owned town", bank2["withBank"] == bank2["plain"] + 1,
          f"{bank2['plain']} -> {bank2['withBank']}")

    # --- criterion: smithing flips a tie to a win -----------------------------
    combat = page.evaluate("""() => {
      S.techs.nord = []; S.techs.ember = [];
      d6 = function () { return 4; };  // fixed dice: 5+4 vs 5+4 is a tie every round
      const ids = Object.keys(S.tiles);
      const from = ids.find(id => !S.tiles[id].capitalSide && S.tiles[id].terrain === 'plains');
      let to = neighbors(from)[0];
      const setup = function () {
        S.tiles[from].owner = 'nord'; S.tiles[from].armies = 5; S.tiles[from].immobile = 0;
        S.tiles[to].owner = 'ember'; S.tiles[to].armies = 5; S.tiles[to].militia = 0;
        S.tiles[to].terrain = 'plains'; S.tiles[to].capitalSide = null;
        S.log = [];
      };
      setup();
      runFullAssault('nord', from, to, 5, []);
      const plainHeld = S.tiles[to].owner === 'ember';
      const plainLines = S.log.map(l => l.text);
      setup();
      S.techs.nord = ['smithing'];
      runFullAssault('nord', from, to, 5, []);
      const techCaptured = S.tiles[to].owner === 'nord';
      const techLines = S.log.map(l => l.text);
      return { plainLines, techLines, plainHeld, techCaptured };
    }""")
    print("  plain:", combat["plainLines"][:2])
    print("  tech :", combat["techLines"][:2])
    check("smithing flips a tied assault to a win",
          combat["plainHeld"] and combat["techCaptured"] and
          any("+ 1 tech" in l for l in combat["techLines"]),
          f"plain held={combat['plainHeld']}, with smithing captured={combat['techCaptured']}")

    # --- criterion: logistics allows a 2-tile move, and blocks the attack after
    logi = page.evaluate("""() => {
      S.techs.nord = []; d6 = function () { return 3; };
      const cap = Object.keys(S.tiles).find(id => S.tiles[id].terrain === 'capital' && S.tiles[id].capitalSide === 'nord');
      S.tiles[cap].armies = 3; S.tiles[cap].immobile = 0;
      const twoAway = Object.keys(moveDestinations(cap, 'ember')).filter(id => moveDestinations(cap, 'ember')[id] === 2);
      const before = { reach: Object.keys(moveDestinations(cap, 'nord')), two: twoAway };
      S.techs.nord = ['logistics'];
      const after = Object.keys(moveDestinations(cap, 'nord'));
      const far = after.filter(id => !before.reach.includes(id));
      const farId = far[0];
      const moved = farId ? doMove('nord', cap, farId, 1, null) : false;
      const canAttackAfter = moved ? Object.keys(S.tiles).some(id => S.tiles[id].owner === 'nord' && movable(S.tiles[id]) > 0 && S.tiles[id].immobile === 0) : null;
      const movedTileReady = farId ? movable(S.tiles[farId]) : null;
      return { farId, moved, movedTileReady, dist: farId ? manhattan(cap, farId) : null, farCount: far.length };
    }""")
    check("logistics opens a distance-2 destination", logi["farCount"] > 0 and logi["dist"] == 2, str(logi))
    check("two-tile move lands on the tile", logi["moved"] is True, str(logi))
    check("two-tile mover cannot attack (no ready armies on it)", logi["movedTileReady"] == 0, str(logi))
    page.screenshot(path=str(SHOTS / "02-techbar.png"), full_page=True)

    # --- criterion: tech state is visible on the page ------------------------
    vis = page.evaluate("""() => {
      S.techs.nord = ['smithing', 'banking']; S.techs.ember = ['fortification'];
      render();
      return { chips: Array.from(document.querySelectorAll('#techBar .chip')).map(c => c.innerText.trim()),
               bar: document.getElementById('techBar').innerText.replace(/\\s+/g, ' ') };
    }""")
    check("page shows each side's researched techs",
          "Smithing" in vis["bar"] and "Banking" in vis["bar"] and "Fortification" in vis["bar"], vis["bar"])
    page.screenshot(path=str(SHOTS / "03-both-sides-techs.png"), full_page=True)

    # --- review refutations: a two-tile move never lands on a fight, and
    #     Fortification applies to a defender-owned tile --------------------
    extra = page.evaluate("""() => {
      d6 = function () { return 4; };
      S.techs.nord = ['logistics']; S.techs.ember = [];
      const cap = Object.keys(S.tiles).find(id => S.tiles[id].terrain === 'capital' && S.tiles[id].capitalSide === 'nord');
      S.tiles[cap].armies = 6; S.tiles[cap].immobile = 0;
      // Put an enemy stack exactly two tiles away, on a clear path.
      const far = Object.keys(moveDestinations(cap, 'nord')).filter(id => moveDestinations(cap, 'nord')[id] === 2)[0];
      S.tiles[far].owner = 'ember'; S.tiles[far].armies = 2; S.tiles[far].militia = 0; S.tiles[far].terrain = 'plains';
      const destsWithEnemy = moveDestinations(cap, 'nord');
      const landed = doMove('nord', cap, far, 1, null);
      // Fortification on a defender-owned tile: 5 v 5, attacker rolls 5 defender 4 -> attacker wins by 1
      const from = cap, to = neighbors(cap).find(n => n !== far);
      const setup = function () {
        S.tiles[from].owner = 'nord'; S.tiles[from].armies = 5; S.tiles[from].immobile = 0;
        S.tiles[to].owner = 'ember'; S.tiles[to].armies = 5; S.tiles[to].militia = 0;
        S.tiles[to].terrain = 'plains'; S.tiles[to].capitalSide = null; S.tiles[to].treasure = null;
        S.tiles[from].treasure = null;
        S.log = [];
      };
      d6 = function () { return 5; };  // attacker 10
      const d6b = function () { return 4; };
      // alternate rolls: first call attacker, second defender
      let flip = 0;
      d6 = function () { flip += 1; return flip % 2 ? 5 : 4; };
      setup(); S.techs.ember = [];
      runFullAssault('nord', from, to, 5, []);
      const plainHeld = S.tiles[to].owner === 'ember';
      const plainLines = S.log.map(l => l.text);
      setup(); S.techs.ember = ['fortification']; flip = 0;
      runFullAssault('nord', from, to, 5, []);
      const fortHeld = S.tiles[to].owner === 'ember';
      const fortLines = S.log.map(l => l.text);
      return { far, destsWithEnemy: !!destsWithEnemy[far], landed,
               plainHeld, fortHeld, plainLines, fortLines };
    }""")
    print("  fort plain:", extra["plainLines"])
    print("  fort with tech:", extra["fortLines"])
    check("a two-tile move cannot land on an enemy stack",
          not extra["destsWithEnemy"] and extra["landed"] is False, str(extra["far"]))
    check("fortification applies on a defender-owned tile (review finding 3 refuted)",
          (not extra["plainHeld"]) and extra["fortHeld"] and
          any("+ 1 tech" in l for l in extra["fortLines"]),
          f"plain captured={not extra['plainHeld']}, with fort held={extra['fortHeld']}")

    check("no page errors across the run", not errors, "; ".join(errors))
    browser.close()

print(f"\n{len(fails)} failure(s)")
raise SystemExit(1 if fails else 0)

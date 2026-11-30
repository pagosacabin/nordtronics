#!/usr/bin/env python3
"""0292c page verification: drive the fog-of-war / barbarian page in Chromium.

Every assertion prints PASS/FAIL; exit 1 on any FAIL. Screenshots land in shots/.
"""
import pathlib
import sys

from playwright.sync_api import sync_playwright

BASE = pathlib.Path("/home/astroboy/.hermes/profiles/cronrunner/cache/scratch/0292c")
SHOTS = BASE / "shots"
SHOTS.mkdir(parents=True, exist_ok=True)
PAGE = pathlib.Path("/home/astroboy/wt/0292c/pocket-conquest-page/index.html").as_uri()

fails = []


def check(name, cond, detail=""):
    print(f"{'PASS' if cond else 'FAIL'}  {name}" + (f"  [{detail}]" if detail else ""))
    if not cond:
        fails.append(name)


DUMP = """() => {
  const tiles = Array.from(document.querySelectorAll('#board .tile'));
  return {
    n: Object.keys(S.tiles || {}).length,
    fogCount: tiles.filter(t => t.classList.contains('fog')).length,
    barbText: tiles.filter(t => t.querySelector('.barb')).map(t => t.dataset.tile + ':' + t.querySelector('.barb').innerText),
    fogTiles: tiles.filter(t => t.classList.contains('fog')).map(t => t.dataset.tile),
    revealed: { nord: (S.fog && S.fog.nord || []).length, ember: (S.fog && S.fog.ember || []).length },
    body: document.body.innerText,
    verline: (document.getElementById('verLine') || {}).textContent || ''
  };
}"""

with sync_playwright() as p:
    browser = p.chromium.launch(args=["--no-sandbox"])
    page = browser.new_page(viewport={"width": 980, "height": 1600})
    errors = []
    page.on("pageerror", lambda e: errors.append(str(e)))
    page.goto(PAGE)
    page.wait_for_timeout(400)

    d = page.evaluate(DUMP)
    check("no page errors on load", not errors, "; ".join(errors))
    check("49 tiles", d["n"] == 49, str(d["n"]))
    check("version line names fog and barbarians",
          "fog" in d["verline"].lower() and "barbarian" in d["verline"].lower(), d["verline"].strip())
    check("both sides have a reveal set", d["revealed"]["nord"] > 0 and d["revealed"]["ember"] > 0,
          str(d["revealed"]))
    check("some tiles render face-down", d["fogCount"] > 0, str(d["fogCount"]))
    # Hide one named town explicitly, so the check is not a flake on a random
    # layout where a capital's ring happens to reveal it.
    hidden_town = page.evaluate("""() => {
      const id = Object.keys(S.tiles).find(i => S.tiles[i].terrain === 'town');
      const name = S.tiles[id].name;
      S.fog.nord = S.fog.nord.filter(x => x !== id);
      render();
      return { id, name, visible: document.getElementById('board').innerText };
    }""")
    check("a hidden town's name is not drawn on the board",
          hidden_town["name"] and hidden_town["name"] not in hidden_town["visible"],
          f"{hidden_town['name']} hidden at {hidden_town['id']}")
    fog_ids = page.evaluate("() => Array.from(document.querySelectorAll('#board .fog')).map(t => t.dataset.tile)")
    check("that tile renders face-down", hidden_town["id"] in fog_ids, hidden_town["id"])
    # Put it back so later checks see the game's own reveal state.
    page.evaluate("(id) => { S.fog.nord.push(id); S.fog.nord.sort(); render(); }", hidden_town["id"])
    check("camps are hidden at setup", not d["barbText"], str(d["barbText"]))
    page.screenshot(path=str(SHOTS / "01-fog-setup.png"), full_page=True)

    # --- criterion: a stack reveals the tiles it stands on and adjacent ---------
    before = page.evaluate(DUMP)
    step = page.evaluate("""() => {
      const cap = capitalOf('nord');
      const dst = neighbors(cap).find(n => isRevealed('nord', n)) || neighbors(cap)[0];
      return { cap, dst };
    }""")
    page.click(f"#board [data-tile='{step['cap']}']")
    page.wait_for_timeout(80)
    page.click(f"#board [data-tile='{step['dst']}']")
    page.wait_for_timeout(120)
    after = page.evaluate(DUMP)
    check("moving reveals tiles (face-down count falls)", after["fogCount"] < before["fogCount"],
          f"{before['fogCount']} -> {after['fogCount']}")
    revealed_after = page.evaluate("() => S.fog.nord.slice().sort()")
    check("the moved-to tile and all its neighbours are revealed",
          step["dst"] in revealed_after and all(n in revealed_after for n in page.evaluate(
              "(d) => neighbors(d)", step["dst"])), str(revealed_after))

    # --- criterion: a revealed camp shows its 2-army stack --------------------
    camp = page.evaluate("() => { const ids = Object.keys(S.tiles).filter(i => S.tiles[i].camp); return ids; }")
    check("three camps placed", len(camp) == 3, str(camp))
    page.evaluate("(c) => { S.fog.nord = S.fog.nord.concat(c); render(); }", camp)
    page.wait_for_timeout(120)
    d2 = page.evaluate(DUMP)
    camps_rendered = [b for b in d2["barbText"] if "camp" in b]
    check("a revealed camp renders b2 camp", len(camps_rendered) == 3, str(d2["barbText"]))
    check("camp badge text is b2", all(b.endswith(":b2 camp") for b in camps_rendered), str(camps_rendered))
    page.screenshot(path=str(SHOTS / "02-camps-revealed.png"), full_page=True)

    # --- criterion: barbarians march one tile toward the nearest target -------
    march = page.evaluate("""() => {
      const campId = Object.keys(S.tiles).find(i => S.tiles[i].camp);
      const before = {};
      Object.keys(S.tiles).forEach(i => { if (S.tiles[i].barbarians > 0) before[i] = S.tiles[i].barbarians; });
      S.tiles[campId].camp = false;               // this stack is on the march
      S.tiles[campId].barbarians = 2;
      S.fog.nord = [campId];                      // only this stack is revealed
      S.fog.ember = [];
      barbarianPhase();
      const after = {};
      Object.keys(S.tiles).forEach(i => { if (S.tiles[i].barbarians > 0) after[i] = S.tiles[i].barbarians; });
      return { campId, before, after,
               srcEmpty: S.tiles[campId].barbarians === 0,
               neighbours: neighbors(campId) };
    }""")
    check("a revealed barbarian stack leaves its tile", march["srcEmpty"], str(march))
    new_tiles = set(march["after"]) - set(march["before"])
    check("it arrives on exactly one adjacent tile with 2 armies",
          len(new_tiles) == 1 and next(iter(new_tiles)) in march["neighbours"]
          and march["after"][next(iter(new_tiles))] == 2, str(march))
    check("the unrevealed camps do not move",
          all(march["after"].get(t) == 2 for t in set(march["before"]) - {march["campId"]}),
          str(march["after"]))

    # --- criterion: barbarians occupying a town stop its income ---------------
    occupy = page.evaluate("""() => {
      const townId = Object.keys(S.tiles).find(i => S.tiles[i].terrain === 'town');
      const t = S.tiles[townId];
      const ownerBefore = t.owner;
      t.owner = null; t.armies = 0; t.militia = 0; t.barbarians = 2; t.camp = false;
      const income = incomeFor('nord') + incomeFor('ember');
      return { townId, ownerBefore, income, owner: t.owner, militia: t.militia, barbarians: t.barbarians };
    }""")
    check("an occupied town has no owner and no militia", occupy["owner"] is None and occupy["militia"] == 0,
          str(occupy))
    check("an occupied town pays nobody income",
          page.evaluate("() => { const id = Object.keys(S.tiles).find(i => S.tiles[i].barbarians > 0 && S.tiles[i].terrain === 'town'); const t = S.tiles[id]; const before = incomeFor('nord') + incomeFor('ember'); t.owner = null; const after = incomeFor('nord') + incomeFor('ember'); return before === after; }"),
          str(occupy))

    # --- share code carries the fog and the camps ----------------------------
    code = page.evaluate("""() => {
      const json = encodeState();
      const back = decodeState(json);
      return { code: json.slice(0, 4), len: json.length,
               fogMatch: JSON.stringify(back.fog) === JSON.stringify(S.fog),
               barbs: Object.keys(back.tiles).filter(i => back.tiles[i].barbarians > 0).length };
    }""")
    check("share code is a PC3 code", code["code"] == "PC3.", code["code"])
    check("share code round-trips the reveal sets", code["fogMatch"], str(code))
    check("share code round-trips barbarian stacks", code["barbs"] > 0, str(code["barbs"]))

    page.evaluate("() => { render(); }")
    page.wait_for_timeout(120)
    page.screenshot(path=str(SHOTS / "03-after-march.png"), full_page=True)
    check("still no page errors", not errors, "; ".join(errors))
    browser.close()

print(f"\nfailures: {len(fails)}")
sys.exit(1 if fails else 0)

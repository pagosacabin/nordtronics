#!/usr/bin/env python3
"""0292a verification: drive the v1.1 page in Chromium and assert the spec's criteria.

Screenshots land in shots/. Every assertion prints PASS/FAIL; exit 1 on any FAIL.
"""
import json, pathlib, sys
from playwright.sync_api import sync_playwright

BASE = pathlib.Path("/home/astroboy/.hermes/profiles/cronrunner/cache/scratch/0292a")
SHOTS = BASE / "shots"
SHOTS.mkdir(exist_ok=True)
NEW = (BASE / "page-v11.html").as_uri()
OLD = (BASE / "live-page.html").as_uri()

fails = []
def check(name, cond, detail=""):
    print(f"{'PASS' if cond else 'FAIL'}  {name}" + (f"  [{detail}]" if detail else ""))
    if not cond:
        fails.append(name)

DUMP = """() => {
  const tiles = {};
  for (const id in S.tiles) {
    const t = S.tiles[id];
    tiles[id] = { terrain: t.terrain, name: t.name, owner: t.owner, armies: t.armies,
                  militia: t.militia, capitalSide: t.capitalSide,
                  treasure: t.treasure ? t.treasure.kind : null };
  }
  const dom = Array.from(document.querySelectorAll('#board [data-tile]')).map(b => ({
    id: b.getAttribute('data-tile'),
    cls: b.className,
    text: b.textContent,
    aria: b.getAttribute('aria-label')
  }));
  return { tiles, dom,
    colheads: Array.from(document.querySelectorAll('#colheads span')).map(s => s.textContent),
    verline: (document.getElementById('verLine') || {}).textContent || '',
    sub: (document.querySelector('p.sub') || {}).textContent || '',
    body: document.body.innerText.slice(0, 4000),
    ply: S.ply, turn: S.turn, gold: S.gold };
}"""

def manhattan(a, b):
    return abs("ABCDEFG".index(a[0]) - "ABCDEFG".index(b[0])) + abs(int(a[1:]) - int(b[1:]))

with sync_playwright() as p:
    browser = p.chromium.launch(args=["--no-sandbox"])
    page = browser.new_page(viewport={"width": 980, "height": 1500}, device_scale_factor=1)
    errors = []
    page.on("pageerror", lambda e: errors.append(str(e)))
    page.goto(NEW)
    page.wait_for_timeout(400)

    d = page.evaluate(DUMP)

    # --- criterion 1: a new game renders a 7x7 board ------------------------
    check("new game has 49 tiles", len(d["tiles"]) == 49, str(len(d["tiles"])))
    check("DOM renders 49 tile buttons", len(d["dom"]) == 49, str(len(d["dom"])))
    check("colheads A-G", d["colheads"] == list("ABCDEFG"), "".join(d["colheads"]))
    check("version line visible", "v1.1" in d["verline"], d["verline"].strip())
    check("subtitle says 7x7", "7\u00d77" in d["sub"], d["sub"].strip())

    hills = sorted(k for k, v in d["tiles"].items() if v["terrain"] == "hills")
    check("seven fixed hills", hills == sorted(["B1","C2","D4","F1","A5","D6","G3"]), str(hills))

    towns = {k: v for k, v in d["tiles"].items() if v["terrain"] == "town"}
    names = sorted(v["name"] for v in towns.values())
    check("four towns, correct names",
          names == ["Crossroads", "Millbrook", "Northford", "Southmere"], str(names))
    mil = sorted(v["militia"] for v in towns.values())
    check("town starting militia 1,2,1,1", mil == [1, 1, 1, 2], str(mil))
    check("towns are never on hills", not set(towns) & set(hills))

    caps = {k: v for k, v in d["tiles"].items() if v["terrain"] == "capital"}
    check("exactly two capitals", len(caps) == 2, str(sorted(caps)))
    rows = sorted(int(k[1:]) for k in caps)
    check("one capital in rows 1-2, one in rows 6-7",
          rows[0] <= 2 and rows[1] >= 6, str(rows))
    if len(caps) == 2:
        a, b = list(caps)
        check("capitals Manhattan >= 5", manhattan(a, b) >= 5, f"{a}-{b} = {manhattan(a,b)}")
        check("capitals not on hills", not set(caps) & set(hills))
        sides = sorted(v["capitalSide"] for v in caps.values())
        check("capitals are one per side", sides == ["ember", "nord"], str(sides))

    tr = [k for k, v in d["tiles"].items() if v["treasure"]]
    check("3 or 4 treasures", 3 <= len(tr) <= 4, str(len(tr)))
    strongholds = list(caps) + list(towns)
    check("treasures >= 2 from any capital/town",
          all(min(manhattan(t, s) for s in strongholds) >= 2 for t in tr), str(sorted(tr)))

    laid = page.evaluate("""() => {
      const b = document.getElementById('board');
      const btns = Array.from(b.querySelectorAll('[data-tile]'));
      const cols = Array.from(btns).map(x => x.getBoundingClientRect().left);
      const rows = Array.from(btns).map(x => x.getBoundingClientRect().top);
      const uniq = a => Array.from(new Set(a.map(v => Math.round(v))));
      const first = btns[0].getBoundingClientRect();
      const ver = document.getElementById('verLine').getBoundingClientRect();
      const head = document.querySelector('#colheads span:last-child').getBoundingClientRect();
      return {
        cssCols: getComputedStyle(b).gridTemplateColumns.split(' ').length,
        distinctCols: uniq(cols).length, distinctRows: uniq(rows).length,
        tileW: Math.round(first.width), tileH: Math.round(first.height),
        boardOverflow: b.scrollWidth - b.clientWidth,
        docOverflow: document.documentElement.scrollWidth - document.documentElement.clientWidth,
        verlineVisible: ver.width > 0 && ver.height > 0,
        lastColheadRight: Math.round(head.right), boardRight: Math.round(b.getBoundingClientRect().right),
        boardBottom: Math.round(b.getBoundingClientRect().bottom),
        viewportH: window.innerHeight
      };
    }""")
    check("board lays out 7 columns x 7 rows",
          laid["cssCols"] == 7 and laid["distinctCols"] == 7 and laid["distinctRows"] == 7, str(laid))
    check("no horizontal overflow", laid["boardOverflow"] <= 0 and laid["docOverflow"] <= 0, str(laid))
    check("tiles stay tappable (>=44px)", laid["tileW"] >= 44 and laid["tileH"] >= 44,
          f"{laid['tileW']}x{laid['tileH']}")
    # .colheads carries a pre-existing 2px side margin, so the last letter's
    # right edge sits exactly that far inside the board's right edge.
    check("colheads align to the board (within the 2px margin)",
          abs(laid["lastColheadRight"] - laid["boardRight"]) <= 2,
          f"{laid['lastColheadRight']} vs {laid['boardRight']}")

    page.screenshot(path=str(SHOTS / "01-7x7-new-game.png"), full_page=True)

    # --- criterion: fixed board (the engine's v1.1 layout) ------------------
    page.evaluate("() => { S = newState(fixedLayout()); render(); }")
    page.wait_for_timeout(200)
    f = page.evaluate(DUMP)
    fx = {k: v for k, v in f["tiles"].items() if v["terrain"] == "capital"}
    check("fixed board capitals B2/F6",
          {k: v["capitalSide"] for k, v in fx.items()} == {"B2": "nord", "F6": "ember"}, str(fx))
    ftown = {k: (v["name"], v["militia"]) for k, v in f["tiles"].items() if v["terrain"] == "town"}
    check("fixed board towns D1/G5/C5/E3",
          ftown == {"D1": ("Northford", 1), "G5": ("Crossroads", 2),
                    "C5": ("Southmere", 1), "E3": ("Millbrook", 1)}, str(ftown))
    page.screenshot(path=str(SHOTS / "02-7x7-fixed-board.png"), full_page=True)

    # --- criterion: town growth at turns 3, 6, 9, capped at 4 ---------------
    growth = page.evaluate("""() => {
      S = newState(fixedLayout()); render();
      const snap = () => Object.keys(S.tiles).filter(id => S.tiles[id].terrain === 'town')
        .sort().map(id => [id, S.tiles[id].militia, S.tiles[id].armies]);
      const out = { start: snap(), marks: {} };
      for (let i = 0; i < 9; i++) {
        endPly();
        if ([3, 6, 9].indexOf(S.ply) >= 0) out.marks[S.ply] = snap();
      }
      out.endPly = S.ply;
      out.log = S.log.filter(e => /Town growth/.test(e.text)).map(e => e.text);
      out.townTiles = Object.keys(S.tiles).filter(id => S.tiles[id].terrain === 'town').length;
      return out;
    }""")
    check("growth is due at ply 3/6/9", sorted(int(k) for k in growth["marks"].keys()) == [3, 6, 9],
          str(sorted(growth["marks"].keys())))
    m3 = {t[0]: t[1] for t in growth["marks"]["3"]}
    check("ply 3 adds exactly +1 militia to every town",
          m3 == {"C5": 2, "D1": 2, "E3": 2, "G5": 3}, str(m3))
    m6 = {t[0]: t[1] for t in growth["marks"]["6"]}
    check("ply 6 adds another +1 (cap 4 reached by Crossroads)",
          m6 == {"C5": 3, "D1": 3, "E3": 3, "G5": 4}, str(m6))
    m9 = {t[0]: t[1] for t in growth["marks"]["9"]}
    check("militia never exceeds 4", max(m9.values()) == 4 and min(m9.values()) == 4, str(m9))
    check("growth is logged", len(growth["log"]) == 3, str(growth["log"])[:200])
    check("neutral garrison follows the militia",
          all(t[1] == t[2] for t in growth["marks"]["9"]), str(growth["marks"]["9"]))

    # Intra-tile layout: coordinate, name, army badge and militia badge must not
    # sit on top of each other, on a grown board where both badges are present.
    page.evaluate("() => { S = newState(fixedLayout()); for (let i=0;i<2;i++) endPly(); render(); }")
    page.wait_for_timeout(150)
    ov = page.evaluate("""() => {
      const box = el => { const r = el.getBoundingClientRect(); return [r.left, r.top, r.right, r.bottom]; };
      const hit = (a, b) => Math.max(0, Math.min(a[2], b[2]) - Math.max(a[0], b[0])) *
                             Math.max(0, Math.min(a[3], b[3]) - Math.max(a[1], b[1]));
      const bad = [];
      document.querySelectorAll('#board [data-tile]').forEach(t => {
        const parts = ['.coord', '.tname', '.armies', '.militia', '.glyph']
          .map(sel => [sel, t.querySelector(sel)]).filter(x => x[1]);
        for (let i = 0; i < parts.length; i++)
          for (let j = i + 1; j < parts.length; j++) {
            const area = hit(box(parts[i][1]), box(parts[j][1]));
            if (area > 2) bad.push([t.getAttribute('data-tile'), parts[i][0], parts[j][0], Math.round(area)]);
          }
      });
      return bad;
    }""")
    check("no overlapping tile furniture", not ov, str(ov[:8]))
    page.wait_for_timeout(200)
    page.screenshot(path=str(SHOTS / "03-town-growth-ply3.png"), full_page=True)

    # --- criterion: an old 6x5 share code still loads unchanged -------------
    oldpage = browser.new_page()
    oldpage.goto(OLD)
    oldpage.wait_for_timeout(300)
    code = oldpage.evaluate("""() => {
      S = newState(fixedLayout());
      // a real played position: build one army at B5, then Nordhold ends its turn
      doBuild('nord', 'B5', 1);
      endPly();
      return encodeState();
    }""")
    oldboard = oldpage.evaluate("() => Object.keys(S.tiles).length")
    oldpage.close()
    check("old page emits a 30-tile PC1 code", code.startswith("PC1.") and oldboard == 30,
          f"{code[:12]}… tiles={oldboard}")

    page.evaluate("""(code) => {
      document.getElementById('modeSel').value = 'friend';
      document.getElementById('modeSel').dispatchEvent(new Event('change'));
      document.getElementById('friendIn').value = code;
      document.getElementById('friendLoadBtn').click();
    }""", code)
    page.wait_for_timeout(300)
    l = page.evaluate(DUMP)
    check("legacy code loads 30 tiles", len(l["tiles"]) == 30, str(len(l["tiles"])))
    check("legacy code renders 6 colheads", len(l["colheads"]) == 6, "".join(l["colheads"]))
    check("legacy DOM has 30 tiles", len(l["dom"]) == 30, str(len(l["dom"])))
    check("legacy board keeps its capitals",
          {k for k, v in l["tiles"].items() if v["terrain"] == "capital"} == {"B5", "E1"},
          str(sorted(k for k, v in l["tiles"].items() if v["terrain"] == "capital")))
    check("legacy board has three towns",
          len([1 for v in l["tiles"].values() if v["terrain"] == "town"]) == 3)
    check("legacy game does not grow towns",
          len([e for e in page.evaluate("() => S.log.map(x => x.text)") if "Town growth" in e]) == 0)
    check("legacy status line reports the load",
          "Loaded" in page.evaluate("() => document.getElementById('friendStatus').textContent"),
          page.evaluate("() => document.getElementById('friendStatus').textContent"))
    page.screenshot(path=str(SHOTS / "04-legacy-6x5-loaded.png"), full_page=True)

    # --- v1.1 share code round-trip ----------------------------------------
    page.evaluate("() => { S = newState(fixedLayout()); for (let i=0;i<4;i++) endPly(); render(); }")
    code3 = page.evaluate("() => encodeState()")
    back = page.evaluate("""(code) => {
      const st = decodeState(code);
      return { n: Object.keys(st.tiles).length,
               towns: Object.keys(st.tiles).filter(id => st.tiles[id].terrain === 'town')
                 .map(id => [id, st.tiles[id].militia]),
               ply: st.ply, gold: st.gold };
    }""", code3)
    check("PC3 round-trip keeps 49 tiles", code3.startswith("PC3.") and back["n"] == 49,
          f"{code3[:12]}… n={back['n']}")
    check("PC3 round-trip keeps grown militia",
          sorted(t[1] for t in back["towns"]) == sorted(
              t[1] for t in page.evaluate("() => Object.keys(S.tiles).filter(id=>S.tiles[id].terrain==='town').map(id=>[id,S.tiles[id].militia])")),
          str(back["towns"]))

    check("no page errors", not errors, "; ".join(errors)[:400])
    browser.close()

print("\nSHOTS:", sorted(p.name for p in SHOTS.iterdir()))
print("RESULT:", "ALL PASS" if not fails else f"{len(fails)} FAIL -> {fails}")
sys.exit(0 if not fails else 1)

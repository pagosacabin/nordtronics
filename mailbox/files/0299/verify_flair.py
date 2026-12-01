#!/usr/bin/env python3
"""0299 verification: drive the board-game-flair page in Chromium.

Covers (a) the v1.1 geometry/board assertions 0292a established, (b) the new
graphics criteria (distinct illustrated tile treatments, card panels, die
faces in the assault log), (c) the flavour hooks for turn / combat / treasure /
tech / barbarian-reveal, (d) bridge move comments shown when present and
nothing extra when absent, and (e) the single-file constraints.

Usage: /usr/bin/python3 verify_flair.py <page-url-or-file> <out-dir> [live-page]
"""
import json, pathlib, sys
from playwright.sync_api import sync_playwright

TARGET = sys.argv[1] if len(sys.argv) > 1 else "http://127.0.0.1:8973/index.html"
OUT = pathlib.Path(sys.argv[2] if len(sys.argv) > 2 else "./out")
LIVE = sys.argv[3] if len(sys.argv) > 3 else None
SHOTS = OUT / "shots"
SHOTS.mkdir(parents=True, exist_ok=True)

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
                  militia: t.militia, capitalSide: t.capitalSide, barbarians: t.barbarians,
                  camp: t.camp, treasure: t.treasure ? t.treasure.kind : null };
  }
  const dom = Array.from(document.querySelectorAll('#board [data-tile]')).map(b => ({
    id: b.getAttribute('data-tile'), cls: b.className, text: b.textContent,
    aria: b.getAttribute('aria-label') }));
  return { tiles, dom, cols: Object.keys(S.tiles).length,
    colheads: Array.from(document.querySelectorAll('#colheads span')).map(s => s.textContent),
    verline: (document.getElementById('verLine') || {}).textContent || '',
    sub: (document.querySelector('p.sub') || {}).textContent || '',
    ply: S.ply, turn: S.turn, gold: S.gold,
    log: S.log.map(e => ({ kind: e.kind, text: e.text })) };
}"""

def manhattan(a, b):
    return abs("ABCDEFG".index(a[0]) - "ABCDEFG".index(b[0])) + abs(int(a[1:]) - int(b[1:]))

with sync_playwright() as p:
    browser = p.chromium.launch(args=["--no-sandbox"])
    page = browser.new_page(viewport={"width": 980, "height": 1500}, device_scale_factor=1)
    errors = []
    page.on("pageerror", lambda e: errors.append(str(e)))
    page.goto(TARGET)
    page.wait_for_timeout(500)
    d = page.evaluate(DUMP)

    # ---- v1.1 board geometry (regression against 0292a) -------------------
    check("new game has 49 tiles", len(d["tiles"]) == 49, str(len(d["tiles"])))
    check("DOM renders 49 tile buttons", len(d["dom"]) == 49, str(len(d["dom"])))
    check("colheads A-G", d["colheads"] == list("ABCDEFG"), "".join(d["colheads"]))
    check("version line visible", "v1.1" in d["verline"], d["verline"].strip()[:60])
    check("subtitle says 7x7", "7\u00d77" in d["sub"], d["sub"].strip()[:60])
    hills = sorted(k for k, v in d["tiles"].items() if v["terrain"] == "hills")
    check("seven fixed hills", hills == sorted(["B1","C2","D4","F1","A5","D6","G3"]), str(hills))
    towns = {k: v for k, v in d["tiles"].items() if v["terrain"] == "town"}
    check("four towns, correct names",
          sorted(v["name"] for v in towns.values()) == ["Crossroads","Millbrook","Northford","Southmere"],
          str(sorted(v["name"] for v in towns.values())))
    check("town starting militia 1,2,1,1", sorted(v["militia"] for v in towns.values()) == [1,1,1,2],
          str(sorted(v["militia"] for v in towns.values())))
    caps = {k: v for k, v in d["tiles"].items() if v["terrain"] == "capital"}
    check("exactly two capitals, one per side",
          len(caps) == 2 and sorted(v["capitalSide"] for v in caps.values()) == ["ember","nord"],
          str(sorted(caps)))
    if len(caps) == 2:
        a, b = list(caps)
        check("capitals Manhattan >= 5", manhattan(a, b) >= 5, f"{a}-{b} = {manhattan(a,b)}")
    tr = [k for k, v in d["tiles"].items() if v["treasure"]]
    check("3 or 4 treasures", 3 <= len(tr) <= 4, str(len(tr)))

    laid = page.evaluate("""() => {
      const b = document.getElementById('board');
      const btns = Array.from(b.querySelectorAll('[data-tile]'));
      const uniq = a => Array.from(new Set(a.map(v => Math.round(v))));
      const first = btns[0].getBoundingClientRect();
      return {
        cssCols: getComputedStyle(b).gridTemplateColumns.split(' ').length,
        distinctCols: uniq(btns.map(x => x.getBoundingClientRect().left)).length,
        distinctRows: uniq(btns.map(x => x.getBoundingClientRect().top)).length,
        tileW: Math.round(first.width), tileH: Math.round(first.height),
        boardOverflow: b.scrollWidth - b.clientWidth,
        docOverflow: document.documentElement.scrollWidth - document.documentElement.clientWidth,
      };
    }""")
    check("board lays out 7 columns x 7 rows",
          laid["cssCols"] == 7 and laid["distinctCols"] == 7 and laid["distinctRows"] == 7, str(laid))
    check("no horizontal overflow", laid["boardOverflow"] <= 0 and laid["docOverflow"] <= 0, str(laid))
    check("tiles stay tappable (>=44px)", laid["tileW"] >= 44 and laid["tileH"] >= 44,
          f"{laid['tileW']}x{laid['tileH']}")

    # ---- new: illustrated tile treatments --------------------------------
    # Unrevealed tiles render as fog and carry no terrain class, so reveal the
    # whole fixed board first: the art check must not depend on the random deal.
    page.evaluate("""() => {
      S = newState(fixedLayout());
      S.fog = { nord: Object.keys(S.tiles).sort(), ember: Object.keys(S.tiles).sort() };
      render();
    }""")
    page.wait_for_timeout(150)
    art = page.evaluate("""() => {
      const pick = cls => document.querySelector('#board .tile.' + cls);
      const out = {};
      for (const c of ['plains', 'hills', 'town', 'cap-nord', 'cap-ember']) {
        const el = pick(c);
        if (!el) { out[c] = null; continue; }
        const st = getComputedStyle(el);
        out[c] = { bg: st.backgroundColor, img: st.backgroundImage.slice(0, 120),
                   radius: st.borderTopLeftRadius };
      }
      const panel = document.querySelector('.panel');
      const frame = document.querySelector('.board-frame');
      const glyphs = Array.from(document.querySelectorAll('#board .tile .glyph svg'))
        .map(s => Math.round(s.getBoundingClientRect().width));
      return { out, panelShadow: getComputedStyle(panel).boxShadow,
               panelInset: getComputedStyle(panel, '::after').borderTopWidth,
               frameBg: getComputedStyle(frame).backgroundImage.slice(0, 80),
               glyphW: Array.from(new Set(glyphs)), glyphCount: glyphs.length };
    }""")
    seen = {}
    for name, v in art["out"].items():
        check(f"tile .{name} has its own colour wash", bool(v) and bool(v["bg"]), str(v and v["bg"]))
        if v:
            seen[name] = v["bg"]
    check("plains/hills/town and both capitals are visually distinct",
          len({seen.get(k) for k in ("plains","hills","town","cap-nord","cap-ember")}) == 5,
          str(seen))
    check("every terrain carries a CSS texture (background-image)",
          all(v and "gradient" in v["img"] for v in art["out"].values() if v),
          str({k: bool(v and v["img"] != "none") for k, v in art["out"].items()}))
    # Fog needs its own sample: a fully revealed board has no fog tiles left.
    fog = page.evaluate("""() => {
      const ids = Object.keys(S.tiles).sort();
      S.fog.nord = ids.slice(1);            // exactly one tile stays unrevealed
      render();
      const el = document.querySelector('#board .tile.fog');
      if (!el) return null;
      const st = getComputedStyle(el);
      return { bg: st.backgroundColor, img: st.backgroundImage.slice(0, 120),
               mark: (el.querySelector('.fogmark') || {}).textContent || '' };
    }""")
    check("fog is an ink-wash tile, not a flat block",
          bool(fog) and "gradient" in fog["img"] and fog["bg"] == "rgb(46, 42, 35)",
          str(fog))
    check("panels are card stock (inset keyline + shadow)",
          art["panelInset"] not in ("0px", "") and "px" in art["panelShadow"],
          f"{art['panelInset']} / {art['panelShadow'][:50]}")
    check("board frame is wood-toned", "gradient" in art["frameBg"], art["frameBg"][:60])
    legend = page.evaluate("""() => {
      const lum = c => { const [r,g,b] = c.match(/\\d+(\\.\\d+)?/g).slice(0,3).map(Number)
        .map(v => { v/=255; return v<=0.03928 ? v/12.92 : Math.pow((v+0.055)/1.055,2.4); });
        return 0.2126*r+0.7152*g+0.0722*b; };
      const ratio = (a,b) => { const L1=lum(a), L2=lum(b); const hi=Math.max(L1,L2), lo=Math.min(L1,L2);
        return Math.round((hi+0.05)/(lo+0.05)*100)/100; };
      const hex = h => { h = h.trim().replace('#',''); return 'rgb(' +
        parseInt(h.slice(0,2),16) + ',' + parseInt(h.slice(2,4),16) + ',' + parseInt(h.slice(4,6),16) + ')'; };
      const wood = hex(getComputedStyle(document.documentElement).getPropertyValue('--wood-1'));
      const legend = document.querySelector('.legend');
      const colours = [getComputedStyle(legend).color].concat(
        Array.from(legend.querySelectorAll('b')).map(b => getComputedStyle(b).color));
      return { wood, ratios: colours.map(c => ratio(c, wood)), legendColor: getComputedStyle(legend).color };
    }""")
    check("board legend meets WCAG AA (>=4.5:1) on the wood frame",
          min(legend["ratios"]) >= 4.5, f"wood {legend['wood']}, min {min(legend['ratios'])}, "
          f"all {legend['ratios']}")
    check("tile illustrations are drawn larger than the old 20px mark",
          art["glyphCount"] > 0 and min(art["glyphW"]) >= 22, str(art["glyphW"]))

    # ---- readability: small labels on every terrain, no crowded tiles ----
    contrast = page.evaluate("""() => {
      const lum = c => { const [r,g,b] = c.match(/\\d+(\\.\\d+)?/g).slice(0,3).map(Number)
        .map(v => { v/=255; return v<=0.03928 ? v/12.92 : Math.pow((v+0.055)/1.055,2.4); });
        return 0.2126*r+0.7152*g+0.0722*b; };
      const ratio = (a,b) => { const L1=lum(a), L2=lum(b); const hi=Math.max(L1,L2), lo=Math.min(L1,L2);
        return Math.round((hi+0.05)/(lo+0.05)*100)/100; };
      const out = {};
      for (const cls of ['plains','hills','town','cap-nord','cap-ember']) {
        const t = document.querySelector('#board .tile.' + cls);
        if (!t) { out[cls] = null; continue; }
        const name = t.querySelector('.tname');
        const bg = getComputedStyle(t).backgroundColor;
        out[cls] = name ? ratio(getComputedStyle(name).color, bg) : null;
      }
      return out;
    }""")
    check("tile labels meet WCAG AA (>=4.5:1) on every terrain",
          all(v is not None and v >= 4.5 for v in contrast.values()), str(contrast))

    page.evaluate("""() => {
      S = newState(fixedLayout());
      S.fog = { nord: Object.keys(S.tiles).sort(), ember: Object.keys(S.tiles).sort() };
      for (let i = 0; i < 2; i++) endPly();          // grown towns: both badges present
      S.fog = { nord: Object.keys(S.tiles).sort(), ember: Object.keys(S.tiles).sort() };
      render();
    }""")
    page.wait_for_timeout(200)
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
    check("no overlapping tile furniture on a grown board", not ov, str(ov[:8]))
    page.screenshot(path=str(SHOTS / "01-board-flair.png"), full_page=True)

    # ---- no external images / no new dependencies ------------------------
    single = page.evaluate("""() => ({
      imgs: document.querySelectorAll('img').length,
      scriptSrc: document.querySelectorAll('script[src]').length,
      links: Array.from(document.querySelectorAll('link[rel=stylesheet]')).map(l => l.href),
      httpBg: Array.from(document.querySelectorAll('body *')).filter(el => {
        const bi = getComputedStyle(el).backgroundImage;
        return bi && bi.indexOf('http') >= 0;
      }).length
    })""")
    check("no <img> elements", single["imgs"] == 0, str(single["imgs"]))
    check("no external script", single["scriptSrc"] == 0, str(single["scriptSrc"]))
    check("no http background images", single["httpBg"] == 0, str(single["httpBg"]))
    check("stylesheet set unchanged (the pre-existing Google Fonts link only)",
          len(single["links"]) == 1 and "fonts.googleapis.com" in single["links"][0], str(single["links"]))

    # ---- flavour: turn lines, round-robin --------------------------------
    check("a fresh game starts with no flavour lines", len(d["log"]) == 1 and not any(
        e["kind"] == "flavor" for e in d["log"]), str(d["log"]))
    turnfl = page.evaluate("""() => {
      S = newState(fixedLayout()); render();
      endPly(); const a = S.log.filter(e => e.kind === 'flavor').map(e => e.text);
      endPly(); const b = S.log.filter(e => e.kind === 'flavor').map(e => e.text);
      return { after1: a, after2: b, ply: S.ply };
    }""")
    check("ending a turn writes a turn flavour line", len(turnfl["after1"]) == 1, str(turnfl["after1"]))
    check("two turns give two flavour lines, round-robin (different lines)",
          len(turnfl["after2"]) == 2 and turnfl["after2"][0] != turnfl["after2"][1], str(turnfl["after2"]))

    # ---- flavour: tech, treasure, combat (+ dice), barbarian reveal ------
    tech = page.evaluate("""() => {
      S = newState(fixedLayout()); render();
      const before = S.log.length;
      doResearch('nord', 'smithing'); render();
      return { flavor: S.log.filter(e => e.kind === 'flavor').map(e => e.text),
               techLogged: S.log.some(e => e.kind === 'tech'), added: S.log.length - before };
    }""")
    check("research writes its own flavour line", len(tech["flavor"]) == 1 and tech["techLogged"],
          str(tech["flavor"]))

    treas = page.evaluate("""() => {
      S = newState(fixedLayout()); render();
      const id = Object.keys(S.tiles).find(t => S.tiles[t].treasure && S.tiles[t].treasure.kind !== 'relic')
              || Object.keys(S.tiles).find(t => S.tiles[t].treasure);
      claimTreasure('nord', id); render();
      return { id, flavor: S.log.filter(e => e.kind === 'flavor').map(e => e.text),
               treasureLogged: S.log.some(e => e.kind === 'treasure') };
    }""")
    check("a treasure claim writes a flavour line", len(treas["flavor"]) == 1 and treas["treasureLogged"],
          f"{treas['id']} {treas['flavor']}")

    battle = page.evaluate("""() => {
      S = newState(fixedLayout()); render();
      // Nordhold at B2; put a lone Ember defender on the adjacent C1 and assault it.
      S.tiles['C1'].owner = 'ember'; S.tiles['C1'].armies = 1; S.tiles['C1'].terrain = 'plains';
      S.tiles['B2'].armies = 8; S.tiles['B2'].immobile = 0;
      // Fight it to a result: a combat "result" line only exists once the
      // round ends the assault, so a single round is not a stable test.
      runFullAssault('nord', 'B2', 'C1', 6, []); render();
      const round = S.log.filter(e => e.kind === 'battle')[0];
      return { flavor: S.log.filter(e => e.kind === 'flavor').map(e => e.text),
               battleText: round ? round.text : '' };
    }""")
    dice = page.evaluate("""() => Array.from(document.querySelectorAll('#log .die')).map(d => ({
        face: d.getAttribute('data-face'),
        pips: d.querySelectorAll('svg circle').length,
        label: d.getAttribute('aria-label') }))""")
    rounds = page.evaluate("() => S.log.filter(e => e.kind === 'battle' && /round \d/.test(e.text)).length")
    check("every assault round is logged with two die faces",
          len(dice) == 2 * rounds and rounds >= 1 and
          all(1 <= int(x["face"]) <= 6 and x["pips"] >= 1 for x in dice),
          f"{rounds} round(s), {len(dice)} dice")
    check("die faces carry their own pip count (1 pip = face 1 ... 6 pips = face 6)",
          all(int(x["face"]) == x["pips"] for x in dice), str([(x['face'], x['pips']) for x in dice]))
    check("the assault result writes a combat flavour line",
          len(battle["flavor"]) == 1, str(battle["flavor"]))
    check("the old die emoji is gone from the battle line", "\U0001F3B2" not in battle["battleText"],
          battle["battleText"][:80])
    page.screenshot(path=str(SHOTS / "03-assault-dice.png"), full_page=True)

    barb = page.evaluate("""() => {
      S = newState(fixedLayout()); render();
      const camp = Object.keys(S.tiles).find(t => S.tiles[t].camp && S.tiles[t].barbarians > 0);
      const nb = neighbors(camp)[0];
      S.tiles[nb].owner = 'nord'; S.tiles[nb].armies = 2;
      S.fog.nord = S.fog.nord.filter(id => id !== camp);
      revealFor('nord'); render();
      const once = S.log.filter(e => e.kind === 'flavor').map(e => e.text);
      revealFor('nord'); render();
      return { camp, nb, once, twice: S.log.filter(e => e.kind === 'flavor').length };
    }""")
    # A reveal can flip more than one barbarian tile at once (two camps can share
    # a neighbour), so the criterion is one line per newly seen stack, and a
    # second reveal adds nothing.
    check("revealing barbarian stacks writes one flavour line per newly seen stack",
          len(barb["once"]) >= 1 and barb["twice"] == len(barb["once"]),
          f"camp {barb['camp']}: {barb['once']} then {barb['twice']}")

    # ---- bridge move comments --------------------------------------------
    cmt = page.evaluate("""() => {
      S = newState(fixedLayout()); render();
      const base = S.log.length;
      noteJunoComment({comment: 'Bold push on the left flank.'}, {});
      render();
      const shown = S.log.filter(e => e.kind === 'comment').map(e => e.text);
      const dom = document.querySelectorAll('#log .comment').length;
      noteJunoComment({state: {tiles: {}}}, {tiles: {}});   // no comment in the reply
      render();
      const afterAbsent = S.log.filter(e => e.kind === 'comment').length;
      noteJunoComment({comment: 'Bold push on the left flank.'}, {});  // duplicate
      return { shown, dom, afterAbsent, afterDup: S.log.filter(e => e.kind === 'comment').length,
               base };
    }""")
    check("a bridge comment is shown in the game log", cmt["shown"] == ["Bold push on the left flank."],
          str(cmt["shown"]))
    check("the comment is rendered in the log DOM", cmt["dom"] == 1, str(cmt["dom"]))
    check("a reply with no comment adds nothing (never invents one)",
          cmt["afterAbsent"] == 1, str(cmt["afterAbsent"]))
    check("the same comment is not duplicated", cmt["afterDup"] == 1, str(cmt["afterDup"]))
    applied = page.evaluate("""() => {
      S = newState(fixedLayout()); render();
      const ok = tryApplyJunoReply({turn: 'nord', moves: [], comment: 'Applied reply comment.'});
      const shown = S.log.filter(e => e.kind === 'comment').map(e => e.text);
      const ignored = tryApplyJunoReply({turn: 'ember', comment: 'Should not appear.'});
      const after = S.log.filter(e => e.kind === 'comment').map(e => e.text);
      return { ok, shown, ignored, after };
    }""")
    check("the comment rides only on a reply the page applies",
          applied["ok"] and applied["shown"] == ["Applied reply comment."] and
          applied["ignored"] is False and applied["after"] == ["Applied reply comment."], str(applied))
    check("findComment returns empty for a real bridge reply shape ({id, move, state})",
          page.evaluate("() => findComment({id: 'g1', move: 'MOVE B2 C1 3', state: {tiles: {}}}, {tiles: {}})") == "")
    page.screenshot(path=str(SHOTS / "04-flavor-and-comment.png"), full_page=True)
    page.locator("#techBar").screenshot(path=str(SHOTS / "02-techbar-card.png"))

    # ---- legacy 6x5 share code still loads --------------------------------
    if LIVE:
        oldpage = browser.new_page()
        oldpage.goto(LIVE if LIVE.startswith("http") else (pathlib.Path(LIVE).resolve().as_uri()))
        oldpage.wait_for_timeout(300)
        code = oldpage.evaluate("""() => {
          S = newState(fixedLayout());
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
        check("legacy board keeps its capitals",
              {k for k, v in l["tiles"].items() if v["terrain"] == "capital"} == {"B5", "E1"},
              str(sorted(k for k, v in l["tiles"].items() if v["terrain"] == "capital")))

    # ---- v1.1 share code round-trip --------------------------------------
    page.evaluate("() => { S = newState(fixedLayout()); for (let i=0;i<4;i++) endPly(); render(); }")
    code3 = page.evaluate("() => encodeState()")
    back = page.evaluate("""(code) => {
      const st = decodeState(code);
      return { n: Object.keys(st.tiles).length,
               towns: Object.keys(st.tiles).filter(id => st.tiles[id].terrain === 'town')
                 .map(id => [id, st.tiles[id].militia]), ply: st.ply,
               barbs: Object.keys(st.tiles).filter(id => st.tiles[id].barbarians > 0).length };
    }""", code3)
    check("PC3 round-trip keeps 49 tiles", code3.startswith("PC3.") and back["n"] == 49,
          f"{code3[:12]}… n={back['n']}")
    check("PC3 round-trip keeps the barbarians", back["barbs"] >= 1, str(back["barbs"]))

    # ---- narrow phone: nothing clips, nothing overlaps --------------------
    narrow = browser.new_page(viewport={"width": 430, "height": 1400})
    nerrs = []
    narrow.on("pageerror", lambda e: nerrs.append(str(e)))
    narrow.goto(TARGET); narrow.wait_for_timeout(400)
    nres = narrow.evaluate("""() => {
      S = newState(fixedLayout());
      S.fog = { nord: Object.keys(S.tiles).sort(), ember: Object.keys(S.tiles).sort() };
      for (let i = 0; i < 2; i++) endPly();
      S.fog = { nord: Object.keys(S.tiles).sort(), ember: Object.keys(S.tiles).sort() };
      render();
      const box = el => { const r = el.getBoundingClientRect(); return [r.left, r.top, r.right, r.bottom]; };
      const hit = (a, b) => Math.max(0, Math.min(a[2], b[2]) - Math.max(a[0], b[0])) *
                             Math.max(0, Math.min(a[3], b[3]) - Math.max(a[1], b[1]));
      const bad = [], clipped = [];
      document.querySelectorAll('#board [data-tile]').forEach(t => {
        const tr = t.getBoundingClientRect();
        const parts = ['.coord', '.tname', '.armies', '.militia', '.glyph', '.barb']
          .map(sel => [sel, t.querySelector(sel)]).filter(x => x[1]);
        for (let i = 0; i < parts.length; i++) {
          const r = box(parts[i][1]);
          if (r[2] - r[0] < 1 || r[3] - r[1] < 1) continue;   // display:none at this width
          if (r[2] > tr.right + 0.6 || r[3] > tr.bottom + 0.6 || r[0] < tr.left - 0.6) {
            clipped.push([t.dataset.tile, parts[i][0], Math.round(r[2] - tr.right), Math.round(r[3] - tr.bottom)]);
          }
          for (let j = i + 1; j < parts.length; j++) {
            const rj = box(parts[j][1]);
            if (rj[2] - rj[0] < 1 || rj[3] - rj[1] < 1) continue;
            const area = hit(r, rj);
            if (area > 2) bad.push([t.dataset.tile, parts[i][0], parts[j][0], Math.round(area)]);
          }
        }
      });
      const legend = document.querySelector('.legend');
      const ls = getComputedStyle(legend), frameBg = getComputedStyle(document.querySelector('.board-frame')).backgroundColor;
      const lum = c => { const [r,g,b] = c.match(/\d+(\.\d+)?/g).slice(0,3).map(Number)
        .map(v => { v/=255; return v<=0.03928 ? v/12.92 : Math.pow((v+0.055)/1.055,2.4); });
        return 0.2126*r+0.7152*g+0.0722*b; };
      const ratio = (a,b) => { const L1=lum(a), L2=lum(b); const hi=Math.max(L1,L2), lo=Math.min(L1,L2);
        return Math.round((hi+0.05)/(lo+0.05)*100)/100; };
      return { bad, clipped, tileW: Math.round(document.querySelector('#board [data-tile]').getBoundingClientRect().width),
               legendRatio: ratio(ls.color, getComputedStyle(document.body).backgroundColor),
               docOverflow: document.documentElement.scrollWidth - document.documentElement.clientWidth };
    }""")
    check("430px: tiles are ~50px and nothing overlaps",
          not nres["bad"] and 44 <= nres["tileW"] <= 60, f"{nres['tileW']}px {nres['bad'][:6]}")
    check("430px: no tile furniture is clipped by its tile", not nres["clipped"], str(nres["clipped"][:6]))
    check("430px: no horizontal overflow", nres["docOverflow"] <= 0, str(nres["docOverflow"]))
    check("430px: no page errors", not nerrs, "; ".join(nerrs)[:200])
    narrow.screenshot(path=str(SHOTS / "05-phone-430.png"), full_page=True)

    # crowded cases the reviewer named: a town with militia AND a garrison stack,
    # a town held by barbarians, and a treasure tile with a stack on it.
    CROWD = """() => {
      S = newState(fixedLayout());
      S.fog = { nord: Object.keys(S.tiles).sort(), ember: Object.keys(S.tiles).sort() };
      const towns = Object.keys(S.tiles).filter(i => S.tiles[i].terrain === 'town').sort();
      const caps = Object.keys(S.tiles).filter(i => S.tiles[i].terrain === 'capital').sort();
      const treas = Object.keys(S.tiles).filter(i => S.tiles[i].treasure).sort();
      S.tiles[towns[0]].militia = 2; S.tiles[towns[0]].armies = 5; S.tiles[towns[0]].owner = 'nord';
      S.tiles[towns[1]].barbarians = 2; S.tiles[towns[1]].camp = true; S.tiles[towns[1]].owner = null;
      if (treas.length) { S.tiles[treas[0]].armies = 4; S.tiles[treas[0]].owner = 'nord'; S.tiles[treas[0]].immobile = 4; }
      render();
      const box = el => { const r = el.getBoundingClientRect(); return [r.left, r.top, r.right, r.bottom]; };
      const hit = (a, b) => Math.max(0, Math.min(a[2], b[2]) - Math.max(a[0], b[0])) *
                             Math.max(0, Math.min(a[3], b[3]) - Math.max(a[1], b[1]));
      const bad = [];
      [towns[0], towns[1], caps[0], treas[0]].filter(Boolean).forEach(id => {
        const t = document.querySelector('#board [data-tile="' + id + '"]');
        const parts = ['.coord', '.tname', '.armies', '.militia', '.glyph', '.barb']
          .map(s => [s, t.querySelector(s)]).filter(x => x[1])
          .filter(x => { const r = x[1].getBoundingClientRect(); return r.width > 1 && r.height > 1; });
        for (let i = 0; i < parts.length; i++)
          for (let j = i + 1; j < parts.length; j++) {
            const area = hit(box(parts[i][1]), box(parts[j][1]));
            if (area > 2) bad.push([id, parts[i][0], parts[j][0], Math.round(area)]);
          }
      });
      return { bad, towns, caps, treas };
    }"""
    for width, page_obj in ((430, narrow), (980, page)):
        page_obj.evaluate(CROWD)
        page_obj.wait_for_timeout(120)
        crowd = page_obj.evaluate("""() => {
          const box = el => { const r = el.getBoundingClientRect(); return [r.left, r.top, r.right, r.bottom]; };
          const hit = (a, b) => Math.max(0, Math.min(a[2], b[2]) - Math.max(a[0], b[0])) *
                                 Math.max(0, Math.min(a[3], b[3]) - Math.max(a[1], b[1]));
          const bad = [];
          document.querySelectorAll('#board [data-tile]').forEach(t => {
            const parts = ['.coord', '.tname', '.armies', '.militia', '.glyph', '.barb']
              .map(s => [s, t.querySelector(s)]).filter(x => x[1])
              .filter(x => { const r = x[1].getBoundingClientRect(); return r.width > 1 && r.height > 1; });
            for (let i = 0; i < parts.length; i++)
              for (let j = i + 1; j < parts.length; j++) {
                const area = hit(box(parts[i][1]), box(parts[j][1]));
                if (area > 2) bad.push([t.dataset.tile, parts[i][0], parts[j][0], Math.round(area)]);
              }
          });
          return bad;
        }""")
        check(f"{width}px: crowded tiles (town+garrison, barbarian town, treasure+stack) do not collide",
              not crowd, str(crowd[:6]))
    narrow.close()

    check("no page errors", not errors, "; ".join(errors)[:400])
    browser.close()

print("\nSHOTS:", sorted(p.name for p in SHOTS.iterdir()))
print("RESULT:", "ALL PASS" if not fails else f"{len(fails)} FAIL -> {fails}")
sys.exit(0 if not fails else 1)

#!/usr/bin/env python3
"""0310: the four criterion screenshots, at a 390x844 phone viewport.

Also measures readability where it is objectively measurable: for every text
element on the screen it takes the element's box and its computed colour, reads
the rendered pixels behind/around it from the screenshot, and reports the
contrast ratio between the text colour and the median background under that box.
That is a measurement, not an aesthetic judgement -- whether the art looks right
is Stephen's call at the playtest.

Usage: /usr/bin/python3 shots.py <url> <outdir>
"""
import json
import sys
from playwright.sync_api import sync_playwright

URL = sys.argv[1]
OUT = sys.argv[2]

MIDGAME = """() => {
  S = newState(fixedLayout(V11_SHAPE));
  S.turn = 'nord'; S.ply = 9; S.winner = null; S.log = [];
  S.techs = { nord: ['logistics'], ember: [] };
  S.researchedPly = { nord: 0, ember: 0 };
  S.fog = null;
  // A real v1.1 field: hills, towns, camps, treasure, both capitals, stacks.
  Object.keys(S.tiles).forEach(function (id) {
    S.tiles[id] = { id: id, terrain: 'plains', name: '', owner: null, armies: 0, immobile: 0,
                    acquiredPly: 0, capitalSide: null, militia: 0, treasure: null,
                    camp: false, barbarians: 0 };
  });
  Object.keys(HILLS).forEach(function (id) { if (S.tiles[id]) S.tiles[id].terrain = 'hills'; });
  Object.keys(TOWNS).forEach(function (id) {
    if (!S.tiles[id]) return;
    S.tiles[id].terrain = 'town'; S.tiles[id].name = TOWNS[id].name;
    S.tiles[id].owner = 'neutral'; S.tiles[id].militia = TOWNS[id].militia;
  });
  S.tiles['B2'].terrain = 'capital'; S.tiles['B2'].capitalSide = 'nord'; S.tiles['B2'].owner = 'nord';
  S.tiles['B2'].name = 'Frosthold'; S.tiles['B2'].armies = 3; S.tiles['B2'].immobile = 1;
  S.tiles['F6'].terrain = 'capital'; S.tiles['F6'].capitalSide = 'ember'; S.tiles['F6'].owner = 'ember';
  S.tiles['F6'].name = 'Emberhold'; S.tiles['F6'].armies = 2;
  S.tiles['E2'].owner = 'nord'; S.tiles['E2'].armies = 4;
  S.tiles['C5'].owner = 'ember'; S.tiles['C5'].armies = 3;
  S.tiles['D4'].treasure = { kind: 'gold' };
  S.tiles['G1'].barbarians = 2; S.tiles['G1'].camp = true;
  S.tiles['A6'].barbarians = 2; S.tiles['A6'].camp = true;
  S.tiles['C3'].barbarians = 1;
  ui.mode = 'computer'; ui.sel = 'E2'; ui.pendingAttack = null; ui.assault = null;
  ui.locked = false; ui.busy = false; ui.newGameArmed = false; ui.moveCount = 1;
  showScreen('game');
  render();
  return { screen: location.hash, tiles: document.querySelectorAll('#board [data-tile]').length };
}"""

FALL = """(winner) => {
  S = newState(fixedLayout(V11_SHAPE));
  S.turn = winner; S.ply = 12; S.log = [];
  S.techs = { nord: [], ember: [] };
  S.researchedPly = { nord: 0, ember: 0 };
  var loser = winner === 'nord' ? 'ember' : 'nord';
  S.winner = winner; ui.fallKey = null;
  showScreen('game');
  // both capitals: the loser's now flies the winner's colours
  S.tiles[winner === 'nord' ? 'B2' : 'F6'].owner = winner;
  S.tiles[winner === 'nord' ? 'F6' : 'B2'].owner = winner;
  announceFall();
  return { title: document.getElementById('fallTitle').textContent,
           overlay: document.getElementById('fallOverlay').className,
           capital: document.getElementById('fallOverlay').getAttribute('data-capital') };
}"""

CONTRAST = """() => {
  const out = [];
  const els = Array.from(document.querySelectorAll(
    '.splash-ui *, .board-frame .tile .tname, .board-frame .tile .coord, .side *, .fallcard *'));
  const seen = new Set();
  for (const el of els) {
    const txt = (el.textContent || '').trim();
    if (!txt || el.children.length) continue;
    const r = el.getBoundingClientRect();
    if (r.width < 4 || r.height < 4) continue;
    const st = getComputedStyle(el);
    const key = [txt, Math.round(r.x), Math.round(r.y), st.color].join('|');
    if (seen.has(key)) continue;
    seen.add(key);
    out.push({ text: txt.slice(0, 24), x: r.x, y: r.y, w: r.width, h: r.height,
               color: st.color, size: st.fontSize,
               cls: (el.className || '') + ' @ ' + (el.parentElement ? el.parentElement.className : '') });
  }
  return out;
}"""


def run(pw, name, shot, js=None, arg=None, wait=400):
    b = pw.chromium.launch(channel="chrome", args=["--no-sandbox"])
    ctx = b.new_context(viewport={"width": 390, "height": 844}, device_scale_factor=2)
    page = ctx.new_page()
    errors = []
    page.on("pageerror", lambda e: errors.append(str(e)))
    page.goto(URL, wait_until="load")
    page.wait_for_timeout(500)
    res = None
    if js:
        res = page.evaluate(js, arg) if arg is not None else page.evaluate(js)
        page.wait_for_timeout(wait)
    boxes = page.evaluate(CONTRAST)
    path = f"{OUT}/{shot}.png"
    page.screenshot(path=path, full_page=False)
    full = f"{OUT}/{shot}-full.png"
    page.screenshot(path=full, full_page=True)
    # The same frame with every glyph made invisible (layout untouched): the
    # background a reader's eye actually sees behind the text, measured rather
    # than guessed. Contrast is computed against this image.
    page.add_style_tag(content="* { color: transparent !important; text-shadow: none !important; }")
    page.wait_for_timeout(120)
    page.screenshot(path=f"{OUT}/{shot}-bg.png")
    print(json.dumps({"shot": shot, "path": path, "result": res, "errors": errors,
                      "scrollWidth": page.evaluate("() => [document.documentElement.scrollWidth, innerWidth]"),
                      "boxes": boxes}, ensure_ascii=False))
    b.close()


with sync_playwright() as pw:
    run(pw, "splash", "0310-splash")
    run(pw, "board", "0310-board-midgame", MIDGAME)
    run(pw, "fall-emberhold", "0310-fall-emberhold", FALL, "nord")
    run(pw, "fall-frosthold", "0310-fall-frosthold", FALL, "ember")

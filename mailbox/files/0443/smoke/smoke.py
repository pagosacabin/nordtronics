#!/usr/bin/env python3
"""0443 smoke — one tile-family test run (forest ground v2), preview only.

Drives a scratch copy of the Pocket Conquest page (0440 graphics-layer tree,
679f95d) and swaps ONLY the forest ground painting for the candidate
`art/tile-forest-v2.webp` (lighting/texture normalised into the hills+plains
band). Captures, at small phone 320, phone 390 and desktop 1280:
  board-base-<w>.png / board-cand-<w>.png  the real seeded 8x8 board
  strip-<w>.png                            plains | hills | forest-base | forest-candidate
No repo file is touched; nothing is deployed.
"""
import sys, os, json
from playwright.sync_api import sync_playwright

PAGE = sys.argv[1]
OUT = sys.argv[2]
os.makedirs(OUT, exist_ok=True)
CAND = "file://" + os.path.abspath(os.path.join(PAGE, "art", "tile-forest-v2.webp"))

SEED_PRE = """
(function () { var s = 20261215;
  Math.random = function () { s = (s * 1103515245 + 12345) % 2147483648; return s / 2147483648; };
})();
"""

BUILD = """() => {
  setBoardSize('8x8');
  S = newState(); S.fogOn = false; S.turn = 'nord'; S.ply = 17; S.winner = null;
  var caps = {}, towns = [];
  Object.keys(S.tiles).forEach(function (id) {
    var t = S.tiles[id];
    if (t.terrain === 'capital') caps[t.capitalSide] = id;
    if (t.terrain === 'town') towns.push(id);
  });
  S.tiles[caps.nord].owner = 'nord'; S.tiles[caps.nord].armies = 12;
  S.tiles[caps.ember].owner = 'ember'; S.tiles[caps.ember].armies = 12;
  if (towns.length) { S.tiles[towns[0]].owner = 'nord'; S.tiles[towns[0]].armies = 7; }
  S.fog = { nord: Object.keys(S.tiles), ember: Object.keys(S.tiles) };
  ui.started = true; ui.mode = 'computer'; ui.localSide = 'nord';
  ui.sel = null; ui.assault = null; ui.moveCount = 0;
  setDrama(false); if (typeof zoomTo === 'function') zoomTo(1); showScreen('game'); render();
  document.querySelectorAll('.sheet.open').forEach(function (s) { s.classList.remove('open'); });
  document.getAnimations().forEach(function (a) { try { a.pause(); a.currentTime = 0; } catch (e) {} });
  var c = {};
  Object.keys(S.tiles).forEach(function (id) { c[S.tiles[id].terrain] = (c[S.tiles[id].terrain] || 0) + 1; });
  return c;
}"""

STRIP_HTML = """(candUrl) => {
  var old = document.getElementById('smoke-strip'); if (old) old.remove();
  var d = document.createElement('div');
  d.id = 'smoke-strip';
  d.style.cssText = 'position:fixed;left:0;top:0;z-index:99999;background:#2a1c0c;padding:8px;';
  d.innerHTML = '<div class="board" style="grid-template-columns:repeat(4,minmax(0,1fr));width:min(88vw,520px);gap:5px">' +
    '<button class="tile plains" id="st-plains"></button>' +
    '<button class="tile hills" id="st-hills"></button>' +
    '<button class="tile forest" id="st-forest-base"></button>' +
    '<button class="tile forest" id="st-forest-cand"></button>' +
    '</div>';
  document.body.appendChild(d);
  document.getElementById('st-forest-cand').style.setProperty('--art-tile_forest', 'url("' + candUrl + '")');
  return 1;
}"""

with sync_playwright() as pw:
    b = pw.chromium.launch()
    stats = {}
    for name, vw in (("small", {"width": 320, "height": 568}),
                     ("phone", {"width": 390, "height": 844}),
                     ("desktop", {"width": 1280, "height": 800})):
        pg = b.new_page(viewport=vw, device_scale_factor=2)
        pg.add_init_script(SEED_PRE)
        pg.goto("file://" + os.path.abspath(os.path.join(PAGE, "index.html")),
                wait_until="domcontentloaded", timeout=120000)
        pg.wait_for_function("() => typeof renderBoard === 'function'")
        counts = pg.evaluate(BUILD)
        pg.wait_for_timeout(600)
        pg.locator("#board").screenshot(path=f"{OUT}/board-base-{name}.png")
        pg.screenshot(path=f"{OUT}/page-base-{name}.png", full_page=True)

        pg.evaluate(STRIP_HTML, CAND)
        pg.wait_for_timeout(500)
        pg.locator("#smoke-strip").screenshot(path=f"{OUT}/strip-{name}.png")
        pg.evaluate("() => document.getElementById('smoke-strip').remove()")

        pg.add_style_tag(content=f':root {{ --art-tile_forest: url("{CAND}"); }}')
        pg.wait_for_timeout(900)
        pg.evaluate("() => document.getAnimations().forEach(a => { try { a.pause(); a.currentTime = 0; } catch (e) {} })")
        pg.wait_for_timeout(200)
        pg.locator("#board").screenshot(path=f"{OUT}/board-cand-{name}.png")
        pg.screenshot(path=f"{OUT}/page-cand-{name}.png", full_page=True)
        stats[name] = counts
        pg.close()
    b.close()

print(json.dumps(stats))

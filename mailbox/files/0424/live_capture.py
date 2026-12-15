#!/usr/bin/env python3
"""0424: capture the LIVE preview with the seeded deterministic board (same seed
as det_capture.py) to prove the painted forest tile is what nordtronics.io serves."""
import os, sys
from playwright.sync_api import sync_playwright

OUT = sys.argv[1] if len(sys.argv) > 1 else "."
SEED_RNG = """
(() => {
  let s = 20261215 >>> 0;
  Math.random = () => {
    s |= 0; s = (s + 0x6D2B79F5) | 0;
    let t = Math.imul(s ^ (s >>> 15), 1 | s);
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
})();
"""
SEED = r"""
() => {
  S = newState(); S.fogOn = false; S.turn = 'nord'; S.ply = 17; S.winner = null;
  Object.keys(S.tiles).forEach(function (x) {
    var t = S.tiles[x];
    if (t.terrain === 'capital') return;
    t.owner = null; t.armies = 0; t.militia = 0; t.treasure = null; t.camp = false;
    t.barbarians = 0; t.immobile = 0; t.spent = 0; t.capitalSide = null;
  });
  var forest = Object.keys(S.tiles).filter(function (x) { return S.tiles[x].terrain === 'forest'; }).sort()[0];
  if (!forest) return { forest: null };
  var ns = neighbors(forest);
  ns.slice(0, 2).forEach(function (y) { if (S.tiles[y].terrain !== 'capital') { S.tiles[y].owner = 'nord'; S.tiles[y].armies = 3; } });
  S.fog = { nord: Object.keys(S.tiles), ember: Object.keys(S.tiles) };
  ui.started = true; ui.mode = 'friend'; ui.localSide = 'nord'; ui.assault = null; ui.sel = null;
  ui.moveCount = 0; render();
  return { forest: forest, ns: ns };
}
"""

with sync_playwright() as pw:
    br = pw.chromium.launch()
    pg = br.new_page(viewport={"width": 390, "height": 844}, device_scale_factor=2)
    pg.add_init_script(SEED_RNG)
    pg.goto("https://nordtronics.io/pocket-conquest-preview/", wait_until="domcontentloaded", timeout=120000)
    pg.wait_for_timeout(800)
    pg.evaluate("""() => { ui.started = true;
       if (typeof showScreen === 'function') { try { showScreen('game'); } catch (e) {} }
       var g = document.getElementById('screen-game'); if (g) g.classList.add('on'); }""")
    info = pg.evaluate(SEED, {})
    pg.wait_for_function("() => Array.prototype.every.call(document.querySelectorAll('.tile .terrain-icon'), function (p) { return p.complete && p.naturalWidth > 0; })", timeout=30000)
    css = pg.evaluate("() => Array.prototype.map.call(document.styleSheets, function (s) { return s.href || 'inline'; })")
    art = pg.evaluate("""() => { var rs = getComputedStyle(document.documentElement);
        return rs.getPropertyValue('--art-tile_forest').trim(); }""")
    bg = pg.evaluate("""() => { var el = document.querySelector('#board .tile.forest');
        return el ? getComputedStyle(el).backgroundImage : null; }""")
    print("info", info, "css", css, "forestVar", art, "bgHasForest", bool(bg and 'tile-forest' in bg))
    for drama, name in ((True, "diamond"), (False, "flat")):
        pg.evaluate("(d) => { setDrama(d); if (typeof zoomTo === 'function') zoomTo(1); render(); }", drama)
        pg.wait_for_timeout(400)
        path = os.path.join(OUT, "live-forest-%s.png" % name)
        pg.query_selector("#board").screenshot(path=path)
        print("shot", path)
    br.close()

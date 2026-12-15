#!/usr/bin/env python3
import os, sys
from playwright.sync_api import sync_playwright

OUT = sys.argv[2]
os.makedirs(OUT, exist_ok=True)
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
  // revealed neighbours owned by nord so they read clearly next to the forest
  ns.slice(0, 2).forEach(function (y) { if (S.tiles[y].terrain !== 'capital') { S.tiles[y].owner = 'nord'; S.tiles[y].armies = 3; } });
  S.fog = { nord: Object.keys(S.tiles), ember: Object.keys(S.tiles) };
  ui.started = true; ui.mode = 'friend'; ui.localSide = 'nord'; ui.assault = null; ui.sel = null;
  ui.moveCount = 0; render();
  return { forest: forest, ns: ns };
}
"""

def shoot(pw, url, tag):
    br = pw.chromium.launch()
    pg = br.new_page(viewport={"width": 390, "height": 844}, device_scale_factor=2)
    pg.goto(url, wait_until="domcontentloaded", timeout=120000)
    pg.wait_for_timeout(800)
    pg.evaluate("""() => { ui.started = true;
       if (typeof showScreen === 'function') { try { showScreen('game'); } catch (e) {} }
       var g = document.getElementById('screen-game'); if (g) g.classList.add('on'); }""")
    info = pg.evaluate(SEED, {})
    pg.wait_for_function("() => Array.prototype.every.call(document.querySelectorAll('.tile .terrain-icon'), function (p) { return p.complete && p.naturalWidth > 0; })", timeout=30000)
    for drama, name in ((True, "diamond"), (False, "flat")):
        pg.evaluate("(d) => { setDrama(d); if (typeof zoomTo === 'function') zoomTo(1); render(); }", drama)
        pg.wait_for_timeout(400)
        path = os.path.join(OUT, "%s-forest-%s.png" % (tag, name))
        pg.query_selector("#board").screenshot(path=path)
        print("shot", path, info)
    br.close()

with sync_playwright() as pw:
    shoot(pw, sys.argv[1], sys.argv[3])

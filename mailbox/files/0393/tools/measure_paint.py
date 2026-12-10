#!/usr/bin/python3
"""Measure what the barbarian piece actually paints on a 390 px phone tile."""
import io
import os
import sys

import numpy as np
from PIL import Image
from playwright.sync_api import sync_playwright

PAGE = sys.argv[1] if len(sys.argv) > 1 else "http://127.0.0.1:8996/index.html"
D = sys.argv[2] if len(sys.argv) > 2 else "/tmp/0393-shots"

SETUP = """() => {
  localStorage.setItem('pc-boardsize', '7');
  setDrama(false); localStorage.removeItem('pc-save');
  S = newState(); S.winner = null; S.turn = 'nord'; S.ply = 1; S.fogOn = true;
  var all = Object.keys(S.tiles);
  S.fog = {nord: all.slice(), ember: []};
  all.forEach(function (id) {
    var t = S.tiles[id];
    if (t.capitalSide) return;
    t.terrain = 'plains'; t.treasure = null; t.camp = false; t.barbarians = 0;
    t.militia = 0; t.armies = 0; t.owner = null;
  });
  S.tiles['C3'].barbarians = 7; S.tiles['C3'].camp = true;
  ui.started = true; ui.mode = 'friend'; ui.localSide = 'nord';
  ui.sel = null; ui.assault = null; ui.busy = false;
  showScreen('game'); zoomReset(); render(); window.scrollTo(0, 0);
}"""

CLIP = """() => { var t = document.querySelector('#board [data-tile="C3"]'); var r = t.getBoundingClientRect();
  return {x: r.x, y: r.y, width: r.width, height: r.height}; }"""

with sync_playwright() as pw:
    b = pw.chromium.launch()
    pg = b.new_page(viewport={"width": 390, "height": 844}, has_touch=True, is_mobile=True)
    pg.goto(PAGE); pg.wait_for_timeout(1000)
    pg.evaluate(SETUP); pg.wait_for_timeout(300)
    clip = pg.evaluate(CLIP)
    on = np.asarray(Image.open(io.BytesIO(pg.screenshot(clip=clip))).convert("RGB")).astype(int)
    pg.evaluate("""() => { var s = document.createElement('style'); s.id = 'hide-barb';
      s.textContent = '.p-barb{visibility:hidden!important}'; document.head.appendChild(s); }""")
    pg.wait_for_timeout(200)
    off = np.asarray(Image.open(io.BytesIO(pg.screenshot(clip=clip))).convert("RGB")).astype(int)
    d = np.abs(on - off).max(axis=2)
    painted = int((d > 12).sum())
    tile = clip["width"] * clip["height"]
    print("tile box %.0fx%.0f = %d px" % (clip["width"], clip["height"], tile))
    print("piece paints %d px (%.1f%% of the tile box), max channel delta %d"
          % (painted, 100.0 * painted / tile, int(d.max())))
    print("mean luminance with piece %.1f, without %.1f (delta %+.1f)"
          % (on.mean(), off.mean(), on.mean() - off.mean()))
    b.close()

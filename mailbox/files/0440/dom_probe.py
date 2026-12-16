#!/usr/bin/env python3
"""0440 determinism probe: seed Math.random before any page script runs, build the
same board, then dump #board outerHTML + a full-page screenshot. Run on the base
and the refactored page and diff."""
import sys, hashlib
from playwright.sync_api import sync_playwright

url, out_prefix = sys.argv[1], sys.argv[2]

SEED_PRE = """
(function () { var s = 20261215;
  Math.random = function () { s = (s * 1103515245 + 12345) % 2147483648; return s / 2147483648; };
})();
"""

BUILD = """() => {
  setBoardSize('8x8');
  S = newState(); S.fogOn = true; S.turn = 'nord'; S.ply = 17; S.winner = null;
  var caps = {}, towns = [];
  Object.keys(S.tiles).forEach(function (id) {
    var t = S.tiles[id];
    if (t.terrain === 'capital') caps[t.capitalSide] = id;
    if (t.terrain === 'town') towns.push(id);
  });
  S.tiles[caps.nord].owner = 'nord'; S.tiles[caps.nord].armies = 12;
  S.tiles[caps.ember].owner = 'ember'; S.tiles[caps.ember].armies = 12;
  if (towns.length) { S.tiles[towns[0]].owner = 'nord'; S.tiles[towns[0]].armies = 7; }
  S.fog = { nord: Object.keys(S.tiles), ember: [caps.nord, caps.ember] };
  ui.started = true; ui.mode = 'computer'; ui.localSide = 'nord';
  ui.sel = caps.nord; ui.assault = null; ui.moveCount = 0;
  setDrama(true); if (typeof zoomTo === 'function') zoomTo(1); render();
  return document.getElementById('board').outerHTML;
}"""

with sync_playwright() as pw:
    b = pw.chromium.launch()
    for name, vw in (("phone", {"width": 390, "height": 844}), ("desktop", {"width": 1280, "height": 800})):
        pg = b.new_page(viewport=vw, device_scale_factor=2)
        pg.add_init_script(SEED_PRE)
        pg.goto(url, wait_until="domcontentloaded", timeout=120000)
        pg.wait_for_function("() => typeof renderBoard === 'function'")
        html = pg.evaluate(BUILD)
        pg.wait_for_timeout(400)
        html2 = pg.evaluate("() => document.getElementById('board').outerHTML")
        pg.screenshot(path="%s-%s.png" % (out_prefix, name), full_page=True)
        print("%s html sha256=%s bytes=%d stable=%s" % (
            name, hashlib.sha256(html2.encode()).hexdigest(), len(html2), html == html2))
        open("%s-%s.html" % (out_prefix, name), "w").write(html2)
    b.close()

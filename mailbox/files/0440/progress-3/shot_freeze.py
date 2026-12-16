#!/usr/bin/env python3
"""0440 progress 3 screenshot probe with animations frozen.

Same seeded build as dom_probe.py, but every running animation is paused at
currentTime 0 before the shot, so the raster is a static frame of the cascade
(no mid-flight opacity/filter noise). Prints the #board html sha and writes
<out>-<viewport>.png.

Usage: shot_freeze.py <url> <out_prefix>
"""
import hashlib
import sys

from playwright.sync_api import sync_playwright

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
  document.getAnimations().forEach(function (a) { try { a.pause(); a.currentTime = 0; } catch (e) {} });
  return document.getElementById('board').outerHTML;
}"""


def main():
    url, out = sys.argv[1], sys.argv[2]
    with sync_playwright() as pw:
        b = pw.chromium.launch()
        for name, vw in (("phone", {"width": 390, "height": 844}), ("desktop", {"width": 1280, "height": 800})):
            pg = b.new_page(viewport=vw, device_scale_factor=2)
            pg.add_init_script(SEED_PRE)
            pg.goto(url, wait_until="domcontentloaded", timeout=120000)
            pg.wait_for_function("() => typeof renderBoard === 'function'")
            pg.evaluate(BUILD)
            pg.wait_for_timeout(300)
            pg.evaluate("() => document.getAnimations().forEach(a => { try { a.pause(); a.currentTime = 0; } catch (e) {} })")
            pg.wait_for_timeout(150)
            html = pg.evaluate("() => document.getElementById('board').outerHTML")
            pg.screenshot(path="%s-%s.png" % (out, name), full_page=True)
            print("%s html sha256=%s" % (name, hashlib.sha256(html.encode()).hexdigest()))
            pg.close()
        b.close()


if __name__ == "__main__":
    main()

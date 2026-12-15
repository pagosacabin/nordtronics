#!/usr/bin/env python3
"""0424 verification capture: seeded Math.random so before/after boards are identical.

Board gen consumes Math.random everywhere (01-board.js), so the plain capture
script's before/after pair has different boards. Seeding Math.random before any
page script runs makes layout deterministic; the only remaining difference
between the two trees is the forest icon asset.
Usage: det_capture.py <page_dir> <out_dir> <tag>
"""
import functools, os, sys, threading
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from playwright.sync_api import sync_playwright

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

class Quiet(SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass

def shoot(pw, base_url, out, tag):
    br = pw.chromium.launch()
    pg = br.new_page(viewport={"width": 390, "height": 844}, device_scale_factor=2)
    pg.add_init_script(SEED_RNG)
    pg.goto(base_url, wait_until="domcontentloaded", timeout=120000)
    pg.wait_for_timeout(800)
    pg.evaluate("""() => { ui.started = true;
       if (typeof showScreen === 'function') { try { showScreen('game'); } catch (e) {} }
       var g = document.getElementById('screen-game'); if (g) g.classList.add('on'); }""")
    info = pg.evaluate(SEED, {})
    pg.wait_for_function("() => Array.prototype.every.call(document.querySelectorAll('.tile .terrain-icon'), function (p) { return p.complete && p.naturalWidth > 0; })", timeout=30000)
    for drama, name in ((True, "diamond"), (False, "flat")):
        pg.evaluate("(d) => { setDrama(d); if (typeof zoomTo === 'function') zoomTo(1); render(); }", drama)
        pg.wait_for_timeout(400)
        path = os.path.join(out, "%s-forest-%s.png" % (tag, name))
        pg.query_selector("#board").screenshot(path=path)
        print("shot", path, info, flush=True)
    br.close()

page_dir, out, tag = sys.argv[1], sys.argv[2], sys.argv[3]
os.makedirs(out, exist_ok=True)
handler = functools.partial(Quiet, directory=page_dir)
srv = ThreadingHTTPServer(("127.0.0.1", 0), handler)
threading.Thread(target=srv.serve_forever, daemon=True).start()
url = "http://127.0.0.1:%d/" % srv.server_address[1]
print("serving", page_dir, "at", url, flush=True)
with sync_playwright() as pw:
    shoot(pw, url, out, tag)
srv.shutdown()
print("done", tag)

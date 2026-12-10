#!/usr/bin/python3
"""0393 screenshots: the barbarian piece on the board, fog on/off, and the
capture beat with the piece in place.  Not a proof by itself -- the assertions
live in tests/proof_0374_pieces.py and tests/proof_0393_drama.py; these PNGs are
what Juno and Stephen judge.

Usage: /usr/bin/python3 shots_0393.py [page_url] [outdir]
"""
import os
import sys

from playwright.sync_api import sync_playwright

PAGE = sys.argv[1] if len(sys.argv) > 1 else "http://127.0.0.1:8996/index.html"
OUT = sys.argv[2] if len(sys.argv) > 2 else "/tmp/0393-shots"
os.makedirs(OUT, exist_ok=True)

SETUP = """(o) => {
  localStorage.setItem('pc-boardsize', '7');
  setDrama(!!o.drama);
  localStorage.removeItem('pc-save');
  S = newState(); S.winner = null; S.turn = 'nord'; S.ply = 1; S.fogOn = true;
  var all = Object.keys(S.tiles);
  S.fog = {nord: all.filter(function (id) { return id !== 'B6'; }), ember: []};
  all.forEach(function (id) {
    var t = S.tiles[id];
    if (t.capitalSide) return;
    t.terrain = 'plains'; t.treasure = null; t.camp = false; t.barbarians = 0;
    t.militia = 0; t.armies = 0; t.owner = null;
  });
  // a seen camp with a stack, and a fogged camp, side by side
  S.tiles['C3'].barbarians = 7; S.tiles['C3'].camp = true;
  S.tiles['D3'].barbarians = 4; S.tiles['D3'].camp = true;
  S.fog.nord = S.fog.nord.filter(function (id) { return id !== 'D3'; });
  // a player stack for scale
  S.tiles['C4'].owner = 'nord'; S.tiles['C4'].armies = 3; S.tiles['C4'].spent = 0;
  S.tiles['D4'].owner = 'ember'; S.tiles['D4'].armies = 2; S.tiles['D4'].spent = 0;
  ui.started = true; ui.mode = 'friend'; ui.localSide = 'nord';
  ui.sel = null; ui.assault = null; ui.busy = false;
  showScreen('game'); zoomReset(); render(); window.scrollTo(0, 0);
}"""

TOWER = """(id) => {
  var t = document.querySelector('#board [data-tile="' + id + '"]');
  var r = t.getBoundingClientRect();
  return {x: Math.max(0, r.left - 6), y: Math.max(0, r.top - 6), width: r.width + 12, height: r.height + 12};
}"""

REVEAL = """() => { S.fog.nord.push('D3'); render(); return true; }"""

with sync_playwright() as pw:
    browser = pw.chromium.launch()
    pg = browser.new_page(viewport={"width": 390, "height": 844}, has_touch=True, is_mobile=True)
    pg.goto(PAGE)
    pg.wait_for_timeout(1200)

    for drama, label in ((True, "diamond"), (False, "flat")):
        pg.evaluate(SETUP, {"drama": drama})
        pg.wait_for_timeout(400)
        pg.screenshot(path=os.path.join(OUT, "0393-%s-board-fog.png" % label), full_page=True)
        pg.screenshot(path=os.path.join(OUT, "0393-%s-camp-seen.png" % label), clip=pg.evaluate(TOWER, "C3"))
        pg.screenshot(path=os.path.join(OUT, "0393-%s-camp-fogged.png" % label), clip=pg.evaluate(TOWER, "D3"))
        pg.evaluate(REVEAL)
        pg.wait_for_timeout(300)
        pg.screenshot(path=os.path.join(OUT, "0393-%s-camp-revealed.png" % label), clip=pg.evaluate(TOWER, "D3"))
        # 2.5x close-up of the seen camp, where the piece is judged
        pg.evaluate("(z) => { zoomTo(z); }", 2.5)
        pg.wait_for_timeout(350)
        pg.screenshot(path=os.path.join(OUT, "0393-%s-camp-2p5x.png" % label), clip=pg.evaluate(TOWER, "C3"))
        pg.evaluate("() => { zoomReset(); }")
        pg.wait_for_timeout(250)

    # the capture beat with the barbarian piece on the tile
    pg.evaluate(SETUP, {"drama": True})
    pg.wait_for_timeout(300)
    beat = pg.evaluate("""() => {
      var t = S.tiles['C3'];
      var before = {owner: S.tiles['A1'].owner, barbs: S.tiles['A1'].barbarians};
      return before;
    }""")
    pg.evaluate("""() => {
      // seed a town next to a big barbarian stack, then let the phase walk it in
      S.tiles['A1'].terrain = 'town'; S.tiles['A1'].owner = 'nord'; S.tiles['A1'].militia = 1;
      S.tiles['A1'].armies = 0; S.tiles['A1'].barbsSeen = true;
      S.tiles['A2'].camp = true; S.tiles['A2'].barbarians = 12;
      S.fog.nord.push('A1'); S.fog.nord.push('A2');
      render();
    }""")
    pg.wait_for_timeout(250)
    pg.screenshot(path=os.path.join(OUT, "0393-beat-before.png"), clip=pg.evaluate(TOWER, "A1"))
    pg.evaluate("() => { barbarianPhase(); render(); }")
    pg.wait_for_timeout(120)
    pg.screenshot(path=os.path.join(OUT, "0393-beat-120ms.png"), clip=pg.evaluate(TOWER, "A1"))
    pg.wait_for_timeout(180)
    pg.screenshot(path=os.path.join(OUT, "0393-beat-300ms.png"), clip=pg.evaluate(TOWER, "A1"))
    pg.wait_for_timeout(600)
    pg.screenshot(path=os.path.join(OUT, "0393-beat-settled.png"), clip=pg.evaluate(TOWER, "A1"))
    pg.screenshot(path=os.path.join(OUT, "0393-beat-board-settled.png"), full_page=True)
    print("wrote", len(os.listdir(OUT)), "files to", OUT)
    browser.close()

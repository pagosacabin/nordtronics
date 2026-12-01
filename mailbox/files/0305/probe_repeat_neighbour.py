
import sys
from playwright.sync_api import sync_playwright
URL = sys.argv[1]; LABEL = sys.argv[2]
FIX = """(opts) => {
  S = newState(fixedLayout(V11_SHAPE)); S.fog = null; S.turn='nord'; S.ply=1; S.winner=null; S.log=[];
  S.techs = {nord: [], ember: []};
  Object.keys(S.tiles).forEach(function(id){ S.tiles[id] = {id:id, terrain:'plains', name:'', owner:null,
    armies:0, immobile:0, acquiredPly:0, capitalSide:null, militia:0, treasure:null, camp:false, barbarians:0}; });
  S.tiles.A1.owner='nord'; S.tiles.A1.armies=3;
  ui.mode='computer'; ui.sel=null; ui.pendingAttack=null; ui.assault=null; ui.locked=false; ui.busy=false;
  ui.newGameArmed=false; ui.moveCount=1; render(); return true; }"""
with sync_playwright() as p:
    b = p.chromium.launch(args=["--no-sandbox"]); pg = b.new_context(viewport={"width":1100,"height":1700}).new_page()
    pg.goto(URL); pg.wait_for_timeout(400)
    pg.click("#introPlayBtn"); pg.wait_for_timeout(120); pg.click("#menuPlayBtn"); pg.wait_for_timeout(120)
    pg.click('.opp-card[data-mode="computer"]'); pg.wait_for_timeout(250)
    pg.evaluate(FIX, {})
    pg.click('#board [data-tile="A1"]'); pg.wait_for_timeout(100)
    pg.evaluate("() => { ui.moveCount = 1; render(); }")
    pg.click('#board [data-tile="A2"]'); pg.wait_for_timeout(120)   # move 1 of 3, range 1
    a = pg.evaluate("() => ({A1: S.tiles.A1.armies, A2: S.tiles.A2.armies, sel: ui.sel})")
    pg.click('#board [data-tile="B1"]'); pg.wait_for_timeout(120)   # second move, same stack, same turn
    c = pg.evaluate("() => ({A1: S.tiles.A1.armies, B1: S.tiles.B1.armies, sel: ui.sel, log: S.log.length})")
    print(f"{LABEL}: after 1st move {a}; after 2nd move {c}")
    b.close()

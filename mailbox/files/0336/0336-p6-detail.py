
import json
from playwright.sync_api import sync_playwright
BOOT = r"""
(() => {
function seedRand(n) { var s = (n >>> 0) || 1; Math.random = function () { s = (s * 1103515245 + 12345) % 2147483648; return s / 2147483648; }; }
window.seedRand = seedRand;
})()
"""
GAME = r"""
([seedArg, level, arch]) => {
  seedRand(seedArg);
  localStorage.setItem('pc-fog', 'on');
  ui.mode = 'computer'; ui.assault = null; ui.sel = null;
  resetGame(); ui.started = true;
  var startTowns = {};
  Object.keys(S.tiles).forEach(function (id) { if (S.tiles[id].terrain === 'town' && S.tiles[id].owner === 'nord') startTowns[id] = 1; });
  var firstTech=null, siegePly=null, firstTown=null, firstTownTile=null, militiaAt=null, stackAt=null;
  var maxPly = 120;
  while (!S.winner && S.ply <= maxPly) {
    var side = S.turn;
    var before = firstTown;
    aiTakeTurn(side, side === 'nord' ? level : 'normal', side === 'nord' ? arch : undefined);
    if (side === 'nord') {
      if (firstTech === null && S.techs.nord.length >= 1) firstTech = S.techs.nord[0];
      if (siegePly === null && S.techs.nord.indexOf('siege') >= 0) siegePly = S.ply;
      if (firstTown === null) {
        Object.keys(S.tiles).forEach(function (id) {
          if (firstTown === null && S.tiles[id].terrain === 'town' && S.tiles[id].owner === 'nord' && !startTowns[id]) {
            firstTown = S.ply; firstTownTile = id;
            stackAt = S.tiles[id].armies; militiaAt = S.tiles[id].militia;
          }
        });
      }
    }
    if (S.winner) break;
    endPly();
  }
  return { winner:S.winner||'draw', ply:S.ply, firstTech:firstTech, siegePly:siegePly, firstTown:firstTown, tile:firstTownTile, militia:militiaAt, stack:stackAt };
}
"""
with sync_playwright() as p:
    br=p.chromium.launch(); pa=br.new_page(); pb=br.new_page()
    for pg,u in ((pa,"http://127.0.0.1:9005/pocket-conquest-page/index.html"),(pb,"http://127.0.0.1:8996/pocket-conquest-page/index.html")):
        pg.goto(u); pg.evaluate(BOOT)
    seeds=[2000+i for i in range(12)]
    for label,pg in (("siege",pa),("base",pb)):
        rows=[pg.evaluate(GAME,[s,'advanced','conqueror']) for s in seeds]
        print(label, [r['firstTown'] for r in rows])
        print("   details:", [(r['firstTown'], r['tile'], r['militia'], r['siegePly']) for r in rows][:6])
    br.close()

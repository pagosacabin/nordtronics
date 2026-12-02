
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
  var firstDefended=null, defMilitia=null, firstAny=null;
  var maxPly = 120;
  while (!S.winner && S.ply <= maxPly) {
    var side = S.turn;
    // snapshot town militia before the nord turn
    var pre = {};
    if (side === 'nord') Object.keys(S.tiles).forEach(function(id){ var t=S.tiles[id]; if(t.terrain==='town') pre[id]=t.militia||0; });
    aiTakeTurn(side, side === 'nord' ? level : 'normal', side === 'nord' ? arch : undefined);
    if (side === 'nord') {
      Object.keys(S.tiles).forEach(function (id) {
        var t=S.tiles[id];
        if (t.terrain!=='town' || t.owner!=='nord' || startTowns[id]) return;
        if (firstAny===null) firstAny=S.ply;
        if (firstDefended===null && (pre[id]||0) > 0) { firstDefended=S.ply; defMilitia=pre[id]; }
      });
    }
    if (S.winner) break;
    endPly();
  }
  return { winner:S.winner||'draw', ply:S.ply, firstAny:firstAny, firstDefended:firstDefended, defMilitia:defMilitia };
}
"""
with sync_playwright() as p:
    br=p.chromium.launch(); pa=br.new_page(); pb=br.new_page()
    for pg,u in ((pa,"http://127.0.0.1:9005/pocket-conquest-page/index.html"),(pb,"http://127.0.0.1:8996/pocket-conquest-page/index.html")):
        pg.goto(u); pg.evaluate(BOOT)
    seeds=[1000+i for i in range(40)]
    for arch in ("economist","explorer","conqueror","balanced"):
        out={}
        for label,pg in (("siege",pa),("base",pb)):
            rows=[pg.evaluate(GAME,[s,'advanced',arch]) for s in seeds]
            defd=[r['firstDefended'] for r in rows if r['firstDefended'] is not None]
            anyv=[r['firstAny'] for r in rows if r['firstAny'] is not None]
            import statistics
            out[label]=(len(defd), statistics.median(defd) if defd else None, statistics.median(anyv) if anyv else None)
        print(arch, "siege(defended n,med,any-med):",out['siege'], " base:", out['base'])
    br.close()

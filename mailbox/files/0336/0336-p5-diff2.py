
import json, base64
from playwright.sync_api import sync_playwright
BOOT = r"""
(() => {
function seedRand(n) { var s = (n >>> 0) || 1; Math.random = function () { s = (s * 1103515245 + 12345) % 2147483648; return s / 2147483648; }; }
window.seedRand = seedRand;
})()
"""
RUN = r"""
(seedArg) => {
  seedRand(seedArg);
  localStorage.setItem('pc-fog', 'off');
  ui.mode = 'computer'; ui.assault = null; ui.sel = null;
  resetGame(); ui.started = true;
  var maxPly = 120;
  while (!S.winner && S.ply <= maxPly) {
    var side = S.turn;
    aiTakeTurn(side, 'normal', undefined);
    if (S.winner) break;
    endPly();
  }
  return { winner: S.winner||'draw', ply: S.ply, encode: encodeState(), techs: {nord:S.techs.nord.slice(), ember:S.techs.ember.slice()} };
}
"""
def dec(c):
    b=c[4:].replace('-','+').replace('_','/')
    b+='='*(-len(b)%4)
    return json.loads(base64.b64decode(b).decode())
with sync_playwright() as p:
    br=p.chromium.launch(); pa=br.new_page(); pb=br.new_page()
    for pg,u in ((pa,"http://127.0.0.1:9005/pocket-conquest-page/index.html"),(pb,"http://127.0.0.1:8996/pocket-conquest-page/index.html")):
        pg.goto(u); pg.evaluate(BOOT)
    for s in [20261202, 20261203, 20261209, 11, 4242]:
        a=pa.evaluate(RUN,s); b=pb.evaluate(RUN,s)
        da,db=dec(a['encode']),dec(b['encode'])
        da2={k:v for k,v in da.items() if k!='techs'}; db2={k:v for k,v in db.items() if k!='techs'}
        print(s, a['winner'],b['winner'], a['ply'],b['ply'], "| state(no techs) equal:", da2==db2)
        if da2!=db2:
            for k in sorted(set(da2)|set(db2)):
                if da2.get(k)!=db2.get(k):
                    if k=='tiles':
                        td=[i for i in set(da2[k])|set(db2[k]) if da2[k].get(i)!=db2[k].get(i)]
                        print("  tiles differ at", td[:8], [(da2[k].get(i),db2[k].get(i)) for i in td[:4]])
                    else: print("  ",k, da2.get(k),"VS",db2.get(k))
        if da.get('techs')!=db.get('techs'):
            print("  techs A",da.get('techs'),"\n  techs B",db.get('techs'))
    br.close()

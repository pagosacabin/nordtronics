
from PIL import Image
import numpy as np, json, os
from playwright.sync_api import sync_playwright

SEED = r"""
() => {
  Math.random = (function () { var s = 20261215; return function () { s = (s * 1103515245 + 12345) % 2147483648; return s / 2147483648; }; })();
  S = newState(); S.fogOn = true; S.turn = 'nord'; S.ply = 1; S.winner = null;
  S.fog = {};
  var all = Object.keys(S.tiles);
  S.fog.nord = []; S.fog.ember = [];
  all.forEach(function (id) { if (S.tiles[id].terrain === 'capital') { S.fog.nord.push(id); S.fog.ember.push(id); } });
  ui.started = true; ui.mode = 'computer'; ui.localSide = 'nord';
  ui.assault = null; ui.sel = null; ui.moveCount = 0;
  setDrama(true); if (typeof zoomTo === 'function') zoomTo(1); render();
  var caps = {};
  all.forEach(function (id) { var t = S.tiles[id]; if (t.terrain === 'capital') caps[t.capitalSide] = id; });
  return caps;
}
"""
ISOLATE = r"""
(side) => {
  var st = document.getElementById('iso-style');
  if (!st) { st = document.createElement('style'); st.id = 'iso-style'; document.head.appendChild(st); }
  st.textContent = 'html,body{background:#ff00ff !important;} *,*::before,*::after{visibility:hidden !important;}' +
    '.isov,.isov::before,.isov::after{visibility:visible !important;background:transparent !important;background-image:none !important;box-shadow:none !important;border-color:transparent !important;}' +
    '.cap-face{filter:none !important;}';
  var target = document.querySelector('.tile.cap-' + side);
  if (!target) return null;
  var img = target.querySelector('.cap-face');
  if (!img) return null;
  var n = img;
  while (n && n.nodeType === 1 && n !== document.body && n !== document.documentElement) { n.classList.add('isov'); n = n.parentElement; }
  var r = img.getBoundingClientRect();
  return {x: r.x, y: r.y, w: r.width, h: r.height};
}
"""
def measure(path):
    im = Image.open(path).convert("RGB")
    a = np.asarray(im).astype(int)
    mask = (np.abs(a[:,:,0]-255)+np.abs(a[:,:,1])+np.abs(a[:,:,2]-255)) > 90
    ys, xs = np.where(mask)
    y0, y1 = ys.min(), ys.max()
    rows=[]
    for y in range(y0, y1+1):
        xr=xs[ys==y]
        if len(xr)<3: continue
        rows.append((y, xr.min(), xr.max(), xr.mean()))
    h=y1-y0+1
    top=[r for r in rows if r[0]<=y0+0.12*h]
    bot=[r for r in rows if r[0]>=y0+0.82*h]
    xt=sum(r[3] for r in top)/len(top); xb=sum(r[3] for r in bot)/len(bot)
    yt=sum(r[0] for r in top)/len(top); yb=sum(r[0] for r in bot)/len(bot)
    return {"w": int(xs.max()-xs.min()+1), "h": int(h), "lean_px": round(xt-xb,2),
            "lean_deg": round(float(np.degrees(np.arctan2(xt-xb, yb-yt))),2),
            "top": round(float(xt),1), "bot": round(float(xb),1)}

OLD = ".drama-on .tile .cap-face{transform:rotate(-45deg) scaleY(1.74) !important; max-width:96% !important;}"

with sync_playwright() as pw:
    br=pw.chromium.launch()
    out={}
    for variant in ("old","new"):
        pg=br.new_page(viewport={"width":390,"height":844},device_scale_factor=3)
        pg.goto("http://127.0.0.1:8997/index.html", wait_until="domcontentloaded")
        pg.wait_for_timeout(700)
        pg.evaluate("""() => { ui.started=true; if (typeof showScreen==='function') { try{showScreen('game')}catch(e){} }
           var g=document.getElementById('screen-game'); if(g){g.classList.remove('hidden');g.classList.add('on');} }""")
        pg.wait_for_timeout(300)
        caps=pg.evaluate(SEED, {})
        pg.wait_for_function("() => Array.prototype.every.call(document.querySelectorAll('.cap-face'), function (p) { return p.complete && p.naturalWidth > 0; })", timeout=20000)
        if variant=="old":
            pg.add_style_tag(content=OLD)
        pg.wait_for_timeout(400)
        for side in ("nord","ember"):
            r=pg.evaluate(ISOLATE, side)
            if not r: continue
            pg.wait_for_timeout(150)
            shot="/home/astroboy/.hermes/profiles/cronrunner/cache/scratch/0423/out/cmp-%s-%s-%s.png"%(variant,side,caps.get(side,"?"))
            pg.screenshot(path=shot, clip={"x":max(0,r["x"]-10),"y":max(0,r["y"]-10),"width":r["w"]+20,"height":r["h"]+20})
            m=measure(shot)
            out["%s/%s@%s"%(variant,side,caps.get(side))]=m
            print(variant, side, caps.get(side), json.dumps(m))
        pg.close()
    br.close()
print("RESULT", json.dumps(out))

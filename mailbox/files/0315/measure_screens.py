
import json, sys, os
import numpy as np
from PIL import Image
from statistics import median
from playwright.sync_api import sync_playwright

URL = sys.argv[1]; OUT = sys.argv[2]; SCHEME = sys.argv[3]
os.makedirs(OUT, exist_ok=True)
BOXES = """() => {
  const out = [];
  const scr = Array.from(document.querySelectorAll('.screen')).find(s => !s.classList.contains('hidden'));
  if (!scr) return out;
  scr.querySelectorAll('*').forEach(el => {
    const txt = (el.textContent || '').trim();
    if (!txt || el.children.length) return;
    const r = el.getBoundingClientRect();
    if (r.width < 4 || r.height < 4) return;
    if (r.bottom < 0 || r.top > innerHeight || r.right < 0 || r.left > innerWidth) return;
    const st = getComputedStyle(el);
    if (st.visibility === 'hidden' || st.display === 'none' || parseFloat(st.opacity) < 0.2) return;
    // 0315: content inside a closed <details> keeps a box in Chromium but is not
    // painted; measuring the pixels under it reports a phantom ratio.
    if (el.checkVisibility && !el.checkVisibility({ checkOpacity: true, checkVisibilityCSS: true })) return;
    out.push({text: txt.slice(0,30), x:r.x, y:r.y, w:r.width, h:r.height, color: st.color,
              cls: (el.className||'') + ' @ ' + (el.parentElement?el.parentElement.className:''), screen: scr.id});
  });
  return out;
}"""
def f(c):
    c=c/255.0
    return c/12.92 if c<=0.04045 else ((c+0.055)/1.055)**2.4
def lum(rgb):
    r,g,b=rgb; return .2126*f(r)+.7152*f(g)+.0722*f(b)
def ratio(a,b):
    la,lb=lum(a),lum(b); hi,lo=max(la,lb),min(la,lb); return (hi+.05)/(lo+.05)
def pc(s):
    v=[float(n) for n in s[s.find('(')+1:s.rfind(')')].replace('/',' ,').split(',') if n.strip()!='']
    return v, (v[3] if len(v)>3 else 1.0)
routes = ['#/intro','#/play','#/settings','#/docs']  # 0315: #/menu retired -> #/intro
with sync_playwright() as pw:
    b = pw.chromium.launch(channel='chrome', args=['--no-sandbox'])
    ctx = b.new_context(viewport={'width':390,'height':844}, device_scale_factor=2, color_scheme=SCHEME)
    p = ctx.new_page()
    res=[]
    for route in routes:
        # 0315: the title screen plays the splash beat on first entry; measure the settled menu.
        p.goto(URL + route, wait_until='load'); p.wait_for_timeout(3400 if route == '#/intro' else 700)
        boxes = p.evaluate(BOXES)
        shot=f"{OUT}/{SCHEME}{route.replace('/','_')}"
        p.screenshot(path=shot+'.png')
        p.add_style_tag(content='* { color: transparent !important; text-shadow: none !important; }')
        p.wait_for_timeout(150); p.screenshot(path=shot+'-bg.png')
        bg=np.asarray(Image.open(shot+'-bg.png').convert('RGB')).astype(float)
        rows=[]
        for bx in boxes:
            x0,y0=int(bx['x']*2),int(bx['y']*2); x1,y1=int((bx['x']+bx['w'])*2),int((bx['y']+bx['h'])*2)
            x0=max(0,x0); y0=max(0,y0); x1=min(bg.shape[1],x1); y1=min(bg.shape[0],y1)
            if x1<=x0 or y1<=y0: continue
            patch=bg[y0:y1,x0:x1].reshape(-1,3); med=tuple(median(patch[:,i]) for i in range(3))
            ch,a=pc(bx['color']); fg=tuple(ch[i]*a+med[i]*(1-a) for i in range(3))
            rows.append(dict(text=bx['text'],cr=round(ratio(fg,med),2),color=bx['color'],bg=[round(c) for c in med],cls=bx['cls'][:50],screen=bx['screen']))
        rows.sort(key=lambda r:r['cr'])
        res.append(dict(route=route,screen=(rows[0]['screen'] if rows else None),boxes=len(rows),min=(rows[0]['cr'] if rows else None),below3=len([r for r in rows if r['cr']<3]), worst=rows[:5]))
        p.goto(URL)  # reset (style tag is per-page anyway)
        p.wait_for_timeout(200)
    b.close()
print(json.dumps(res,indent=1))


import os, io, numpy as np
from PIL import Image
from playwright.sync_api import sync_playwright
PAGE="http://127.0.0.1:8891/index.html"
SETUP=open("/home/astroboy/.hermes/profiles/cronrunner/cache/scratch/0374/setup_both.js").read()
OUT="/home/astroboy/.hermes/profiles/cronrunner/cache/scratch/0374/occl"
os.makedirs(OUT, exist_ok=True)
GEO = """() => {
  var out={pieces:[],badges:[]};
  document.querySelectorAll('#board [data-tile]').forEach(function(t){
    var id=t.getAttribute('data-tile');
    var p=t.querySelector('.unit-piece');
    if(p){var r=p.getBoundingClientRect(); p.setAttribute('data-pp', String(out.pieces.length));
      out.pieces.push({tile:id, idx:out.pieces.length, rect:[r.left,r.top,r.right,r.bottom]});}
    ['.armies','.militia','.barb'].forEach(function(sel){
      var b=t.querySelector(sel); if(!b) return; var r=b.getBoundingClientRect();
      out.badges.push({tile:id, sel:sel, rect:[r.left,r.top,r.right,r.bottom]});
    });
  });
  return out; }"""
HIDE = """(n)=>{[].slice.call(document.querySelectorAll('[data-pp]')).forEach(function(e){e.style.visibility=(e.getAttribute('data-pp')===String(n))?'hidden':'';});return true;}"""
SHOW = """()=>{[].slice.call(document.querySelectorAll('[data-pp]')).forEach(function(e){e.style.visibility='';});return true;}"""
with sync_playwright() as pw:
    b=pw.chromium.launch()
    for drama in (True, False):
        mode="diamond" if drama else "flat"
        pg=b.new_page(viewport={"width":390,"height":844}, has_touch=True, is_mobile=True)
        pg.goto(PAGE); pg.wait_for_timeout(1200)
        pg.evaluate(SETUP, {"drama": drama}); pg.wait_for_timeout(350)
        pg.evaluate("(z)=>{zoomTo(z);window.scrollTo(0,0);}",1); pg.wait_for_timeout(250)
        geo=pg.evaluate(GEO); sx,sy=pg.evaluate("()=>[window.scrollX,window.scrollY]")
        for p in geo["pieces"]:
            x0,y0,x1,y1=p["rect"]; x0-=12;y0-=12;x1+=12;y1+=12
            clip={"x":max(0,int(x0)),"y":max(0,int(y0)),"width":int(x1-x0),"height":int(y1-y0)}
            a=np.array(Image.open(io.BytesIO(pg.screenshot(full_page=True, clip=clip))).convert("RGB")).astype(int)
            pg.evaluate(HIDE,p["idx"]); pg.wait_for_timeout(60)
            c=np.array(Image.open(io.BytesIO(pg.screenshot(full_page=True, clip=clip))).convert("RGB")).astype(int)
            pg.evaluate(SHOW); pg.wait_for_timeout(40)
            d=np.abs(a-c).max(axis=2); ys,xs=np.where(d>10)
            pts=set(zip((xs+clip["x"]).tolist(),(ys+clip["y"]).tolist()))
            hits=[]
            for bad in geo["badges"]:
                if bad["tile"]==p["tile"]: continue
                bx0,by0,bx1,by1=bad["rect"]
                n=sum(1 for (x,y) in pts if bx0<=x<=bx1 and by0<=y<=by1)
                if n>0: hits.append((bad["tile"],bad["sel"],n))
            if hits: print(mode, p["tile"], "covers other badges:", hits)
        print(mode, "pieces checked:", len(geo["pieces"]))
        pg.close()
    b.close()

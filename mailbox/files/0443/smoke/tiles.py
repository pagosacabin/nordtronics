
import sys, os
from playwright.sync_api import sync_playwright
PAGE=sys.argv[1]; OUT=sys.argv[2]
CAND="file://"+os.path.abspath(os.path.join(PAGE,"art","tile-forest-v2.webp"))
HTML="""(candUrl) => {
  var old=document.getElementById('smoke-strip'); if(old) old.remove();
  var d=document.createElement('div'); d.id='smoke-strip';
  d.style.cssText='position:fixed;left:0;top:0;z-index:99999;background:#2a1c0c;padding:8px;';
  d.innerHTML='<div class="board" style="grid-template-columns:repeat(4,minmax(0,1fr));width:min(88vw,520px);gap:5px">'+
   '<button class="tile plains" id="st-plains"></button>'+
   '<button class="tile hills" id="st-hills"></button>'+
   '<button class="tile forest" id="st-forest-base"></button>'+
   '<button class="tile forest" id="st-forest-cand"></button></div>';
  document.body.appendChild(d);
  document.getElementById('st-forest-cand').style.setProperty('--art-tile_forest','url("'+candUrl+'")');
  return 1; }"""
with sync_playwright() as pw:
    b=pw.chromium.launch()
    for name,vw in (("small",{"width":320,"height":640}),("phone",{"width":390,"height":844}),("desktop",{"width":1280,"height":800})):
        pg=b.new_page(viewport=vw, device_scale_factor=2)
        pg.goto("file://"+os.path.abspath(os.path.join(PAGE,"index.html")), wait_until="domcontentloaded", timeout=120000)
        pg.wait_for_function("() => typeof renderBoard === 'function'")
        pg.evaluate("() => { showScreen('game'); document.querySelectorAll('.sheet.open').forEach(s=>s.classList.remove('open')); }")
        pg.evaluate(HTML, CAND)
        pg.wait_for_timeout(600)
        for tid in ('st-plains','st-hills','st-forest-base','st-forest-cand'):
            pg.locator('#'+tid).screenshot(path=f"{OUT}/tile-{name}-{tid}.png")
        pg.close()
    b.close()
print('ok')

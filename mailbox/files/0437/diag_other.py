
import os, sys, json
from playwright.sync_api import sync_playwright
PORT=8997
PAGE="http://127.0.0.1:%d/index.html"%PORT
sys.path.insert(0,'/home/astroboy/.hermes/profiles/cronrunner/cache/scratch/0437/cp/pocket-conquest-page/tests')
src=open('/home/astroboy/.hermes/profiles/cronrunner/cache/scratch/0437/cp/pocket-conquest-page/tests/proof_0432_selected_layering.py').read()
# extract SEED, SETSEL, SAMPLE via exec of the constant definitions
ns={}
for name in ('SEED','SETSEL','SAMPLE','CLIP'):
    import re
    m=re.search(name+r' = r"""(.*?)"""', src, re.S)
    if m: ns[name]=m.group(1)
SEED=ns['SEED']; SETSEL=ns['SETSEL']; SAMPLE=ns['SAMPLE']
with sync_playwright() as pw:
    br=pw.chromium.launch()
    pg=br.new_page(viewport={"width":390,"height":844}, device_scale_factor=3)
    pg.goto(PAGE, wait_until="domcontentloaded", timeout=120000)
    pg.wait_for_timeout(700)
    pg.evaluate("""() => { ui.started = true; if (typeof showScreen === 'function') { try { showScreen('game'); } catch (e) {} } var g = document.getElementById('screen-game'); if (g) { g.classList.remove('hidden'); g.classList.add('on'); } }""")
    pg.evaluate(SEED, {"drama": True, "size":"8x8", "selSide":"ember", "zoom":1})
    pg.wait_for_function("() => Array.prototype.every.call(document.querySelectorAll('.cap-face'), function (p) { return p.complete && p.naturalWidth > 0; })", timeout=20000)
    pg.wait_for_timeout(400)
    pg.evaluate(SETSEL, "ember")
    pg.wait_for_timeout(300)
    out = pg.evaluate("""(side) => {
      var t = document.querySelector('.tile.cap-' + side);
      var piece = t.querySelector('.unit-piece'); var cap = t.querySelector('.cap-face'); var chip = t.querySelector('.armies');
      piece.style.pointerEvents='auto'; if (chip) chip.style.pointerEvents='auto';
      var pr=piece.getBoundingClientRect(), cr=cap.getBoundingClientRect();
      var x0=Math.max(pr.x,cr.x), x1=Math.min(pr.x+pr.width,cr.x+cr.width), y0=Math.max(pr.y,cr.y), y1=Math.min(pr.y+pr.height,cr.y+cr.height);
      var others={};
      for (var y=y0+3;y<y1-2;y+=4) for (var x=x0+3;x<x1-2;x+=4) {
        var el=document.elementFromPoint(x,y);
        if (el===piece||(chip&&(el===chip||chip.contains(el)))||el===cap) continue;
        var k=(el?el.tagName+'.'+(el.getAttribute('class')||''):'null');
        others[k]=(others[k]||0)+1;
      }
      return others;
    }""", "ember")
    print(json.dumps(out, indent=1))
    br.close()

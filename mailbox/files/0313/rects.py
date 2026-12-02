import re
from playwright.sync_api import sync_playwright

URL = 'http://127.0.0.1:8931/index.html'
SRC = open('/home/astroboy/.hermes/profiles/cronrunner/cache/scratch/0313/measure.py').read()
HUD = re.search(r'HUD = """(.*?)"""', SRC, re.S).group(1)
with sync_playwright() as pw:
    b = pw.chromium.launch(channel='chrome', args=['--no-sandbox'])
    for w in (390, 320):
        ctx = b.new_context(viewport={'width': w, 'height': 844}, color_scheme='dark')
        p = ctx.new_page()
        p.goto(URL)
        p.wait_for_timeout(400)
        p.evaluate(HUD)
        p.wait_for_timeout(500)
        print(w, p.evaluate("""() => { const r=s=>{const e=document.querySelector(s); if(!e) return null; const b=e.getBoundingClientRect(); return [Math.round(b.x),Math.round(b.y),Math.round(b.width),Math.round(b.height)];}; return {score:r('#scoreboard'), tech:r('.techbar'), board:r('.board-frame'), wrap:r('.wrap')}; }"""))
        ctx.close()
    b.close()

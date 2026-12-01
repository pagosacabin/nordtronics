
from playwright.sync_api import sync_playwright
ok=[]
def chk(n,c,d=""):
    print(("PASS  " if c else "FAIL  ")+n+(f"  [{d}]" if d else "")); ok.append(c)
with sync_playwright() as p:
    b=p.chromium.launch(args=["--no-sandbox"]); pg=b.new_page(viewport={"width":980,"height":1400})
    errs=[]; pg.on("pageerror", lambda e: errs.append(str(e)))
    pg.goto("http://127.0.0.1:8977/index.html"); pg.wait_for_timeout(400)
    pg.click("#introPlayBtn"); pg.click("#menuPlayBtn"); pg.click('.opp-card[data-mode="computer"]'); pg.wait_for_timeout(300)
    base=pg.evaluate("() => JSON.stringify({t:S.tiles,g:S.gold,p:S.ply,l:S.log.length})")
    for i in range(10):
        pg.click("#gameMenuBtn"); pg.wait_for_timeout(50)
        pg.click("#menuDocsBtn"); pg.wait_for_timeout(50)
        pg.click("#docsBackBtn"); pg.wait_for_timeout(50)
        pg.click("#menuResumeBtn"); pg.wait_for_timeout(50)
    after=pg.evaluate("() => JSON.stringify({t:S.tiles,g:S.gold,p:S.ply,l:S.log.length})")
    chk("state identical after 10 round trips", base==after)
    chk("still on the game after the loop",
        pg.evaluate("() => !document.getElementById('screen-game').classList.contains('hidden')"))
    chk("no page errors after rapid navigation", errs==[], str(errs[:2]))
    code_=pg.evaluate("() => { S.ply = 9; return encodeState(); }")
    pg.goto("http://127.0.0.1:8977/index.html?code="+code_); pg.wait_for_timeout(400)
    chk("share link loads ply 9 from the code", pg.evaluate("() => S.ply === 9"), str(pg.evaluate("() => S.ply")))
    chk("share link keeps a clean URL", "code=" not in pg.url, pg.url)
    pg.reload(); pg.wait_for_timeout(400)
    d=pg.evaluate("() => ({ply:S.ply, mode:ui.mode, log:S.log.length})")
    chk("reload after a share link starts a fresh game (no re-import)",
        d["ply"]==1 and d["mode"]=="computer" and d["log"]==1, str(d))
    b.close()
print("RESULT:", "ALL PASS" if all(ok) else "FAILURES")

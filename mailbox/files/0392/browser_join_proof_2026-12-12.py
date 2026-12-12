
import asyncio, json, os, re, sys
from playwright.async_api import async_playwright

URL = "https://nordtronics.io/pocket-conquest-preview/"
OUT = os.path.dirname(os.path.abspath(__file__))
fails = []
def check(name, cond, detail=""):
    print(("PASS  " if cond else "FAIL  ") + name + (("  [%s]" % detail) if detail else ""), flush=True)
    if not cond: fails.append(name)

async def state(pg):
    return await pg.evaluate("typeof S !== 'undefined' && S ? {ply:S.ply, turn:S.turn, winner:S.winner, tiles:S.tiles?Object.keys(S.tiles).length:0} : null")

async def sess(pg):
    return await pg.evaluate("(() => { try { return JSON.parse(localStorage.getItem('pc-online-v1') || 'null'); } catch(e){ return null; } })()")

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        # ---- Profile A: fresh desktop context, no storage at all
        A = await b.new_context(viewport={"width":1440,"height":900})
        pa = await A.new_page()
        await pa.goto(URL, wait_until="load", timeout=60000)
        await pa.wait_for_timeout(2000)
        check("A: fresh profile boots the preview (no stored base)",
              (await pa.eval_on_selector("#onlineUrl","e=>e.value")) == "https://nordtronics.io/pocket-conquest-preview/bridge",
              await pa.eval_on_selector("#onlineUrl","e=>e.value"))
        check("A: no online session is stored on arrival",
              await pa.evaluate("localStorage.getItem('pc-online-v1')") is None,
              str(await pa.evaluate("Object.keys(localStorage)")))
        await pa.click("#introPlayBtn")
        await pa.wait_for_selector('#screen-play', state="visible", timeout=15000)
        await pa.wait_for_timeout(400)
        await pa.click('.opp-card[data-mode="friend"]')
        await pa.wait_for_timeout(800)
        await pa.click("#barMenuBtn")
        await pa.wait_for_selector("#mode-friend:not(.hidden)", state="visible", timeout=15000)
        await pa.click("#onlineStartBtn")
        await pa.wait_for_selector("#onlineCreated:not(.hidden)", timeout=45000)
        await pa.wait_for_timeout(600)
        link = await pa.eval_on_selector("#onlineLink","e=>e.value")
        m = re.search(r"[?&]online=([^&]+)", link); gid = m.group(1) if m else ""
        check("A: creating a game in the UI issues a join link", bool(gid), link[:90])
        check("A: the link's bridge is the same-origin VPS path",
              "bridge=" + "https%3A%2F%2Fnordtronics.io%2Fpocket-conquest-preview%2Fbridge" in link.replace("%2F","%2F"), link)
        check("A: no tailnet hostname anywhere in the link", "ts.net" not in link)
        sa = await sess(pa)
        check("A: creator holds the Nord seat at ply 1", sa and sa.get("side")=="nord" and sa.get("ply")==1, json.dumps(sa)[:120])
        await pa.screenshot(path=os.path.join(OUT,"browser-A-created.png"), full_page=False)
        await pa.click('#sheetMenu .shx[data-close="menu"]')
        await pa.wait_for_timeout(400)

        # ---- Profile B: fresh mobile context (different device class), no storage
        B = await b.new_context(viewport={"width":390,"height":844}, is_mobile=True, has_touch=True,
                                user_agent="Mozilla/5.0 (Linux; Android 14; Pixel 7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Mobile Safari/537.36")
        pb = await B.new_page()
        _st = await B.storage_state()
        check("B: fresh profile carries no cookies and no origin storage before the link",
              not _st.get("origins") and not _st.get("cookies"), json.dumps(_st)[:120])
        await pb.goto(link, wait_until="load", timeout=60000)
        await pb.wait_for_timeout(4000)
        st = await state(pb); sb = await sess(pb)
        check("B: the join link alone opens the game (no code, no manual base)", sb and sb.get("id")==gid, json.dumps(sb)[:120])
        check("B: joiner is Ember at ply 1", sb and sb.get("side")=="ember" and sb.get("ply")==1, json.dumps(sb)[:120])
        check("B: the board is built from the join reply", bool(st) and st["tiles"] > 0, json.dumps(st))
        check("B: landing screen is the game, not the menu", "#/game" in pb.url, pb.url)
        await pb.screenshot(path=os.path.join(OUT,"browser-B-joined.png"), full_page=False)

        # ---- Exchange moves both ways: A ends its turn in the UI (Nord, ply 1 -> 2)
        await pa.bring_to_front()
        await pa.wait_for_timeout(500)
        api_before = await sess(pa)
        await pa.click("#endTurnBtn")
        await pa.wait_for_timeout(4000)
        sa2 = await sess(pa)
        check("A: End turn publishes Nord's move (ply 1 -> 2)",
              sa2 and sa2.get("ply",0) >= 2, "ply=%s" % (sa2 or {}).get("ply"))
        # B's poll (5s) must adopt it
        await pb.bring_to_front()
        await pb.wait_for_timeout(8000)
        sb2 = await sess(pb); stb = await state(pb)
        check("B: the page's own poll adopts Nord's move and the turn flips to Ember",
              sb2 and sb2.get("ply",0) >= 2 and stb and stb.get("turn")=="ember",
              "ply=%s turn=%s" % ((sb2 or {}).get("ply"), (stb or {}).get("turn")))
        await pb.screenshot(path=os.path.join(OUT,"browser-B-adopted-nord-move.png"), full_page=False)

        # ---- Ember replies from the UI: end turn -> ply 3
        await pb.click("#endTurnBtn")
        await pb.wait_for_timeout(4000)
        sb3 = await sess(pb)
        check("B: End turn publishes Ember's reply (ply 2 -> 3)", sb3 and sb3.get("ply",0) >= 3, "ply=%s" % (sb3 or {}).get("ply"))
        await pa.bring_to_front()
        await pa.wait_for_timeout(8000)
        sa3 = await sess(pa); sta = await state(pa)
        check("A: Nord's poll adopts the reply and the turn returns to Nord",
              sa3 and sa3.get("ply",0) >= 3 and sta and sta.get("turn")=="nord",
              "ply=%s turn=%s" % ((sa3 or {}).get("ply"), (sta or {}).get("turn")))
        await pa.screenshot(path=os.path.join(OUT,"browser-A-after-reply.png"), full_page=False)

        cur_ply = (sa3 or {}).get("ply")
        # ---- Close and reopen B: resume from the shelf / stored session
        await pb.close()
        pb2 = await B.new_page()
        await pb2.goto(URL, wait_until="load", timeout=60000)
        await pb2.wait_for_timeout(3000)
        await pb2.click("#introShelfBtn")
        await pb2.wait_for_selector("#shelfList [data-slot]", state="visible", timeout=15000)
        await pb2.wait_for_timeout(1500)
        rowtext = await pb2.eval_on_selector_all("#shelfList [data-slot]", "els => els.map(e=>e.textContent.replace(/\\s+/g,' ').trim())")
        print("shelf rows:", json.dumps(rowtext)[:400], flush=True)
        await pb2.screenshot(path=os.path.join(OUT,"browser-B-shelf.png"), full_page=True)
        await pb2.click("#shelfList [data-slot]")
        await pb2.wait_for_timeout(4000)
        sb4 = await sess(pb2); stb4 = await state(pb2)
        check("B: reopening the page resumes the same game from storage",
              sb4 and sb4.get("id")==gid and sb4.get("side")=="ember", json.dumps(sb4)[:120])
        check("B: the resumed board is at the same ply", stb4 and stb4.get("ply")==cur_ply,
              "board ply=%s session ply=%s" % ((stb4 or {}).get("ply"), (sb4 or {}).get("ply")))
        check("B: the resumed screen is the game", "#/game" in pb2.url, pb2.url)
        check("B: the shelf row names the online game at the current ply",
              bool(rowtext) and "online" in rowtext[0].lower() and ("ply %s" % cur_ply) in rowtext[0], rowtext[0] if rowtext else "")
        await pb2.screenshot(path=os.path.join(OUT,"browser-B-resumed.png"), full_page=False)
        print(json.dumps({"gid": gid, "final_ply": cur_ply, "fails": fails}))
        await b.close()
    return 0 if not fails else 1

sys.exit(asyncio.run(main()))

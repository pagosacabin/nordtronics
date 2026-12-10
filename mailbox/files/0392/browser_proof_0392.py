"""0392 — browser-level two-profile public join proof.

Two independent browser contexts (separate storage, no shared state, no stored
bridge base), both against https://nordtronics.io/pocket-conquest-preview/ over the
public internet. Creator creates an online friend game, copies the join link,
plays and ends a turn; a second clean profile opens the link, joins, plays and
ends a turn; the second profile reloads and resumes from its saved session; the
creator's poll picks the opponent's move up and hands the turn back.

Every network request the pages make is recorded so the evidence shows the bridge
was called same-origin on nordtronics.io and never a tailnet host.
"""
import asyncio, json, sys, os, time, re


def redact(url):
    return re.sub(r"invite=[^&]*", "invite=<redacted>", url)
from playwright.async_api import async_playwright

URL = "https://nordtronics.io/pocket-conquest-preview/"
OUT = os.path.dirname(os.path.abspath(__file__))

STATE = {
    "started_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
    "checks": [],
    "requests_a": [],
    "requests_b": [],
    "console_errors": [],
}

def check(name, ok, detail=None):
    STATE["checks"].append({"check": name, "ok": bool(ok), "detail": detail})
    print(("PASS " if ok else "FAIL ") + name + (" :: " + str(detail) if detail else ""))

async def mine(page):
    return await page.evaluate("""() => Object.keys(S.tiles).filter(i=>S.tiles[i].owner===S.turn)
        .map(i=>[i, S.tiles[i].armies, S.tiles[i].terrain])""")

async def play_one_claim(page):
    """Select the side-to-move capital and claim an adjacent empty tile."""
    cap = await page.evaluate("""() => Object.keys(S.tiles).find(i=>S.tiles[i].terrain==='capital'&&S.tiles[i].owner===S.turn)""")
    await page.click(f'[data-tile="{cap}"]')
    await page.wait_for_timeout(400)
    nb = await page.evaluate("""(cap) => { var out=Object.keys(S.tiles).map(i=>{var m=/^([A-Z])(\\d+)$/.exec(i);
        return [i, m[1].charCodeAt(0), +m[2]];}); var g=out.find(x=>x[0]===cap);
        return out.filter(x=>Math.abs(x[1]-g[1])+Math.abs(x[2]-g[2])===1).map(x=>x[0])
                  .filter(i=>S.tiles[i].owner!==S.turn && (S.tiles[i].armies|0)===0); }""", cap)
    if not nb:
        return None, cap, None
    target = nb[0]
    await page.click(f'[data-tile="{target}"]')
    await page.wait_for_timeout(700)
    owner = await page.evaluate("(t) => S.tiles[t] && S.tiles[t].owner", target)
    return target, cap, owner

async def send_turn(page):
    before = await page.evaluate("() => ({ply:S.ply, turn:S.turn})")
    await page.click("#endTurnBtn")
    for _ in range(40):
        await page.wait_for_timeout(500)
        st = await page.inner_text("#onlineStatus")
        sess = await page.evaluate("() => { try { return JSON.parse(localStorage.getItem('pc-online-v1')||'{}') } catch(e){ return {} } }")
        if sess.get("ply", 0) > before["ply"]:
            return True, {"status": st, "ply": sess.get("ply"), "before": before}
    return False, {"status": st, "ply": sess.get("ply"), "before": before}

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(headless=True, args=["--no-sandbox"])

        # ---------- Profile A: creator ----------
        ctxA = await b.new_context(viewport={"width": 390, "height": 844},
                                   user_agent="Mozilla/5.0 (Linux; Android 14; Pixel 8) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124 Mobile Safari/537.36")
        A = await ctxA.new_page()
        A.on("request", lambda r: STATE["requests_a"].append(r.method + " " + redact(r.url)) if "bridge" in r.url or "ts.net" in r.url else None)
        A.on("pageerror", lambda e: STATE["console_errors"].append("A:" + str(e)))
        await A.goto(URL, wait_until="load", timeout=120000)
        ls0 = await A.evaluate("() => Object.keys(localStorage)")
        check("A fresh profile has no stored bridge base", not any("online" in k for k in ls0), ls0)
        await A.screenshot(path=os.path.join(OUT, "a0-title.png"))

        await A.evaluate("location.hash='#/play'")
        await A.wait_for_timeout(400)
        await A.click('[data-mode="friend"]')
        await A.wait_for_timeout(700)
        await A.click("#barMenuBtn")
        await A.wait_for_timeout(500)
        await A.screenshot(path=os.path.join(OUT, "a1-friend-sheet.png"))
        await A.click("#onlineStartBtn")
        await A.wait_for_selector("#onlineCreated:not(.hidden)", timeout=30000)
        link = await A.input_value("#onlineLink")
        status = await A.inner_text("#onlineStatus")
        check("A created a friend game on the public bridge", "created" in status, status)
        STATE["join_link_redacted"] = redact(link)
        check("A join link is same-origin (no tailnet host)",
              link.startswith(URL + "?online=") and "ts.net" not in link, STATE["join_link_redacted"])
        await A.screenshot(path=os.path.join(OUT, "a2-created-link.png"))

        await A.keyboard.press("Escape")
        await A.wait_for_timeout(400)
        target, cap, owner = await play_one_claim(A)
        check("A (Nord) claimed a tile by tapping the board", owner == "nord", {"from": cap, "to": target, "owner": owner})
        await A.screenshot(path=os.path.join(OUT, "a3-nord-move.png"))

        ok, info = await send_turn(A)
        check("A ended its turn and the bridge accepted it", ok, info)
        await A.screenshot(path=os.path.join(OUT, "a4-nord-sent.png"))
        STATE["A_turn"] = info

        # ---------- Profile B: opponent via the link ----------
        ctxB = await b.new_context(viewport={"width": 412, "height": 915},
                                   user_agent="Mozilla/5.0 (Linux; Android 15; Pixel 9) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/125 Mobile Safari/537.36")
        B = await ctxB.new_page()
        B.on("request", lambda r: STATE["requests_b"].append(r.method + " " + redact(r.url)) if "bridge" in r.url or "ts.net" in r.url else None)
        B.on("pageerror", lambda e: STATE["console_errors"].append("B:" + str(e)))
        await B.goto(link, wait_until="load", timeout=120000)
        await B.wait_for_timeout(2500)
        stB = await B.inner_text("#onlineStatus")
        sessB = await B.evaluate("() => { try { return JSON.parse(localStorage.getItem('pc-online-v1')||'{}') } catch(e){ return {} } }")
        check("B joined from the link with no manual base entry", sessB.get("side") == "ember" and sessB.get("id"),
              {"status": stB, "side": sessB.get("side"), "base": sessB.get("base")})
        check("B's session bridge is the same-origin public path",
              (sessB.get("base") or "").startswith("https://nordtronics.io/pocket-conquest-preview/bridge") and "ts.net" not in (sessB.get("base") or ""),
              sessB.get("base"))
        check("B sees the creator's board at ply 2 with Ember to move",
              await B.evaluate("() => S.ply") == 2 and await B.evaluate("() => S.turn") == "ember",
              {"ply": await B.evaluate("() => S.ply"), "turn": await B.evaluate("() => S.turn")})
        await B.screenshot(path=os.path.join(OUT, "b1-joined.png"))

        targetB, capB, ownerB = await play_one_claim(B)
        check("B (Ember) claimed a tile by tapping the board", ownerB == "ember", {"from": capB, "to": targetB, "owner": ownerB})
        await B.screenshot(path=os.path.join(OUT, "b2-ember-move.png"))
        ok, infoB = await send_turn(B)
        check("B ended its turn and the bridge accepted it", ok, infoB)
        await B.screenshot(path=os.path.join(OUT, "b3-ember-sent.png"))
        STATE["B_turn"] = infoB

        # reload B -> resume from the saved session (shelf resume)
        await B.reload(wait_until="load", timeout=120000)
        await B.wait_for_timeout(2500)
        resumed = await B.evaluate("() => { try { return JSON.parse(localStorage.getItem('pc-online-v1')||'{}') } catch(e){ return {} } }")
        on_game = await B.evaluate("() => !document.getElementById('screen-game').classList.contains('hidden')")
        check("B reloaded and resumed the same online game from its save",
              resumed.get("id") == sessB.get("id") and resumed.get("ply") == (infoB.get("ply") or resumed.get("ply")) and on_game,
              {"id_same": resumed.get("id") == sessB.get("id"), "ply": resumed.get("ply"), "game_screen": on_game})
        await B.screenshot(path=os.path.join(OUT, "b4-reloaded.png"))

        # ---------- A polls and sees the opponent's move ----------
        # A headless page in a background context can render as document.hidden,
        # and onlinePollOnce() deliberately skips hidden tabs. Bring A forward so
        # the poll is the page's own 5 s timer, not a forced call.
        await A.bring_to_front()
        vis = await A.evaluate("() => document.visibilityState")
        check("A's tab is visible so its poll timer is live", vis == "visible", vis)
        got = None
        for _ in range(30):
            await A.wait_for_timeout(1000)
            sessA = await A.evaluate("() => { try { return JSON.parse(localStorage.getItem('pc-online-v1')||'{}') } catch(e){ return {} } }")
            if (sessA.get("ply") or 0) >= 3 and await A.evaluate("() => S.turn") == "nord":
                got = {"ply": sessA.get("ply"), "turn": await A.evaluate("() => S.turn"), "status": await A.inner_text("#onlineStatus")}
                break
        check("A's poll picked up B's move and handed the turn back to Nord", got is not None, got)
        await A.screenshot(path=os.path.join(OUT, "a5-turn-back.png"))

        # ---------- served page has no tailnet host ----------
        served = await A.content()
        check("served page contains no ts.net reference", "ts.net" not in served, served.count("ts.net"))

        bad = [u for u in STATE["requests_a"] + STATE["requests_b"] if "ts.net" in u]
        check("no request in either profile went to a tailnet host", not bad, bad[:5])
        STATE["bridge_requests"] = sorted(set([u for u in STATE["requests_a"] + STATE["requests_b"] if "/bridge/" in u]))
        STATE["finished_utc"] = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
        STATE["passes"] = sum(1 for c in STATE["checks"] if c["ok"])
        STATE["fails"] = sum(1 for c in STATE["checks"] if not c["ok"])
        with open(os.path.join(OUT, "browser-proof-0392.json"), "w") as f:
            json.dump(STATE, f, indent=1)
        print("\nSUMMARY: %d passed, %d failed" % (STATE["passes"], STATE["fails"]))
        print("bridge requests:")
        for u in STATE["bridge_requests"]:
            print("  ", u)
        await b.close()
        sys.exit(1 if STATE["fails"] else 0)

asyncio.run(main())

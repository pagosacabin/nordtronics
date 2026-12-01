#!/usr/bin/env python3
"""0303 verification: drive the restructured Pocket Conquest page in Chromium.

Covers the task's success criteria:
 1. Intro/Menu/Play/Settings/Docs/Game all exist and navigate both ways; the
    browser back button walks the screens.
 2. A game in progress survives a trip to every other screen and back --
    including a Juno game mid-await and a Friend game with a loaded code.
 3. Friend share links (PC3 and legacy PC1) land in the game ready to play.
 4. Settings fields keep their values across navigation, and no endpoint input
    is left on the game screen (the bridge contract is untouched: no request).
 5. Docs covers every rule section with the aligned canonical wording.
 6. 430 px: no horizontal overflow on any screen.
Screenshots per screen, desktop and 430 px.

Usage: /usr/bin/python3 verify_screens.py <url> <out-dir>
"""
import json, pathlib, sys
from playwright.sync_api import sync_playwright

TARGET = sys.argv[1] if len(sys.argv) > 1 else "http://127.0.0.1:8977/index.html"
OUT = pathlib.Path(sys.argv[2] if len(sys.argv) > 2 else "./out")
SHOTS = OUT / "shots"
SHOTS.mkdir(parents=True, exist_ok=True)

fails = []
def check(name, cond, detail=""):
    print(f"{'PASS' if cond else 'FAIL'}  {name}" + (f"  [{detail}]" if detail else ""))
    if not cond:
        fails.append(name)

STATE = """() => {
  const vis = Array.from(document.querySelectorAll('.screen')).filter(s => !s.classList.contains('hidden')).map(s => s.id);
  return {
    visible: vis,
    hash: location.hash,
    mode: ui.mode,
    started: !!ui.started,
    tileCount: Object.keys(S.tiles).length,
    ply: S.ply, turn: S.turn,
    gold: JSON.parse(JSON.stringify(S.gold)),
    logLen: S.log.length,
    boardTiles: document.querySelectorAll('#board [data-tile]').length,
    boardHtml: document.getElementById('board').innerHTML.length,
    scoreHtml: document.getElementById('scoreboard').innerHTML.length,
    locked: ui.locked, busy: ui.busy,
    junoGameId: ui.junoGameId,
    endTurnText: document.getElementById('endTurnBtn').textContent,
    continued: !document.getElementById('introContinueBtn').classList.contains('hidden'),
    resume: !document.getElementById('menuResumeBtn').classList.contains('hidden'),
    modePanes: Array.from(document.querySelectorAll('.modepane')).filter(p => !p.classList.contains('hidden')).map(p => p.id),
    pressed: Array.from(document.querySelectorAll('.opp-card')).filter(c => c.getAttribute('aria-pressed') === 'true').map(c => c.getAttribute('data-mode')),
    junoUrl: document.getElementById('junoUrl').value,
    agentUrl: document.getElementById('agentUrl').value,
    sel: document.getElementById('modeSel').value
  };
}"""

def snap(page):
    return page.evaluate(STATE)

def on_screen(page, name):
    return snap(page)["visible"] == [f"screen-{name}"]

def wait(page, ms=250):
    page.wait_for_timeout(ms)

with sync_playwright() as p:
    browser = p.chromium.launch(args=["--no-sandbox"])
    ctx = browser.new_context(viewport={"width": 980, "height": 1600}, device_scale_factor=1)
    page = ctx.new_page()
    errors, requests = [], []
    page.on("pageerror", lambda e: errors.append(str(e)))
    page.on("request", lambda r: requests.append(r.url))

    page.goto(TARGET)
    wait(page, 500)
    d = snap(page)

    print("== 1. screens exist and the lid opens on intro ==")
    names = page.evaluate("() => ['intro','menu','play','settings','docs','game'].map(n => !!document.getElementById('screen-'+n))")
    check("all six screens exist", all(names), str(names))
    check("boot lands on intro", d["visible"] == ["screen-intro"], str(d["visible"]))
    check("boot hash is empty or #/intro", d["hash"] in ("", "#/intro"), d["hash"])
    check("Continue hidden before any game", d["continued"] is False)
    check("game state exists behind the lid (49 tiles)", d["tileCount"] == 49, str(d["tileCount"]))

    print("== 2. navigation both ways ==")
    page.click("#introPlayBtn"); wait(page)
    check("Play -> menu", on_screen(page, "menu"), str(snap(page)["visible"]))
    page.click("#menuPlayBtn"); wait(page)
    check("Menu/Play -> play", on_screen(page, "play"), str(snap(page)["visible"]))
    page.click("#playBackBtn"); wait(page)
    check("Play back -> menu", on_screen(page, "menu"))
    page.click("#menuSettingsBtn"); wait(page)
    check("Menu/Settings -> settings", on_screen(page, "settings"))
    page.click("#settingsBackBtn"); wait(page)
    check("Settings back -> menu", on_screen(page, "menu"))
    page.click("#menuDocsBtn"); wait(page)
    check("Menu/Docs -> docs", on_screen(page, "docs"))
    page.click("#docsBackBtn"); wait(page)
    check("Docs back -> menu", on_screen(page, "menu"))
    # Back button: a clean history intro -> menu -> play, then back twice.
    page.goto(TARGET + "#/intro"); wait(page, 400)
    page.click("#introPlayBtn"); wait(page)
    page.click("#menuPlayBtn"); wait(page)
    page.go_back(); wait(page)
    check("browser back play -> menu", on_screen(page, "menu"), str(snap(page)["visible"]))
    page.go_back(); wait(page)
    check("browser back menu -> intro", on_screen(page, "intro"), str(snap(page)["visible"]))
    page.go_forward(); wait(page)
    check("browser forward -> menu", on_screen(page, "menu"), str(snap(page)["visible"]))
    page.click("#menuIntroBtn"); wait(page)
    check("Menu back -> intro", on_screen(page, "intro"))

    print("== 3. opponent choice starts and marks the game ==")
    page.click("#introPlayBtn"); wait(page)
    page.click("#menuPlayBtn"); wait(page)
    page.click('.opp-card[data-mode="computer"]'); wait(page)
    d = snap(page)
    check("vs Computer -> game", on_screen(page, "game"), str(d["visible"]))
    check("mode is computer", d["mode"] == "computer", d["mode"])
    check("hidden select mirrors the mode", d["sel"] == "computer", d["sel"])
    check("computer card is aria-pressed", d["pressed"] == ["computer"], str(d["pressed"]))
    check("intro Continue now offered", d["continued"] is True)
    check("game renders 49 tiles", d["boardTiles"] == 49, str(d["boardTiles"]))
    check("game screen has no endpoint inputs", page.evaluate(
        "() => !document.querySelector('#screen-game input[type=url], #screen-game #junoUrl, #screen-game #agentUrl')"))

    print("== 4. state survives navigation, both directions ==")
    # Make a real change through the UI: select the capital and build one army.
    before = page.evaluate("""() => {
      const capId = Object.keys(S.tiles).find(id => S.tiles[id].terrain === 'capital' && S.tiles[id].capitalSide === 'nord');
      onTileTap(capId);
      const g0 = S.gold.nord, a0 = S.tiles[capId].armies;
      doBuild('nord', capId, 1);
      render();
      return { capId, g0, g1: S.gold.nord, a0, a1: S.tiles[capId].armies,
               json: JSON.stringify({t: S.tiles, g: S.gold, p: S.ply, l: S.log.length}),
               board: document.getElementById('board').innerHTML };
    }""")
    check("a build changed the state (test is not vacuous)",
          before["g1"] == before["g0"] - 5 and before["a1"] == before["a0"] + 1,
          f"gold {before['g0']}->{before['g1']}, armies {before['a0']}->{before['a1']}")
    page.click("#gameMenuBtn"); wait(page)
    page.click("#menuSettingsBtn"); wait(page)
    page.click("#settingsBackBtn"); wait(page)
    page.click("#menuDocsBtn"); wait(page)
    page.click("#docsBackBtn"); wait(page)
    page.click("#menuResumeBtn"); wait(page)
    after = page.evaluate("""() => ({ json: JSON.stringify({t: S.tiles, g: S.gold, p: S.ply, l: S.log.length}),
                                     board: document.getElementById('board').innerHTML })""")
    check("state identical after menu/settings/docs trip", before["json"] == after["json"])
    check("board DOM identical after the trip", before["board"] == after["board"],
          f"{len(before['board'])} vs {len(after['board'])} bytes")
    check("Resume went to the game", on_screen(page, "game"))

    print("== 5. a Juno game mid-await survives navigation ==")
    j = page.evaluate("""() => {
      ui.mode = 'juno'; document.getElementById('modeSel').value = 'juno';
      ui.junoGameId = 'g-0303-await'; ui.locked = true; ui.busy = false; render();
      return { end: document.getElementById('endTurnBtn').textContent, locked: ui.locked };
    }""")
    check("Juno wait state renders 'Waiting…'", "Waiting" in j["end"], j["end"])
    page.click("#gameMenuBtn"); wait(page)
    page.click("#menuDocsBtn"); wait(page)
    page.click("#docsBackBtn"); wait(page)
    page.click("#menuResumeBtn"); wait(page)
    d = snap(page)
    check("Juno game id survives", d["junoGameId"] == "g-0303-await", str(d["junoGameId"]))
    check("Juno lock survives", d["locked"] is True)
    check("End turn still reads Waiting…", "Waiting" in d["endTurnText"], d["endTurnText"])
    page.evaluate("() => { ui.locked = false; ui.busy = false; render(); }")

    print("== 6. Friend game: mode pane, code round-trip, share links ==")
    page.click("#gameMenuBtn"); wait(page)
    page.click("#menuPlayBtn"); wait(page)
    page.click('.opp-card[data-mode="friend"]'); wait(page)
    d = snap(page)
    check("friend mode shows the share panel on the game screen",
          d["modePanes"] == ["mode-friend"], str(d["modePanes"]))
    code = page.evaluate("""() => { S.log = []; S.ply = 7; S.turn = 'nord';
        return encodeState(); }""")
    check("PC3 code produced", code.startswith("PC3."), code[:12])
    legacy = page.evaluate("""() => { S = newState(fixedLayout(V10_SHAPE));
        ui.sel = null; ui.pendingAttack = null; ui.assault = null; render(); return encodeState(); }""")
    check("legacy PC1 code produced (v1.0 board)", legacy.startswith("PC1."), legacy[:12])

    page.goto(TARGET + "?code=" + code); wait(page, 500)
    d = snap(page)
    check("PC3 share link lands on the game", on_screen(page, "game"), str(d["visible"]))
    check("PC3 share link is in friend mode", d["mode"] == "friend", d["mode"])
    check("PC3 share link loads the 49-tile v1.1 board", d["tileCount"] == 49, str(d["tileCount"]))
    check("PC3 share link cleared the code from the URL",
          "code=" not in page.url and page.url.endswith("#/game"), page.url)
    check("share-link status is shown", "Share link loaded" in page.inner_text("#friendStatus"))
    page.click("#gameMenuBtn"); wait(page)
    page.click("#menuResumeBtn"); wait(page)
    check("share-link game survives a menu trip", snap(page)["tileCount"] == 49 and on_screen(page, "game"))

    page.goto(TARGET + "?code=" + legacy); wait(page, 500)
    d = snap(page)
    check("legacy PC1 link lands on the game", on_screen(page, "game"), str(d["visible"]))
    check("legacy PC1 link loads the 30-tile v1.0 board", d["tileCount"] == 30, str(d["tileCount"]))
    check("legacy link is friend mode", d["mode"] == "friend", d["mode"])

    page.goto(TARGET + "?code=NOTACODE"); wait(page, 500)
    d = snap(page)
    check("bad code lands on play with a visible error, not a broken game",
          on_screen(page, "play") and "look like a Pocket Conquest code" in page.inner_text("#shareStatus"),
          repr(page.inner_text("#shareStatus"))[:120])

    print("== 7. settings persist across navigation ==")
    page.goto(TARGET + "#/settings"); wait(page, 400)
    page.fill("#junoUrl", "https://example.test/juno-api")
    page.fill("#agentUrl", "https://example.test/agent-move")
    page.click("#settingsBackBtn"); wait(page)
    page.click("#menuDocsBtn"); wait(page)
    page.click("#docsBackBtn"); wait(page)
    page.click("#menuSettingsBtn"); wait(page)
    d = snap(page)
    check("Juno URL kept", d["junoUrl"] == "https://example.test/juno-api", d["junoUrl"])
    check("Agent URL kept", d["agentUrl"] == "https://example.test/agent-move", d["agentUrl"])
    page.goto(TARGET + "#/game"); wait(page, 400)
    check("settings live only on the settings screen", page.evaluate(
        "() => document.querySelectorAll('#screen-settings #junoUrl, #screen-settings #agentUrl').length === 2"))

    print("== 8. Docs: every section, aligned wording, no contradiction ==")
    page.goto(TARGET + "#/docs"); wait(page, 400)
    docs = page.inner_text("#screen-docs")
    heads = page.eval_on_selector_all("#screen-docs h2", "els => els.map(e => e.textContent.trim())")
    need = ["The board", "Income and building", "Moving", "Combat — the assault",
            "Treasures and relics", "The tech tree", "Fog of war", "Barbarians",
            "Town growth", "Winning", "Turn order"]
    check("all rule sections present", heads == need, str(heads))
    for token in ["Nordhold", "Emberhold", "Northford", "Crossroads", "Southmere", "Millbrook",
                  "B1, C2, D4, F1, A5, D6, G3", "1d6", "Smithing", "Fortification", "Logistics",
                  "Banking", "Gold cache", "Reinforcements", "Relic", "barbarian", "face-down",
                  "Occupy the enemy capital"]:
        if token.lower() not in docs.lower():
            check(f"docs mentions {token}", False)
    check("aligned treasures wording present",
          "3-4 plain tiles carry a treasure (2-3 in a v1.0 6x5 game)" in docs)
    check("aligned Banking wording present", "Each town you own pays 5 instead of 4" in docs)
    for bad in ["3 or 4 plains tiles", "pays +1 gold", "each town you own pays +1", "2-4 plain tiles"]:
        check(f"docs carries no contradictory '{bad}'", bad not in docs)
    page.click("#docsBackBtn"); wait(page)
    check("Docs back -> menu", on_screen(page, "menu"))

    print("== 9. 430 px: no horizontal overflow on any screen ==")
    m = browser.new_context(viewport={"width": 430, "height": 932}, device_scale_factor=2)
    mp = m.new_page()
    merr = []
    mp.on("pageerror", lambda e: merr.append(str(e)))
    for route in ["intro", "menu", "play", "settings", "docs", "game"]:
        mp.goto(TARGET + "#/" + route); mp.wait_for_timeout(400)
        o = mp.evaluate("""() => {
          const wide = [];
          document.querySelectorAll('body *').forEach(el => {
            const r = el.getBoundingClientRect();
            if (r.width > 0 && r.right > window.innerWidth + 1) wide.push(el.tagName + '.' + (el.className || '') + ':' + Math.round(r.right));
          });
          return { sw: document.documentElement.scrollWidth, iw: window.innerWidth, wide: wide.slice(0, 6),
                   vis: Array.from(document.querySelectorAll('.screen')).filter(s => !s.classList.contains('hidden')).map(s => s.id) };
        }""")
        check(f"430 px {route}: no horizontal scroll",
              o["sw"] <= o["iw"] + 1 and o["wide"] == [],
              f"scrollWidth {o['sw']} vs {o['iw']}" + (f", wide {o['wide']}" if o["wide"] else ""))
        check(f"430 px {route}: right screen only", o["vis"] == [f"screen-{route}"], str(o["vis"]))
        mp.screenshot(path=str(SHOTS / f"430-{route}.png"), full_page=True)
    check("no page errors at 430 px", merr == [], str(merr))
    m.close()

    print("== 10. screenshots + closure ==")
    sctx = browser.new_context(viewport={"width": 980, "height": 1500}, device_scale_factor=1)
    sp = sctx.new_page()
    for route in ["intro", "menu", "play", "settings", "docs", "game"]:
        sp.goto(TARGET + "#/" + route); sp.wait_for_timeout(350)
        sp.screenshot(path=str(SHOTS / f"desktop-{route}.png"), full_page=True)
    check("screenshots written for 6 screens x 2 widths",
          len(list(SHOTS.glob("*.png"))) == 12, str(len(list(SHOTS.glob("*.png")))))
    sctx.close()

    external = sorted({u.split("/")[2] for u in requests if u.startswith("http") and "127.0.0.1" not in u})
    check("no new external hosts (fonts only)", set(external) <= {"fonts.googleapis.com", "fonts.gstatic.com"},
          str(external))
    check("no JS page errors", errors == [], str(errors))

    ctx.close(); browser.close()

print()
print(f"RESULT: {'ALL PASS' if not fails else str(len(fails)) + ' FAIL(S)'}")
if fails:
    for f in fails:
        print("  - " + f)
    sys.exit(1)

#!/usr/bin/env python3
"""0322: second-player compensation proof (Ember starts with 4, Nordhold 3).

Engine half is engine-direct; page half drives the real page in Chromium.

  E1  fresh v1.1 engine position: B2 S=3, F6 R=4
  E2  fresh v1.0 engine position: B5 S=3, E1 R=3 (unchanged)
  E3  page->engine adapter roundtrip of the v1.1 setup keeps 3/4
  P1  page newState(): B2 nord 3, F6 ember 4
  P2  page newState(6x5 layout): both capitals 3 (v1.0 unchanged)
  P3  a share code produced by the PRE-change page (4b336a5) loads in the new
      page and still plays: capitals come back 3/3, armies explicit, doMove works

Usage: /usr/bin/python3 proof_0322_setup.py
Exit 0 only when every check passes.
"""
import os
import subprocess
import sys

BASE_SHA = "4b336a5"
WT = "/home/astroboy/wt/0321"
BRIDGE = os.path.join(WT, "pocket-conquest-bridge")
PAGE = os.path.join(WT, "pocket-conquest-page")
BASE_PAGE = os.path.join(PAGE, "index-base-0321.html")
PORT = 8977
URL = f"http://127.0.0.1:{PORT}/index.html"
BASE_URL = f"http://127.0.0.1:{PORT}/index-base-0321.html"

fails = []


def check(name, cond, detail=""):
    print(f"{'PASS' if cond else 'FAIL'}  {name}" + (f"  [{detail}]" if detail != "" else ""), flush=True)
    if not cond:
        fails.append(name)


# ---------- engine half -----------------------------------------------------
sys.path.insert(0, BRIDGE)
import game_state  # noqa: E402
import pocket_conquest as pc  # noqa: E402


def caps(pos):
    return {n: (t["capital"], t["armies"]) for n, t in pos["grid"].items() if t["capital"]}


v11 = caps(pc.initial_position())
check("E1 fresh v1.1 engine setup is 3 (S) / 4 (R)", v11 == {"B2": ("S", 3), "F6": ("R", 4)}, v11)

v10 = caps(pc.initial_position("v1.0"))
check("E2 fresh v1.0 engine setup is 3/3 (unchanged)", v10 == {"B5": ("S", 3), "E1": ("R", 3)}, v10)

pos = pc.initial_position()
page = game_state.page_state_from_engine(pos)
board = {
    name: {"terrain": t["terrain"], "name": t["name"], "owner": t["owner"],
           "armies": t["armies"], "ready": t["armies"] - t["immobile"]}
    for name, t in page["tiles"].items()
}
payload = {"game": "pocket-conquest", "you": "nord", "turn": 1,
           "gold": page["gold"], "board": board}
capes = game_state.capital_mapping_from_page(payload)
back = game_state.engine_position_from_page(payload, "S", capes)
check("E3 page->engine roundtrip keeps 3/4",
      caps(back) == {"B2": ("S", 3), "F6": ("R", 4)}, caps(back))

# ---------- page half -------------------------------------------------------
subprocess.run(["git", "-C", WT, "show", f"{BASE_SHA}:pocket-conquest-page/index.html"],
               stdout=open(BASE_PAGE, "w"), check=True)
server = subprocess.Popen(["/usr/bin/python3", "-m", "http.server", str(PORT),
                           "--bind", "127.0.0.1"], cwd=PAGE,
                          stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
try:
    from playwright.sync_api import sync_playwright

    with sync_playwright() as p:
        browser = p.chromium.launch()
        page_obj = browser.new_page()
        page_obj.goto(URL)
        page_obj.wait_for_function("typeof newState === 'function'")

        fresh = page_obj.evaluate(
            "() => { S = newState(fixedLayout(V11_SHAPE)); var o = {}; "
            "Object.keys(S.tiles).forEach(function (id) { var t = S.tiles[id]; "
            "if (t.terrain === 'capital') o[id] = [t.owner, t.armies]; }); return o; }")
        check("P1 page newState() v1.1 capitals are nord 3 / ember 4",
              fresh == {"B2": ["nord", 3], "F6": ["ember", 4]}, fresh)

        old = page_obj.evaluate(
            "() => { S = newState(fixedLayout({cols: 6, rows: 5})); var o = {}; "
            "Object.keys(S.tiles).forEach(function (id) { var t = S.tiles[id]; "
            "if (t.terrain === 'capital') o[id] = [t.owner, t.armies]; }); return o; }")
        by_owner = {v[0]: v[1] for v in old.values()}
        check("P2 page newState(6x5) v1.0 capitals are 3/3 (unchanged)",
              by_owner == {"nord": 3, "ember": 3}, old)

        # Produce a share code with the PRE-change page, then load it in the new one.
        base = browser.new_page()
        base.goto(BASE_URL)
        base.wait_for_function("typeof encodeState === 'function'")
        code = base.evaluate(
            "() => { S = newState(fixedLayout(V11_SHAPE)); return encodeState(); }")
        base.close()
        check("P3a base page produced a v1.1 share code", code.startswith("PC3."), code[:12])

        loaded = page_obj.evaluate(
            """(code) => {
                 S = decodeState(code);
                 var o = {};
                 Object.keys(S.tiles).forEach(function (id) {
                   var t = S.tiles[id];
                   if (t.terrain === 'capital') o[id] = [t.owner, t.armies];
                 });
                 var before = { owner: S.tiles.B2.owner, armies: S.tiles.B2.armies,
                                turn: S.turn, ply: S.ply };
                 var moved = doMove('nord', 'B2', 'B3', 1);
                 return { caps: o, before: before, moved: moved,
                          after: { owner: S.tiles.B3.owner, armies: S.tiles.B3.armies,
                                   src: S.tiles.B2.armies, turn: S.turn, ply: S.ply } };
               }""", code)
        check("P3b old code loads with its own 3/3 setup (no migration)",
              loaded["caps"] == {"B2": ["nord", 3], "F6": ["ember", 3]},
              loaded["caps"])
        check("P3c the loaded game plays a move",
              loaded["after"]["owner"] == "nord" and loaded["after"]["armies"] == 1
              and loaded["after"]["src"] == 2,
              loaded["after"])
        browser.close()
finally:
    server.terminate()
    server.wait(timeout=10)
    if os.path.exists(BASE_PAGE):
        os.remove(BASE_PAGE)

print()
print(f"proof_0322_setup failures: {len(fails)}" + (f" {fails}" if fails else ""))
sys.exit(1 if fails else 0)

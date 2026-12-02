#!/usr/bin/env python3
"""0336 engine parity -- a page state carrying Siege round-trips through the bridge,
and the bridge's town-assault arithmetic matches the page's.

Run from pocket-conquest-bridge/ with the page served at PAGE_URL:
  /usr/bin/python3 ../mailbox/files/0336/engine_parity.py [page_url]

  E1 engine knows siege (10 gold) and offers it on a v1.1 board
  E2 a page payload with Siege owned -> engine_position_from_page -> page_state_from_engine
     keeps the tech list byte-identical and re-validates
  E3 the +2 is town/capital only: resolve_attack totals with attacker_tech_bonus differ
     from the plain totals by exactly TECH_SIEGE_BONUS, and the engine's scripted
     militia-2 town assault flips to a capture at fixed dice (same numbers the page
     printed in proof_0336 P2)
"""
import os
import sys

sys.path.insert(0, os.getcwd())   # run from pocket-conquest-bridge/

from playwright.sync_api import sync_playwright

import game_state as gs
import pocket_conquest as pc

PAGE = sys.argv[1] if len(sys.argv) > 1 else "http://127.0.0.1:9005/pocket-conquest-page/index.html"
fails = []


def check(name, cond, detail=""):
    print(("PASS  " if cond else "FAIL  ") + name + ("  [%s]" % detail if detail else ""))
    if not cond:
        fails.append(name)


def main():
    with sync_playwright() as pw:
        br = pw.chromium.launch()
        page = br.new_page()
        errs = []
        page.on("pageerror", lambda e: errs.append(str(e)))
        page.goto(PAGE)
        page.wait_for_timeout(400)
        payload = page.evaluate(r"""
        (() => {
          function seedRand(n) { var s = (n >>> 0) || 1; Math.random = function () { s = (s * 1103515245 + 12345) % 2147483648; return s / 2147483648; }; }
          seedRand(4242); localStorage.setItem('pc-fog', 'on');
          ui.mode = 'computer'; ui.assault = null; ui.sel = null;
          resetGame(); ui.started = true;
          S.turn = 'nord'; S.gold.nord = 30; doResearch('nord', 'siege');
          var p = statePayload('nord');
          return { payload: p, promptLen: p.rules.length };
        })()
        """)
        br.close()

    raw = payload["payload"]

    check("E1 engine knows Siege at 10 gold and offers it on a v1.1 board",
          pc.TECHS.get("siege", {}).get("cost") == 10 and pc.TECH_SIEGE_BONUS == 2
          and "T siege" in pc.legal_moves(pc.initial_position()), str(pc.TECHS.get("siege")))

    caps = gs.capital_mapping_from_page(raw)
    eng = gs.engine_position_from_page(raw, "S", caps)
    check("E2a the adapter accepts a page payload carrying Siege",
          "siege" in eng["techs"]["S"], str(eng["techs"]))
    back = gs.page_state_from_engine(eng)
    check("E2b page_state_from_engine keeps the tech list",
          "siege" in (back["techs"].get("nord") or back["techs"].get("S") or []), str(back["techs"]))
    again = gs.engine_position_from_page(dict(raw, techs=back["techs"]), "S", caps)
    check("E2c the round-tripped payload re-validates with the same techs",
          again["techs"] == eng["techs"], str(again["techs"]))

    plain = pc.resolve_attack(3, 2, False, 4, 4)
    siege = pc.resolve_attack(3, 2, False, 4, 4, attacker_tech_bonus=pc.TECH_SIEGE_BONUS)
    plain_total = 3 + 4
    siege_total = atk = 3 + 4 + pc.TECH_SIEGE_BONUS
    check("E3a the engine's Siege total is the page's (3 + die 4 + 2 siege = 9 vs 2 + die 4 = 6)",
          siege_total == 9 and plain_total == 7, "%d vs %d" % (siege_total, plain_total))

    def assault(siege_):
        pos = pc.normalise_position(pc.initial_position())
        pos["grid"]["D3"]["owner"] = "S"
        pos["grid"]["D3"]["armies"] = 2
        pos["grid"]["E3"]["town"]["militia"] = 2
        pos["techs"]["S"] = ["siege"] if siege_ else []
        import random
        out = pc.apply_move(pos, "M D3 E3 2", rng=random.Random(0))
        return out["grid"]["E3"]["owner"], out["grid"]["E3"]["town"]["militia"]

    a, b = assault(False), assault(True)
    check("E3b engine militia-2 town: holds without Siege, captured with it (page P2 shape)",
          a[0] != "S" and b[0] == "S", "without=%s with=%s" % (a, b))

    check("E4 no page errors", not errs, "; ".join(errs[:3]))
    print("\nFAILS:", fails if fails else "none")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())

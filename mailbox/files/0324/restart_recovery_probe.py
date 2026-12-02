#!/usr/bin/env python3
"""0324: probe the restart-recovery behaviour the reviewer flagged (finding 1).

Runs against the branch tip's game_state.py, no server and no network:
  R1  an adopted id on the FIXED v1.1 board (B2/F6) is accepted with no stored map
  R2  an adopted id on a RANDOMISED board (C1/G7) is refused with no stored map
  R3  the same randomised board IS accepted when the creation-time map is supplied
      -- which is exactly what the in-memory store loses on a restart

Expects GameStateError from game_state for R2; any other outcome fails.
"""
import sys

sys.path.insert(0, "/home/astroboy/wt/0324/pocket-conquest-bridge")
sys.path.insert(0, "/home/astroboy/nordtronics/mailbox/files/0321")

import game_state as gs  # noqa: E402
import pocket_conquest as pc  # noqa: E402
import proof_spent_counts as P  # noqa: E402

fails = []


def check(name, cond, detail=""):
    print(("PASS  " if cond else "FAIL  ") + name + ("  [%s]" % (detail,) if detail else ""), flush=True)
    if not cond:
        fails.append(name)


def payload_with_capitals(caps):
    """A page payload whose capital tiles, terrain and owners are `caps`."""
    pos = pc.initial_position()
    raw = P.page_payload_v11(pos, "nord")
    for name, cell in raw["board"].items():
        if cell["terrain"] == "capital":
            cell["terrain"] = "plains"
            cell["owner"] = None
            cell["armies"] = 0
    for name, (side, armies) in caps.items():
        cell = raw["board"][name]
        cell["terrain"] = "capital"
        cell["owner"] = {"S": "nord", "R": "ember"}[side]
        cell["armies"] = armies
    return raw


print("== R1 fixed board, no stored map (an adopted id after a restart)")
try:
    fixed = payload_with_capitals({"B2": ("S", 3), "F6": ("R", 4)})
    got = gs.engine_position_from_page(fixed, "R", None)
    caps = {k: v["capital"] for k, v in got["grid"].items() if v.get("capital")}
    check("fixed-board adoption succeeds and labels both capitals", caps == {"B2": "S", "F6": "R"}, caps)
except Exception as exc:
    check("fixed-board adoption succeeds and labels both capitals", False, repr(exc))

print("\n== R2 randomised board, no stored map")
try:
    rand = payload_with_capitals({"C1": ("S", 3), "G7": ("R", 4)})
    gs.engine_position_from_page(rand, "R", None)
    check("randomised-board adoption is refused with GameStateError", False, "accepted -- claim not reproduced")
except gs.GameStateError as exc:
    check("randomised-board adoption is refused with GameStateError", True, str(exc))
except Exception as exc:
    check("randomised-board adoption is refused with GameStateError", False, repr(exc))

print("\n== R3 the same board with its creation-time map -- what a restart loses")
try:
    rand = payload_with_capitals({"C1": ("S", 3), "G7": ("R", 4)})
    got = gs.engine_position_from_page(rand, "R", {"C1": "S", "G7": "R"})
    caps = {k: v["capital"] for k, v in got["grid"].items() if v.get("capital")}
    check("with the stored map the randomised board converts", caps == {"C1": "S", "G7": "R"}, caps)
except Exception as exc:
    check("with the stored map the randomised board converts", False, repr(exc))

print("\nprobe failures: %d %s" % (len(fails), fails if fails else ""))
sys.exit(1 if fails else 0)

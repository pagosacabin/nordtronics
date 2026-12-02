import sys, copy
sys.path.insert(0, "/home/astroboy/wt/0312/pocket-conquest-bridge")
import pocket_conquest as pc, game_state

# Finding 3: a legacy tile that carries only `moved` (no `spent`) must normalise
# without an exception, decoding to a fully spent stack.
pos = pc.initial_position("v1.0")
pos["grid"]["B5"]["moved"] = True
del pos["grid"]["B5"]["spent"]
pos["grid"]["B4"]["moved"] = False
del pos["grid"]["B4"]["spent"]
norm = pc.normalise_position(pos)
print("legacy tile moved=True  ->", {k: norm["grid"]["B5"][k] for k in ("armies", "moved", "spent")})
print("legacy tile moved=False ->", {k: norm["grid"]["B4"][k] for k in ("armies", "moved", "spent")})
print("no exception raised: OK")

# Finding 1/2: an OLD page payload (no spent, no immobile) keeps the old
# inference -- ready 0 means a fully spent stack, ready>0 means built armies.
blank = pc.initial_position("v1.0")
board = {}
for name, tile in blank["grid"].items():
    owner = "nord" if tile["owner"] == "S" else "ember" if tile["owner"] == "R" else None
    if tile["terrain"] == "town" and owner is None and (tile["town"] or {}).get("militia"):
        owner, armies = "neutral", tile["town"]["militia"]
    else:
        armies = tile["armies"]
    board[name] = {"terrain": {"capital": "capital", "town": "town", "hill": "hills"}.get(tile["terrain"], "plains"),
                   "name": (tile["town"] or {}).get("name", ""), "owner": owner, "armies": armies,
                   "militia": (tile["town"] or {}).get("militia", 0), "ready": armies}
board["B5"].update({"owner": "nord", "armies": 3, "ready": 0})   # spent, old page: ready 0 only
payload = {"game": "pocket-conquest", "you": "nord", "turn": 1,
           "gold": {"nord": 10, "ember": 10}, "board": board}
caps = game_state.capital_mapping_from_page(payload)
eng = game_state.engine_position_from_page(payload, "S", caps)
print("old page ready=0 ->", {k: eng["grid"]["B5"][k] for k in ("armies", "moved", "spent")})
back = game_state.page_state_from_engine(dict(eng, side="S"))
print("engine -> page      ->", {k: back["tiles"]["B5"][k] for k in ("armies", "immobile", "spent")})

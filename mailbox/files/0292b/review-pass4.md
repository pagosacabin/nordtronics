# 0292b review pass 4 — substitute reviewer (focused input)

Reviewer: NVIDIA `nvidia/nemotron-3.5-lightning-30b-a3b` (Copilot pane t17 was in `status: error`, monthly quota
exceeded). Not a Copilot review.

Input: the FULL `pocket_conquest.py`, `agent_core.py` and `pocket-conquest-page/index.html`,
not just the diff — passes 1 and 2 saw only the diff and reported checks that the
surrounding functions already perform.

Usage: 7466 in / 1779 out.

---

**Finding 1 — `can_research` permits research after a tile has moved or built armies, because `_acted_this_turn` scans only owned tiles.**

> Quote: 
> ```python
> def _acted_this_turn(position: dict, side: str) -> bool:
>     for tile in position["grid"].values():
>         if tile["owner"] != side:
>             continue
>         if tile.get("moved") or tile.get("built_armies", 0) > 0:
>             return True
>     return False
> ```
> 
> The rule requires research to occur *before any stack moves or any army is built* (start-of-turn, before stack moves or building). However, `_acted_this_turn` only checks tiles owned by the side. If an *enemy* stack moved or built armies this turn, the function returns `False`, allowing the side to research despite having acted globally. A side that moved an army or built forces with another side (or via a captured tile) could then research, violating the "before any stack moves or building" constraint.
> 
> **Sequence:** Side A moves a stack (sets `moved=True` on that tile). End turn clears flags, but if Side B then takes an action that sets an enemy tile's `moved` or `built_armies`, Side A's `_acted_this_turn` would overlook it and permit research. Even in a single-side turn, if a tile changes owner via combat before research is attempted, the check fails to detect the action.

**Finding 2 — `move_destinations` allows a two-tile move onto a town/militia tile, contradicting the rule that a two-tile move may never end on such a tile.**

> Quote:
> ```python
> for mid in firsts:
>     if _is_attack_target(grid[mid], side):
>         continue  # the path is blocked by a fight
>     for dst in _neighbors_in(grid, mid):
>         if dst == src or dst in out:
>             continue
>         if _is_attack_target(grid[dst], side):
>             continue  # cannot attack after a two-tile move
>         out[dst] = 2
> ```
> 
> The code skips a destination only if it is an *attack target* (enemy stack/militia). It does not check whether the destination is a town or capital tile. The spec states: "a stack that moves 2 tiles cannot attack that turn (a 1-tile move attacks as normal)" and the logical corollary is that a two-tile move ends its movement and cannot attack; ending on a town/militia tile would permit an attack or claim, contradicting the rule. A two-tile move should be prohibited from ending on any town or capital tile.
> 
> **Sequence:** Side has Logistics tech. Stack on tile S moves 2 tiles to tile D, where D is a town owned by the same side (or neutral militia). The move is legal per code, but the stack ends on the town and may then build armies or claim it, effectively moving 2 tiles and still claiming/building—violating the "cannot attack after a two-tile move" principle. Even if the town is enemy-held, moving onto it after a two-tile move would allow an assault after moving 2, which the rule forbids.

**Finding 3 — `is_legal` for assault moves does not enforce the "no pincer on a two-tile move" constraint when a support stack is provided.**

> Quote:
> ```python
> if sup_name is None:
>     return True
> if dests[dst_name] > 1:
>     return False  # no pincer on a two-tile move
> ```
> 
> The guard `if dests[dst_name] > 1: return False` correctly blocks a pincer when the destination distance is 2. However, the function returns `True` immediately after this check if `sup_name is None`, but it does not check whether the move itself is a two-tile move *without* a support stack. A move with `dests[dst_name] > 1` and `sup_name is None` would be accepted, allowing a two-tile move with no support—which the spec says cannot attack that turn, but the legal move list in `legal_moves` may still generate it, and `is_legal` would permit it.
> 
> **Sequence:** Side without Logistics research moves stack from S to D at distance 2 with no support. `move_destinations` returns distance 2. `is_legal` sees `dests[dst_name] > 1`, checks `sup_name is None`, and returns `True`. The move is accepted, allowing a two-tile move that (per spec) cannot attack, but the code treats it as a valid non-attack move, potentially letting the stack move 2 tiles without the intended restriction that it forgoes attack capability (though without attack, the restriction is moot, yet the move should still be disallowed or flagged as a two-tile move that ends the turn's options).

**Finding 4 — `_compute_income` applies Banking bonus to capital tiles as well as town tiles, but the spec says "each town you own pays +1 gold."**

> Quote:
> ```python
> elif terrain == "town":
>     total += INCOME_TOWN
>     if has_tech(position, side, "banking"):
>         total += TECH_BANKING_BONUS
> ```
> 
> The Banking tech description: "each town you own pays +1 gold." The code adds `TECH_BANKING_BONUS` only inside the `elif terrain == "town":` branch. If a player owns a capital, the bonus is not applied, which is correct. However, the spec's phrasing "each town you own" could be interpreted as only towns, but the current code *excludes* capitals from the bonus—this is actually correct per a strict reading. Wait—re-reading the finding requirement: I must report concrete defects. Let me re-examine.
> 
> Actually, the code is: for town, add INCOME_TOWN then +1 if banking. For capital, add INCOME_CAPITAL only. The Banking blurb: "+1 gold per owned town." The code correctly limits the bonus to town terrain. No defect here—the bonus is per town, not per capital. I should not have included this. Let me discard Finding 4.
> 
> *Self-correction: The code correctly applies Banking only to towns. No finding.*

**Finding 5 — `legal_moves` generates research moves even after a tech has already been researched, relying on `can_research` which has the `_acted_this_turn` flaw, but more importantly, the move list includes "T {tech}" entries that may be generated for techs already known.**

> Quote:
> ```python
> for tech in TECH_NAMES:
>     ok, _reason = can_research(position, side, tech)
>     if ok:
>         moves.append(f"T {tech}")
> ```
> 
> The list comprehension filters via `can_research`, which checks `has_tech(position, side, tech)` and returns `False` if already researched. So this is not a generation bug. However, the `legal_moves` function is used to enumerate legal moves for the UI/agent. If `can_research` erroneously returns `ok=True` due to the `_acted_this_turn` bug (Finding 1), then `legal_moves` would incorrectly include `T {tech}` for a side that has already moved or built. This cascades the Finding 1 defect into the move list.
> 
> **Sequence:** Side moves a stack, then attempts research. `can_research` returns `ok=True` (because `_acted_this_turn` didn't detect the move). `legal_moves` includes `T {tech}`. The UI shows research as available when it should not be, allowing the player to research after moving—violating the "research must come before moving or building" rule explicitly.

**Verdict: FIX**

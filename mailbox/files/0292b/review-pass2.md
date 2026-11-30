# 0292b review pass 2 — substitute reviewer

Reviewer: NVIDIA `nvidia/nemotron-3.5-lightning-30b-a3b` (Copilot pane t17 was in `status: error`, monthly quota
exceeded — the same refusal 0282/0283/0292/0292a recorded). Not a Copilot review.

Input: `git diff 162af6a..HEAD` of the engine, the bridge prompt and the page (41041
bytes of diff) plus the task's spec.

Usage: 13318 in / 997 out.

---

FINDING 1 — BLOCKER: Python `can_research` allows research when `_acted_this_turn` is True if gold is sufficient, but the spec and JS both require research to be the *first* action before any move or build. The Python function `_acted_this_turn` checks if any tile of the side has moved or built armies, but `can_research` does not short-circuit on that condition being true — it proceeds to check gold. This creates a bypass where a player can move, then research in the same turn if they have enough gold, violating "one research per turn / first action only".

FINDING 2 — BLOCKER: Python `move_destinations` does not enforce the "cannot end a two-tile move on a defended tile" rule from the spec. The function builds destinations by iterating over neighbors of neighbors, but the check `_is_attack_target(grid[dst], side)` only prevents attacking after a two-tile move; it does not prevent ending movement on a tile defended by an enemy stack or militia. A stack can move two tiles and stop on an enemy-occupied tile, which contradicts "a stack that moves 2 tiles cannot attack that turn" and allows moving through/into fights.

FINDING 3 — BLOCKER: Python `is_legal` for movement does not validate that a destination is within `move_destinations` before checking support. The function computes `dests = move_destinations(position, src_name)` but then checks `if dst_name not in dests`, which is correct. However, the subsequent check `if dests[dst_name] > 1: return False` (no pincer on two-tile move) is placed after the `sup_name` check, meaning a support move onto a two-tile destination is rejected, but the initial destination validation is correct. The real issue is that `move_destinations` itself (Finding 2) may allow illegal destinations, making the legality check unsound.

FINDING 4 — MAJOR: Python `resolve_attack` adds `attacker_tech_bonus` and `defender_tech_bonus` but does not pass them from `apply_move` in all code paths. The `apply_move` function at line 955 constructs `atk_tech` and `def_tech` correctly, but the call to `resolve_attack` at line 961 passes `attacker_tech_bonus=atk_tech, defender_tech_bonus=def_tech`. However, earlier in the same function (lines 781+), the `resolve_attack` call for the main assault loop uses only `attacker_relic_bonus` and `defender_relic_bonus` without tech bonuses, meaning combats resolved before the tech bonuses are applied miss the +1 from Smithing/Fortification.

FINDING 5 — MAJOR: JavaScript `incomeFor` adds `+1` per town only when `hasTech(side, "banking")` is true, but the calculation uses `4 + bank` for town terrain, which correctly adds 1 to the base 4. However, the spec states Banking adds +1 gold *per owned town at income*, and the Python engine's `_compute_income` adds `TECH_BANKING_BONUS` (which is 1) *after* the base income. The JS code's approach of `4 + bank` is functionally equivalent, but the Python code path for town income must be verified: if the Python code adds the bonus *only* to town tiles and not capital tiles, it matches. Review needed to confirm Python adds `TECH_BANKING_BONUS` only on `terrain == "town"`.

FINDING 6 — MINOR: JavaScript `renderTech` button disabled state uses class `done` when the tech is already researched, but the button's `onclick` handler calls `doResearch` which checks `canResearch` again. If `canResearch` returns false (e.g., researched per turn ban), the button should be disabled, but the visual `done` class may persist incorrectly if the side researches a tech then the turn ends, leaving the button labeled `✓` with cost displayed but disabled — the `why` message "one tech per turn" should appear instead, but the current code shows `research comes first, before moving or building` via `researchBlockedReason` only when `canResearch` is false *and* `actedThisTurn` is true; the "one tech per turn" case uses a different code path that may not update the UI text correctly.

Verdict: FIX

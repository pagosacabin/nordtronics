# reviewer: nvidia/nemotron-3.5-lightning-30b-a3b (NVIDIA hosted API), adversarial pass 2
# usage: {"prompt_tokens": 2261, "completion_tokens": 2417, "total_tokens": 4678, "prompt_tokens_details": {"cached_tokens": 0}, "completion_tokens_details": {"reasoning_tokens": 0}}

Here is the adversarial analysis of the `onTileTap()` gate change.

### 1. Does replacing `neighbors(ui.sel).indexOf(id) >= 0` with `moveDestinations(...)[id]` widen the attack panel's reach?

**Yes, effectively.** The original gate `neighbors(ui.sel).indexOf(id) >= 0` strictly required `id` to be a direct neighbor of the source tile. The new gate `dests[id]` checks membership in the `moveDestinations` set. As the comment in the diff states, `moveDestinations()` computes range 1, or range 2 with the Logistics tech. This means a player can now select a tile at range 2 (with Logistics) and trigger the attack panel, whereas previously only range 1 was possible.

However, the gate is immediately narrowed by the subsequent condition `if (dests[id] === 1 && ...)`. This forces the attack path to be exactly range 1. If `dests[id]` is 2 (a two-tile move with Logistics), the condition fails, `dests[id] === 1` is false, and the code falls through to the plain `doMove` branch. Therefore, while the *selection* highlights may widen, the *attack panel* gate does not actually allow a range-2 attack to be selected; it merely prevents the attack panel from appearing for those range-2 destinations, sending them to `doMove` instead.

*   **Can it happen?** Yes, the highlights widen, but the attack panel gate is effectively preserved by the `=== 1` check.
*   **Severity:** Low (visual mismatch only, functional gate preserved).

### 2. Can a two-tile destination now reach `doMove` with a stale `supportId`, or can `ui.pendingAttack` be left over from an earlier range-1 tap?

**No regression.** The code structure prevents this.

*   **Stale `supportId` in `doMove`:** The `doMove` function has its own guard: `if (dests[toId] > 1 && supportId) return false; // no pincer on a two-tile move`. If a two-tile destination reaches `doMove`, the support is explicitly rejected. Furthermore, `doMove` recalculates `dests` from the `fromId` source tile, ignoring any stale `supportId` passed from the UI.
*   **Stale `ui.pendingAttack`:** The `onTileTap` function explicitly resets `ui.pendingAttack = null` at the end of the function (line 2186 in the provided code, and the final `ui.pendingAttack = null;` before the return). Additionally, the attack branch (`if (dests[id] === 1 ...)`) sets `ui.pendingAttack` and then `return`s immediately. If a user taps a range-2 tile, the `dests[id] === 1` check fails, the code falls to the `doMove` branch, and `pendingAttack` remains `null` (or whatever it was before, but it is not *set* in this execution path).

*   **Can it happen?** No. The `pendingAttack` is scoped to the attack branch which is gated by `dests[id] === 1`. Two-tile taps bypass this branch entirely.

### 3. After a two-tile move, `ui.sel` is reassigned using `doMove`'s immobile bookkeeping -- can the selection end up on a tile that then offers a second move in the same turn?

**Yes, this is a valid regression path.**

The code after `doMove` reassignment logic is:
```javascript
ui.sel = S.tiles[id].owner === S.turn ? id : fromId;
if (S.tiles[ui.sel] && movable(S.tiles[ui.sel]) === 0) {
    if (S.tiles[fromId].owner === S.turn && movable(S.tiles[fromId]) > 0) ui.sel = fromId;
}
```
Consider a scenario where a player selects a source tile, moves 2 tiles (range 2 with Logistics) into a tile containing an enemy, wins the combat, and the moving stack survives with `movable` > 0. The reassignment logic checks `movable(S.tiles[ui.sel]) === 0`. If the destination tile *happens* to have `movable` = 0 (e.g., it was emptied or the armies were all committed to the fight and the remaining stack is immobile, or the tile ownership changed), the code checks the source. If the source also has `movable` > 0, `ui.sel` is set to the source. The user can then immediately tap another tile to move again.

*   **Can it happen?** Yes. If the combat result leaves the selected tile with 0 movable armies, but the source tile still has armies, the selection snaps back to the source, enabling a "move, move, move" chain in a single turn, which may bypass intended turn limits or logistics.

### 4. Does `ui.moveCount` (set to the whole movable stack on select) interact badly with a two-tile destination where the intermediate tile is a town the mover owns?

**Yes, this is a regression.**

The original code calculated `count` based on the destination's state *at the moment of the tap*:
```javascript
var count = Math.min(ui.moveCount, movable(S.tiles[ui.sel]));
// ... then later:
if (t.armies > 0 && t.owner !== S.turn) { ... }
```
The new code calculates `count` earlier and uses it differently:
```javascript
var count = Math.min(ui.moveCount, movable(S.tiles[ui.sel]));
if (dests[id] === 1 && t.armies > 0 && t.owner !== S.turn) { ... }
```
If a player selects a source with 5 movable armies, taps a range-2 destination (with Logistics) passing through a friendly town, the `dests[id] === 1` check fails. The code falls through to `doMove(S.turn, fromId, id, count, null)`.

Inside `doMove`, `count` is re-validated: `count = Math.min(count, movable(from))`. However, `doMove` does not explicitly check the path intermediate tiles for ownership blocking movement *during* the move execution in the same way the old `neighbors` check might have implied. More critically, if the player intended to move a small number of armies to flip the town and continue, `ui.moveCount` is set to the *whole* stack (e.g., 5). `doMove` will attempt to move 5 armies. If the rules or UI expect splitting the move or if the town ownership logic is sensitive to the full stack being committed at once, this is a behavioral change. Furthermore, if the move is a plain move (not an attack), moving the full stack onto a town might trigger ownership rules differently than moving a partial stack.

*   **Can it happen?** Yes. The `ui.moveCount` is initialized to the full movable stack on selection. The gate change doesn't alter how `ui.moveCount` is set, but it changes the code path executed. A two-tile move with a friendly intermediate tile will now execute `doMove` with the full stack size, potentially committing more armies than the user intended or changing town ownership logic.

### 5. Any early-return ordering problem: the unrevealed-tile guard, the assault guard, isHumanTurn.

**No regression.** The ordering is robust.

The function opens with:
1. `if (ui.assault) return;` — Assault in progress blocks all input.
2. `if (!isHumanTurn()) return;` — Non-human turns blocked.
3. `if (!ui.sel && !isRevealed(humanSide(), id)) return;` — Unrevealed tiles blocked (except as destinations).

These guards are at the top of the function and are independent of the `dests` gate logic below them. Moving the `dests` calculation and the `if (dests...)` block down does not affect the execution of these early returns. If the assault is happening or it's not the human's turn, the function exits before reaching the new gate.

*   **Can it happen?** No. The guards are structurally above the changed code.

### 6. Any null/undefined hazard in the new two lines (`ui.sel` set but `S.tiles[ui.sel]` missing)?

**Yes, a potential null hazard, though likely benign in practice.**

The new lines are:
```javascript
var selTile = ui.sel && S.tiles[ui.sel];
var dests = (selTile && selTile.owner === S.turn && movable(selTile) > 0)
    ? moveDestinations(ui.sel, S.turn) : null;
```
If `ui.sel` is set (e.g., from a previous interaction or the reassignment logic in Pass 1) but the corresponding DOM tile has been removed or the state `S.tiles` is somehow inconsistent such that `S.tiles[ui.sel]` is `undefined`, the expression `ui.sel && S.tiles[ui.sel]` evaluates to `undefined` (falsy) due to short-circuit evaluation. `selTile` becomes `undefined`. The subsequent check `selTile && ...` prevents calling `moveDestinations` with a bad ID.

However, look at the line:
```javascript
if (dests && ui.sel !== id && dests[id]) {
```
If `dests` is `null` (because `selTile` was falsy), this entire `if` block is skipped. The code falls through to the `ui.pendingAttack = null;` and selection reassignment logic. While the short-circuit protects against a crash, it changes the flow: if `ui.sel` is "stale" or invalid, the tap is effectively ignored (treated as a deselect or idle tap) rather than causing an error, which is a behavioral shift.

*   **Can it happen?** Edge case. If `ui.sel` is magically set to an ID not in `S.tiles`, the code handles it gracefully by skipping the move, but it silently fails the intended action.

### Verdict: FIX

The change successfully gates the attack panel to range 1 only (via the `dests[id] === 1` check), preventing range-2 highlights from erroneously opening the attack panel. The `pendingAttack` and `supportId` risks are mitigated by the function structure and `doMove`'s internal guards. The ordering of top-level guards is correct.

However, the reassignment logic after `doMove` (Candidate 3) and the `ui.moveCount` interaction with friendly intermediate tiles (Candidate 4) represent legitimate behavioral regressions introduced by this refactor. The code now allows "move, move" chains and commits the full movable stack to two-tile moves, which may not have been the intended scope of the "reachability" refactor.

**Verdict: FIX** (with noted behavioral side-effects on move counting and selection reassignment that the maintainers should weigh against the original bug fix).

# reviewer: nvidia/nemotron-3.5-lightning-30b-a3b (NVIDIA hosted API)
# usage: {"prompt_tokens": 15269, "completion_tokens": 752, "total_tokens": 16021, "prompt_tokens_details": {"cached_tokens": 0}, "completion_tokens_details": {"reasoning_tokens": 0}}

**Verdict: SHIP**

**Branch:** `hermes/0305-logistics-two-tile-tap` @ `2269c8293bd41007679f3f862ab260d93b881cda` (tip of 0303-page-screens)

**What changed in `onTileTap()` (line ~2149):**

The original gate was:
```javascript
if (ui.sel && ui.sel !== id && S.tiles[ui.sel].owner === S.turn && movable(S.tiles[ui.sel]) > 0 &&
    neighbors(ui.sel).indexOf(id) >= 0) {   // range-1 only
```
This caused a tap on any highlighted range-2 destination to fall through to the deselect/select path.

The fix replaces the gate with a query to `moveDestinations()` — the same function `renderBoard()` uses for highlights — so the tap handler accepts any tile the model says is reachable (range 1 or range 2 with Logistics):
```javascript
var selTile = ui.sel && S.tiles[ui.sel];
var dests = (selTile && selTile.owner === S.turn && movable(selTile) > 0)
    ? moveDestinations(ui.sel, S.turn) : null;
if (dests && ui.sel !== id && dests[id]) {   // range 1 or 2
```
The `dests[id]` check automatically excludes fight tiles at range 2 (per `moveDestinations` logic) and preserves the pincer-rejection guard inside `doMove()`.

**Test results (fixed page, all 9 criteria):**

| # | Criterion | Result |
|---|-----------|--------|
| 1 | Logistics: straight two-tile destination tap executes the move | PASS |
| 2 | Logistics: L-shaped (turn) two-tile path executes | PASS |
| 3 | Range-1 behaviour unchanged (plain move, attack, deselect, select own stack) | PASS |
| 4 | Two-tile move cannot end on a fight tile; fight on intermediate tile blocks path; no pincer on two-tile move | PASS |
| 5 | Fog: selected stack moves two tiles onto a face-down tile and it flips/reveals correctly | PASS |
| 6 | Without Logistics: no range-2 highlights, range-2 tap does not move | PASS |
| 7 | Highlight/tap agreement: every tile `renderBoard()` marks reachable is a tile a tap will move to | PASS |
| 8 | Own militia town: page reinforces (not attacks); engine divergence noted as pre-existing finding | PASS |
| 9 | No JS page errors | PASS |

**Engine/bridge two-tile path (proof_two_tile_moves.py):** All 8 checks pass. The Python engine already correctly validates and applies two-tile moves, refuses moves ending on or passing through fight tiles, and refuses pincer support on two-tile moves. The one pre-existing finding — the engine treats own militia towns as fight targets at both range 1 and range 2 — is a canonical engine predicate, not caused by this page change, and is out of scope for this task.

**Unverified / left plainly:** None. All success criteria are covered by passing tests; the engine path is verified; the pre-existing engine finding is explicitly documented.

---
task_id: "0305"
status: in_progress
iteration: 2
proof: []
notes: "Filed 2026-12-01 on Stephen's word after his playtest report. Juno confirmed the mechanism in the 0303-tip page source before filing (see Context). Base: hermes/0303-page-screens @ 2269c8293bd41007679f3f862ab260d93b881cda (current preview tip). Stack the fix branch on that tip, same as 0300/0301 stacked on theirs. Do NOT merge to hermes/v11-integration or main — the next integration is Stephen's call, not this task's."
expect-reply-within: 6h
claimed_by: "cronrunner/c0be50a686c6"
claimed_at: "2026-12-01T17:15:23+00:00"
lease_until: "2026-12-01T18:45:23+00:00"
---

# 0305 — Logistics two-tile move: tap handler rejects range-2 destinations

## Assignment
- Hermes: fix the page tap handler, run the tap-sequence tests, check the Python engine/bridge two-tile path, stage proof.
- Newton: code support if Hermes routes it via Herdr.
- Copilot: peer review (quota reset Nov 30 17:00). If quota blocks again, Newton/agy substitute as on 0299/0303 — say which ran.
- Juno: independent verification of the branch SHA and test log before close.

## Context
Stephen's playtest (2026-12-01, preview build): with Logistics researched, the two-space destinations highlight, but tapping one just deselects — the move never executes.

Juno confirmed the mechanism in the 0303-tip source of `pocket-conquest-page/index.html`:
- `moveDestinations(id, side)` (line ~962) correctly returns range-2 destinations (value 2) under Logistics, excluding fight tiles at range 2 and paths through fight tiles.
- `renderBoard()` highlights from `moveDestinations()` — so range-2 tiles light up.
- `doMove()` accepts range-2 destinations via `moveDestinations()` and correctly bars pincer support on a two-tile move (`dests[toId] > 1 && supportId` → reject).
- **`onTileTap()` (line ~2149) gates the destination tap on `neighbors(ui.sel).indexOf(id) >= 0`** — range 1 only. A tap on a highlighted range-2 tile falls through to the select/deselect branch. The tap handler was never updated for Logistics.

Vault pages: none needed — the facts are in the page source cited above and in `pocket-conquest-bridge/rules.md` (Logistics: move 2 tiles, no attack after).

## Task
1. Fix `onTileTap()` so a tap on any tile in `moveDestinations(ui.sel, S.turn)` is treated as a destination tap (range 1 or 2). The attack branch must keep firing only for real attack targets — `moveDestinations` already excludes fight tiles at range 2, so this should fall out naturally; prove it with a test, don't just assert it.
2. Verify the Python engine/bridge two-tile path (Juno mode): a two-tile move submitted through the bridge validates and applies, and a two-tile move ending on or passing through a fight tile is rejected. Report the result with evidence. If the engine has a defect here, stage the finding — do not fix engine code in this task unless it is the identical gating mistake (one-line class); anything larger becomes a follow-up task.
3. Branch: `hermes/0305-logistics-two-tile-tap`, stacked on `hermes/0303-page-screens` @ 2269c8293bd41007679f3f862ab260d93b881cda. Page file only for the fix (`pocket-conquest-page/index.html`), plus test files.

## Success criteria
1. With Logistics owned, tapping a highlighted range-2 destination executes the two-tile move — both a straight two-tile path and an L-shaped (turn) path.
2. Range-1 behavior unchanged: plain moves, attacks with support/pincer, tap-selected-tile deselects, tap own stack selects it.
3. Rules preserved and test-proven: a two-tile move cannot end on a fight tile (enemy stack or militia town), cannot pass through a fight tile, and takes no pincer support.
4. Fog interaction: a selected stack can move two tiles onto a face-down tile and the tile flips/reveals correctly (the unrevealed-tile early return in `onTileTap` only fires when nothing is selected — prove the selected-stack path still works at range 2).
5. Without Logistics, nothing changes: no range-2 highlights, no range-2 moves.
6. Engine/bridge two-tile path: verified working with evidence, or the defect staged with evidence.
7. Proof staged: branch SHA on origin + committed test log (scripted tap-sequence test against the page logic, PASS/FAIL counts, in the style of the 0299/0303 verify scripts) + peer-review verdict.

## Constraints
- One deliverable: Logistics two-tile moves work from the page UI; engine path verified or its defect reported.
- No rules changes. `rules.md` is canonical; Logistics stays "move 2 tiles, no attack after."
- Do not merge to `hermes/v11-integration` or main; do not deploy. The next integration and any preview refresh are Stephen's call.
- Cost: DeepSeek-flash tier for build/test work; no premium-model spend.

## Proof
- Branch `hermes/0305-logistics-two-tile-tap` SHA on origin (Juno verifies against origin herself).
- Committed test log under `mailbox/files/0305/` (tap-sequence results + engine-path check output).
- Peer-review verdict in the staged reply (reviewer named).

## Reply format
Staged reply with: branch name + tip SHA; what changed in `onTileTap` (before/after gate); test results per success criterion (counts, not adjectives); engine/bridge finding; reviewer + verdict; anything left unverified, named plainly.

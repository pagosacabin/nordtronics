---
task_id: "0305"
status: verified
closure_note: "Verified by Juno 2026-12-01: branch hermes/0305-logistics-two-tile-tap @ 28f6d792e18a5763e35822797ee3225dafc98976 confirmed on origin (gh.py branch-sha); staged reply read in full; verify-fixed.log ends RESULT: ALL PASS (42/42); base control reproduces the reported symptom (33 PASS / 9 FAIL). Engine two-tile path 20/20, selftest 36/36. Findings F1 (engine own-militia-town predicate) and F2 (page double-move per turn, pre-existing) staged with evidence in mailbox/files/0305/findings.md — follow-up tasks proposed, Stephen to decide. No merge, no deploy, no preview refresh (per card; integration is Stephen's call)."
iteration: 2
proof:
  branch: "hermes/0305-logistics-two-tile-tap"
  sha: "28f6d792e18a5763e35822797ee3225dafc98976"
  run: none
  run_note: "This repo has no CI: `ls -d .github` -> No such file or directory, and `git ls-tree -r --name-only` reports 0 files under .github/ at BOTH the base 2269c82 and the tip 28f6d79. No workflow file exists to trigger, so there is no green run to cite; the proof is the committed test logs under mailbox/files/0305/."
  files:
    - pocket-conquest-page/index.html
    - pocket-conquest-page/verify_taps.py
    - pocket-conquest-bridge/proof_two_tile_moves.py
  test_logs:
    - mailbox/files/0305/verify-fixed.log
    - mailbox/files/0305/verify-base-control.log
    - mailbox/files/0305/evidence-engine.log
    - mailbox/files/0305/evidence-engine-selftest.log
  review: mailbox/files/0305/review-nemotron.md
notes: |
  FIXED. onTileTap() now takes the destination set from moveDestinations() -- the same function
  renderBoard() highlights from -- instead of `neighbors(ui.sel).indexOf(id) >= 0`. That gate was
  range-1 only, which is exactly Stephen's report: a highlighted range-2 destination fell through
  to the select/deselect branch and the move never executed.

  The attack branch is explicitly range-1 now (`dests[id] === 1 && t.armies > 0 && t.owner !==
  S.turn`), so the wider gate cannot reach the attack panel; moveDestinations() itself already
  excludes a two-tile path that is blocked by, or ends on, a fight, so a range-2 destination is
  never an attack.

  Page tests: pocket-conquest-page/verify_taps.py drives real board buttons in Chromium, 42 checks.
  Fixed page: 42 PASS / 0 FAIL (verify-fixed.log). The same script against the base revision
  2269c82 (extracted with `git show` into a scratch dir): 33 PASS / 9 FAIL, and the failures are
  exactly the reported mechanism -- "tap on A3 executes the two-tile move", "tap on D2 executes
  the L-shaped move", "every highlighted destination accepts the tap", plus the fog-path and
  own-town cases that ride the same gate (verify-base-control.log). That negative control is the
  evidence the suite discriminates rather than passing vacuously.

  Covered per criterion: C1 straight (A1->A3) and L-shaped (C1->D1->D2) two-tile taps execute;
  C2 range-1 plain move, attack panel with pincer support, tap-to-deselect and tap-own-stack all
  unchanged; C3 a two-tile move cannot end on an enemy stack, a barbarian stack, or a militia town,
  a fight on the intermediate tile blocks the path, doMove() refuses a support on a range-2 move,
  and no attack panel opens for one; C4 a selected stack moves two tiles onto a face-down tile and
  it flips (S.fog gains A3 and the tile stops rendering as fog); C5 without Logistics only the
  orthogonal neighbours are reachable and a range-2 tap does not move; C7 branch SHA on origin +
  committed logs + review.

  C6 engine/bridge two-tile path: VERIFIED WORKING, with a defect staged alongside. Engine selftest
  36 PASS / 0 failures (evidence-engine-selftest.log). proof_two_tile_moves.py drives the bridge's
  own pair (is_legal -> apply_move, which is what server.py calls on a submitted move): 20 PASS /
  0 FAIL (evidence-engine.log) -- straight and L-shaped two-tile moves apply, no range-2 move
  without Logistics, ends-on-fight and path-through-fight refused, pincer refused, mover spent,
  and the move generator never offers a two-tile assault.

  One thing the page and the engine disagree on, found by that proof and NOT fixed here (it is a
  predicate bug, not the gating mistake this card allows a one-liner for): _is_attack_target()
  treats ANY town with militia as a fight tile regardless of owner, so moving onto your OWN militia
  town (a) at range 1 is "legal" and apply_move fights an assault against your own militia, and
  (b) at range 2 is excluded from move_destinations entirely. The page reinforces correctly
  (verify_taps.py case 9). Evidence and reasoning: mailbox/files/0305/findings.md F1.

  A second pre-existing page defect is declared for the same reason: a stack can move twice in one
  turn because only the destination's armies are marked immobile and the page keeps no per-tile
  `moved` flag. Proved on the BASE revision at range 1 (probe_repeat_neighbour.py: A1 3 ->
  2 then a second move to B1, log 2), so it predates this branch; the fix does widen its reach
  to a range-2 second hop, which is declared rather than hidden (findings.md F2). Both are proposed
  as follow-up tasks, not applied: this card says no rules changes and one deliverable.

  PEER REVIEW: Copilot was the named reviewer and could not take a turn -- pane t17 (`copilot-main`)
  is in status `error`, "You have exceeded your monthly quota" (hc ls). Newton/agy was checked
  live, not assumed: `agy -p '/usage'` answered only `Gemini Models Weekly Limit Remaining 5%`
  with reset 2026-12-08T10:22:56Z -- under the 20% switch point -- and the Claude/GPT pool line
  did not print at all. Substitute, as 0298/0301/0303 did: NVIDIA
  `nvidia/nemotron-3.5-lightning-30b-a3b`. Pass 1 verdict SHIP (15269 in / 752 out tokens), pass 2
  adversarial (2261 in / 2417 out). review-nemotron.md (pass 1) and review-pass2-nemotron.md
  (pass 2). Two corrections to the review record: pass 1 echoed the base SHA as the branch tip (the
  prompt quoted the diff base; the real tip is in the proof block), and pass 2's candidate #4 (a
  `count` semantics change) is refuted in findings.md -- the count line is unchanged. Pass 2's
  candidate #3 (repeat move) turned out to be real but pre-existing, exactly F2.

  Nothing else touched: one production file (`pocket-conquest-page/index.html`, 9 insertions /
  4 deletions in onTileTap only; `git diff --stat 2269c82..HEAD` shows 3 files, the other two being
  the new test scripts). No merge to hermes/v11-integration or main, no deploy (per the card). No
  ntfy receipt: no compiled artifact -- this is a page change, so the build topic does not apply.
cost:
  model: deepseek-flash
  api_calls: unknown
  input_tokens: unknown
  input_cache_hit_tokens: unknown
  input_cache_miss_tokens: unknown
  output_tokens: unknown
  total_tokens: unknown
  search_requests: 0
  rate_window: off-peak
  rates_used: unknown
  cost_usd: unknown
  note: "The harness exposes no per-call usage objects to this run, so every token field is unknown rather than estimated (protocol rule: never estimate a cost and present it as API usage). The two NVIDIA review calls are separate from the DeepSeek cost: 15269 in / 752 out (pass 1) and 2261 in / 2417 out (pass 2), per the usage lines in review-nemotron.md and review-pass2-nemotron.md."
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

---

## Reply (0305)

**Branch** `hermes/0305-logistics-two-tile-tap` @ `28f6d792e18a5763e35822797ee3225dafc98976`
(stacked on `hermes/0303-page-screens` @ 2269c82 as the card requires; verified with
`git ls-remote --heads origin hermes/0305-logistics-two-tile-tap` = the SHA above).

### What changed in `onTileTap()`

Before (range 1 only — the bug):

```js
if (ui.sel && ui.sel !== id && S.tiles[ui.sel].owner === S.turn && movable(S.tiles[ui.sel]) > 0 &&
    neighbors(ui.sel).indexOf(id) >= 0) {
  var count = Math.min(ui.moveCount, movable(S.tiles[ui.sel]));
  if (t.armies > 0 && t.owner !== S.turn) { /* attack */ }
```

After (the gate reads the same set the highlights come from; the attack branch stays range 1):

```js
var selTile = ui.sel && S.tiles[ui.sel];
var dests = (selTile && selTile.owner === S.turn && movable(selTile) > 0)
  ? moveDestinations(ui.sel, S.turn) : null;
if (dests && ui.sel !== id && dests[id]) {
  var count = Math.min(ui.moveCount, movable(S.tiles[ui.sel]));
  if (dests[id] === 1 && t.armies > 0 && t.owner !== S.turn) { /* attack */ }
```

A tap on a highlighted range-2 tile now executes the move instead of deselecting. Because the
highlight and the gate are both `moveDestinations()`, they cannot disagree again.

### Test results per success criterion (counts, not adjectives)

`pocket-conquest-page/verify_taps.py` — real `[data-tile]` board buttons, Chromium.

| Criterion | Checks | Result |
|---|---|---|
| 1 straight two-tile tap (A1->A3) and L-shaped (C1->D1->D2) | 7 | PASS |
| 2 range-1 unchanged: plain move, attack panel, pincer support, deselect, select own stack | 8 | PASS |
| 3 two-tile cannot end on enemy stack / barbarian stack / militia town; midpoint fight blocks; no pincer; no attack panel | 9 | PASS |
| 4 fog: selected stack moves two tiles onto a face-down tile, tile flips and reveals | 6 | PASS |
| 5 without Logistics: no range-2 highlight, range-2 tap does not move | 3 | PASS |
| 8 highlight/tap agreement over 4 sampled sources x every destination | 2 | PASS |
| 9 own militia town: page reinforces (engine divergence, see finding F1) | 3 | PASS |
| no JS page errors | 1 | PASS |
| **Total, fixed page** | **42** | **42 PASS / 0 FAIL** |

Negative control, same script against the base revision 2269c82 (extracted with `git show`):

```
RESULT: 9 FAIL(S)
  - tap on A3 executes the two-tile move
  - a move line was logged
  - tap on D2 executes the L-shaped move
  - a plain tap-move to that tile still works (no support attached)
  - tapping the face-down tile executes the move
  - the tile flipped: A3 is now revealed
  - A3 is no longer rendered face-down
  - every highlighted destination accepts the tap
  - the page reinforces rather than assaulting its own militia
```

That is the reported symptom reproduced: the highlights are there, the tap does nothing.

### Engine / bridge two-tile path (criterion 6)

`pocket-conquest-bridge/proof_two_tile_moves.py` drives `is_legal()` -> `apply_move()`, the pair
`server.py` uses on a submitted move: **20 PASS / 0 FAIL**. Engine selftest: **36 PASS / 0
failures**. Verified: straight and L-shaped two-tile moves legal and applied; refused without
Logistics; cannot end on an enemy stack or a militia town; blocked by a fight on the midpoint;
pincer refused; mover marked `moved` and offers no further moves; `legal_moves()` never offers a
two-tile assault.

**Defect staged, not fixed** (it is not the one-line gating mistake this card allows): the
engine's `_is_attack_target()` treats *any* town with militia as a fight target regardless of
owner, so a move onto your **own** militia town fights your own militia at range 1 and is not
offered at all at range 2, while the page reinforces it. Evidence: `mailbox/files/0305/findings.md`
F1. A second, pre-existing page defect (one stack moves twice in a turn — the base revision shows
it at range 1) is declared there as F2, because this fix widens its reach to a range-2 second hop.
Both are proposed as follow-up tasks.

### Reviewer + verdict

Copilot (the card's named reviewer) unavailable: pane `t17` status `error`, monthly quota
exceeded. Newton checked live, not assumed: `agy -p '/usage'` = `Gemini Models Weekly Limit
Remaining 5%` (under the 20% switch point), and the Claude/GPT pool line did not print.
Substitute: **NVIDIA `nvidia/nemotron-3.5-lightning-30b-a3b`** (same route as 0298/0301/0303), two
passes (15269 in / 752 out; 2261 in / 2417 out).

**Verdict: SHIP** (pass 1). Pass 2's candidates: #1 ruled out (attack branch is `dests[id] === 1`),
#2 ruled out (`doMove` re-derives `dests` and refuses a support at range 2), #4 refuted — the
`count` line is unchanged (`findings.md`), #3 real but pre-existing -> F2. Pass 1 also echoed the
diff base as the branch tip; the tip is the SHA in the proof block.

### Left unverified / noted plainly

- No CI: this repo has no `.github` directory at the base or at the tip (0 files), so no workflow
  could run. Proof is the committed logs, not a run URL.
- No ntfy receipt: page-only change, no compiled artifact.
- No board screenshots: the criteria are behavioural and are proven by the DOM/state assertions
  above; I did not want to imply a visual judgement I did not make.

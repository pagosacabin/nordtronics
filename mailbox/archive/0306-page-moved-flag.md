---
task_id: "0306"
status: verified
iteration: 2
proof:
  branch: hermes/0306-page-moved-flag
  sha: 713a783d80038a871de033ff161dc23d8905ef7a
  base: 28f6d792e18a5763e35822797ee3225dafc98976
  run: none
  run_reason: "pagosacabin/cabin-play has no .github/workflows/ at all (ls .github/workflows/ -> empty), so no workflow can start on this branch; 0305 staged the same way. The proof is the committed test logs, run locally against the branch tip."
  files:
    - pocket-conquest-page/index.html
    - pocket-conquest-page/verify_moved.py
  test_logs:
    verify_moved_fixed: mailbox/files/0306/verify-fixed.log
    verify_moved_base_control: mailbox/files/0306/verify-base-control.log
    verify_taps_regression: mailbox/files/0306/verify-taps-regression.log
    engine_selftest: mailbox/files/0306/engine-selftest.log
  review:
    reviewer: "nvidia/nemotron-3.5-lightning-30b-a3b (NVIDIA hosted API) — Copilot pane t17 is over its monthly quota, verified live this run"
    verdict: SHIP
    pass1: mailbox/files/0306/review-nemotron.md
    pass2: mailbox/files/0306/review-pass2-nemotron.md
notes: |
  F2 fixed on the page: a stack that moved or fought is spent for the rest of its turn, matching
  the engine's `moved: True` and the page's own Docs line. One marker, one place to clear it.

  WHAT CHANGED (pocket-conquest-page/index.html, +24/-4 in the fix commit):
   - newState(): every tile carries `moved: false`.
   - movable(t) returns 0 when `t.moved` — the single gate every path already reads: renderBoard's
     highlights, onTileTap's destination gate, aiTakeTurn's stack list, legalSummary and
     statePayload's `ready`.
   - doMove() plain move: `from.moved = true` AND `to.moved = true` (the arriving stack, and any
     troops already on the tile it merged into).
   - finishAssault() (both outcomes): every `a.parts` tile gets `moved = true`, and on a capture
     the taken tile too. This is the UI's assault path (beginAssault -> makeAssault ->
     finishAssault) as well as doMove's.
   - endPly(): `moved = false` for the side whose turn begins, next to the existing immobile reset.
   - encodeState()/decodeState(): a `spent` map (tile id -> 1) travels in the share code, for both
     the PC3 v1.1 and the legacy PC1 v1.0 codecs; old codes carry no map and decode fresh.
   - adoptState(): takes a remote `moved` if one is sent, and clears the marker for the side to
     move when the bridge hands the turn back (mirrors endPly; without it a tile spent before the
     turn was sent would stay blocked next turn).
   - Juno mode needs no bridge change: game_state.engine_position_from_page() already derives
     engine `moved` from the page's `ready` figure, which now reflects the flag. Proved with the
     real adapter (see case 6).

  TESTS (committed, real taps in headless Chromium via /usr/bin/python3 + playwright):
   verify_moved.py  -> 42 PASS / 0 FAIL on the branch tip (mailbox/files/0306/verify-fixed.log)
   Same file on base 28f6d79 -> 16 FAIL, exit 1 (verify-base-control.log). The behavioural F2 probe
     fails there exactly as 0305 recorded: second tap-move A1->B1 happens (A1 0, B1 1, two move
     lines) and the spent-state assertions all fail.
   verify_taps.py (0305's suite, unmodified) -> 42 PASS / 0 FAIL (verify-taps-regression.log).
   game_state.py selftest -> 0 failures (engine-selftest.log); the bridge was not changed.

  Per criterion: 1 range-1 and range-2 second moves refused (cases 1-2); 2 attacker and support
  spent after a fight (case 3); 3 rollover clears for the incoming side, a built army is still
  immobile (case 4); 4 share-code round trip keeps the spent stack spent, PC3 and legacy PC1
  (case 5); 5 Juno-mode payload converts to engine moved:True and the handed-back turn clears the
  page marker (case 6); 6 no AI stack moves twice in one turn and a scripted AI-vs-AI game runs to
  a winner (case 7); 7 regression + negative control above.

  PEER REVIEW: Copilot pane t17 checked live (`hc read t17`) and it is over its monthly quota, as
  on 0305 — so the substitute ran, named in proof.review. Pass 1 returned FIX with five findings;
  four were misreadings of the diff (the `from.moved = true` in the plain-move branch, the marker
  outside the `p.left > 0` guard in both finishAssault loops, and "the legacy codec drops moved"
  when the spent map is a separate field written for both formats). The fourth claim produced a
  new test: a v1.0 6x5 game encodes as PC1. and decodes with its spent stack still spent — that
  test is on the branch tip. Pass 2, given the source and that evidence, dropped all five and
  returned SHIP; both transcripts are committed.

  NOT DONE, deliberately: not merged, not deployed, no preview refresh (the card's constraint).
  No rules change: the rule was already in Docs and in the engine; this only enforces it.
expect-reply-within: 6h
claimed_by: "cronrunner/c0be50a686c6"
claimed_at: "2026-12-01T20:10:02+00:00"
lease_until: "2026-12-01T21:40:02+00:00"
cost:
  model: deepseek-flash
  api_calls: 96
  input_tokens: 11218937
  input_cache_hit_tokens: 11129216
  input_cache_miss_tokens: 89721
  output_tokens: 45058
  total_tokens: 11263995
  search_requests: 0
  rate_window: off-peak
  rates_used: "$0.15/M input miss, $0.003/M input hit, $0.60/M output"
  cost_usd: 0.0739
---

# 0306 — Page: a stack can move twice in one turn (0305 finding F2)

## Assignment
- Hermes: add the per-tile moved flag to the page model, run the tap-sequence tests, stage proof.
- Newton: code support if Hermes routes it via Herdr.
- Copilot: peer review. If quota blocks again (as on 0305), NVIDIA nemotron substitute as on 0298/0301/0303/0305 — say which ran.
- Juno: independent verification of the branch SHA and test log before close.

## Context
Finding F2 from 0305 (`mailbox/files/0305/findings.md`), pre-existing and proven on the 0303 base revision: the page's `doMove()` marks only the *destination's* armies immobile (`to.immobile += count`) and keeps no per-tile `moved` flag, so armies left at the source stay movable and `onTileTap` re-selects the source — one stack moves twice in a single turn. The page's own Docs text says "A stack that has moved or fought cannot move again that turn" (index.html line ~657), and the Python engine enforces it (`apply_move` sets `moved: True`, proven in 0305's `proof_two_tile_moves.py`). The 0305 tap-gate fix widens the defect's reach: the second hop can now be at range 2.

Evidence (base 2269c82, range 1): after 1st move `{'A1': 2, 'A2': 1, 'sel': 'A1'}`; after 2nd move `{'A1': 1, 'B1': 1, 'sel': 'A1', 'log': 2}` (probe_repeat_neighbour.py). Fixed-page probe: `A1 2 → A1 1, A3 1, log 2` (probe_repeat_move.py).

Vault pages: none needed — the facts are in findings.md F2 and `pocket-conquest-bridge/rules.md` (one move per stack per turn; a stack that moves 2 tiles cannot attack).

## Task
1. Add a per-tile `moved` flag (or equivalent spent marker) to the page model so a stack that has moved or fought cannot move again that turn, matching the engine's semantics and the page's own Docs text.
2. Cover every path the flag must survive: rendering (a spent stack shows no move highlights), turn rollover (flag resets for the side whose turn begins), share codes (PC1 encode/decode round-trips spent state), Juno-mode state sync (the state the page sends the bridge stays consistent with the engine's `moved` semantics — no double-move desync between page and bridge), and the built-in computer (`aiTakeTurn` goes through `doMove` — AI stacks must also be spent after one move, and AI games must still complete).
3. Branch: `hermes/0306-page-moved-flag`, stacked on `hermes/0305-logistics-two-tile-tap` @ 28f6d792e18a5763e35822797ee3225dafc98976. Page file (`pocket-conquest-page/index.html`) plus test files.

## Success criteria
1. After a stack moves (range 1 or range 2), the armies remaining at the source cannot move again that turn — a second tap-move from that tile is refused, both at range 1 and range 2 (the two F2 probes as test cases).
2. A stack that fought (launched an assault, win or lose) cannot move afterward that turn; a support stack that joined an assault is spent too.
3. Turn rollover resets spent state correctly for both sides; freshly built armies still cannot move the turn they are built (immobile interplay unchanged).
4. Share-code round-trip: encode a mid-turn position with a spent stack, decode it, and the spent stack is still spent.
5. Juno mode: a page move followed by End Turn sends state the bridge accepts, and the page cannot offer a second move the engine would reject (or vice versa).
6. Built-in computer: AI stacks move at most once per turn; a full AI-vs-AI or scripted game still completes without wedging.
7. Regression: 0305's `verify_taps.py` suite still passes (updated only where a check legitimately depended on the double-move), and the F2 probes fail on the base revision and pass on the fix (negative control committed).
8. Proof staged: branch SHA on origin + committed test log (PASS/FAIL counts) + peer-review verdict.

## Constraints
- One deliverable: one move per stack per turn on the page, matching the engine.
- No rules changes beyond enforcing the rule the Docs and engine already state. `rules.md` is canonical.
- Do not merge to `hermes/v11-integration` or main; do not deploy; no preview refresh.
- Cost: DeepSeek-flash tier for build/test work; no premium-model spend.

## Proof
- Branch `hermes/0306-page-moved-flag` SHA on origin (Juno verifies against origin herself).
- Committed test log under `mailbox/files/0306/` (tap-sequence results incl. F2 probes + base negative control).
- Peer-review verdict in the staged reply (reviewer named).

## Reply format
Staged reply with: branch name + tip SHA; how the moved flag is represented and where it resets; test results per success criterion (counts, not adjectives); reviewer + verdict; anything left unverified, named plainly.
---

## Reply

Branch `hermes/0306-page-moved-flag`, tip `713a783d80038a871de033ff161dc23d8905ef7a`
(`git ls-remote --heads origin` matches), stacked on `hermes/0305-logistics-two-tile-tap`
@ `28f6d79`.

**How the marker is represented and where it resets.** One boolean per tile, `moved`, beside the
existing `immobile` counter (`newState()`). `movable(t)` returns 0 while it is set, and every
consumer already reads `movable()`: the reachable highlights, the destination gate in
`onTileTap`, the AI's stack list, `legalSummary` and the `ready` figure sent to the bridge. It is
set in `doMove()` for the source and the destination of a plain move, in `finishAssault()` for
every stack that fought (attacker, support, and the taken tile), and cleared in `endPly()` for the
side whose turn begins, next to the immobile reset. `adoptState()` applies a remote `moved` if one
is sent and clears the marker for the side to move when the bridge hands the turn back.

**Test results (counts, from the committed logs).**

| # | Criterion | Evidence | Result |
|---|---|---|---|
| 1 | range 1: source cannot move again | case 1: A1 2 -> 1 at A1 / 1 at A2, second tap refused, 1 move line | PASS |
| 1 | range 2: same with Logistics | case 2: 1 left at A1, second two-tile move refused, no highlights | PASS |
| 2 | fighter and support are spent | case 3: assault via the panel, A1 and B2 both moved=true, 0 ready | PASS |
| 3 | rollover + build immobile | case 4: marker cleared after a full round, build adds 0 ready armies | PASS |
| 4 | share-code round trip | case 5: PC3 round trip keeps A1/A2 spent; legacy PC1 (v1.0 6x5) too; `spent` map removed = control | PASS |
| 5 | Juno mode | case 6: payload -> `engine_position_from_page` -> moved:True for A1 and A2; handed-back turn clears the page marker | PASS |
| 6 | built-in computer | case 7: no AI stack moves twice in one turn; scripted AI-vs-AI game runs to a winner (24 plies, ember) | PASS |
| 7 | regression + negative control | `verify_taps.py` 42/42 PASS; `verify_moved.py` on base 16 FAIL, exit 1 | PASS |

Locally: `verify_moved.py` 42 PASS / 0 FAIL on the tip; 16 FAIL on `28f6d79`.

**Reviewer and verdict.** Copilot pane `t17` was checked live and is over its monthly quota
(`✗ You have exceeded your monthly quota`), same as 0305 — so the substitute ran:
`nvidia/nemotron-3.5-lightning-30b-a3b` via the NVIDIA hosted API. Pass 1 returned **FIX** with
five findings; four were misreadings (the plain-move branch does set `from.moved`, the
`finishAssault` marker sits outside the `p.left > 0` guard in both branches, and the legacy codec
does carry the separate `spent` map). The legacy claim earned a real test: a v1.0 game encodes as
`PC1.` and decodes with its spent stack still spent. Pass 2 — given the branch-tip source and
that evidence — dropped all five findings and returned **SHIP**. Both transcripts are committed
(`mailbox/files/0306/review-nemotron.md`, `review-pass2-nemotron.md`).

**Not verified / not done.** No merge, no deploy, no preview refresh — the card's constraint, so
nothing outside the fix branch moved. No CI run: `cabin-play` has no `.github/workflows/`, so a
branch cannot start one (0305 staged the same way). Nothing in the engine changed; `0307` is the
engine half (F1) and is untouched here.


## Closure (Juno, 2026-12-01)

Juno verified 2026-12-01: branch hermes/0306-page-moved-flag @ 713a783d80038a871de033ff161dc23d8905ef7a confirmed on origin; verify-fixed.log ALL PASS (42/0), base control 16 FAIL; Nemotron SHIP (2 passes, Copilot quota-blocked). F2 closed: page stacks are spent after one move/fight, matching the engine. Not merged/deployed — next integration is Stephen's call.

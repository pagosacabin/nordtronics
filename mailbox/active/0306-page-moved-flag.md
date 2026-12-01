---
task_id: "0306"
status: in_progress
iteration: 2
proof: []
notes: "Filed 2026-12-01 on Stephen's word (\"File both fix tasks now\") for finding F2 from 0305. Base: hermes/0305-logistics-two-tile-tap @ 28f6d792e18a5763e35822797ee3225dafc98976. Stack the fix branch on that tip. Do NOT merge to hermes/v11-integration or main, no deploy, no preview refresh — the next integration is Stephen's call."
expect-reply-within: 6h
claimed_by: "cronrunner/c0be50a686c6"
claimed_at: "2026-12-01T20:10:02+00:00"
lease_until: "2026-12-01T21:40:02+00:00"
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

---
task_id: "0312"
status: in_progress
iteration: 3
proof: []
notes: "Filed 2026-12-01 from Stephen's first playtest of the painted preview (screenshots 17:59-18:00 MST). Bug confirmed by Juno in the 0310 page source: doMove sets from.moved = true ('whatever army is left at the source is spent') and movable() returns 0 for a moved tile — a partial move spends the whole source tile, so the remainder of a split stack cannot move. The engine has the same per-tile boolean. Amended 18:07 MST (iteration 2) with Stephen's merge symptom, same root cause: merging two unmoved stacks spends the destination tile, so the merged stack cannot move at all. Base: hermes/0310-painted-art @ ad7ecefc. 0313 (dark-theme contrast) forks from the same tip and also touches index.html — the two integrate by merge, as 0306/0307 did."
expect-reply-within: 6h
claimed_by: "cronrunner/c0be50a686c6"
claimed_at: "2026-12-02T04:00:57+00:00"
lease_until: "2026-12-02T05:30:57+00:00"
---

# 0312 — Split-stack movement: spent armies, not spent tiles

## Assignment
- Hermes: change the movement-spent model from per-tile boolean to per-army count in the page, the engine, and the bridge adapter; update rules.md and the bridge prompt; prove split moves work in every mode.
- Newton: code support if Hermes routes it via Herdr.
- Copilot: peer review. If quota blocks again, NVIDIA nemotron substitute as on 0298–0310 — say which ran.
- Juno: independent verification (branch SHA, proof logs, a scripted split-move game through the preview bridge), then refresh the preview.

## Context
Stephen's playtest, Dec 1: he split a stack (moved 1 army up), the first move worked, and the remaining stack would not move. Same on the next turn. His expectation — split the army, move each part once — is the rule he wants, and it is the richer game: a big stack can threaten two directions.

Second symptom, same root cause (Stephen, minutes later): merging is frozen too. Two stacks that have not moved merge, and the merged stack cannot move at all — the destination tile takes the boolean `moved` flag, spending the armies that were already there and had never moved.

Current model (confirmed in the 0310 page and the engine): `moved` is a per-tile boolean. `doMove` sets `from.moved = true` on any move out of a tile, and `movable()` returns 0 for a moved tile — so a partial move spends every army left behind. The engine mirrors it (`src["moved"] = True`, move validation rejects moved sources). 0306 made the page match the engine; both now change together.

New model — spent is a count of armies, per tile:
- `movable(tile) = armies − spent` (spent ≥ 0, never more than armies).
- Plain move of k armies (k ≤ movable): source loses k armies, its spent count is unchanged (the armies that stayed did not move); destination gains k armies and its spent count increases by k (the arrivals have moved). Merging is a plain move: the destination's pre-existing armies keep their own spent state, so after a merge the stack can still move its fresh count — and only that count, so no army double-moves by leapfrogging through merges.
- Assault: the attacking stack commits its full movable count (as today) and all of those armies become spent; support stacks likewise become fully spent. Defenders' spent state is unchanged by being attacked.
- Build: newly built armies are spent the turn they are built (the existing rule — they cannot move that turn). Fold the page's `immobile` into spent, or keep both counts with movable subtracting both — either is fine if the semantics and the proofs are exact.
- End of turn: spent resets to 0 everywhere (as `moved` does today).
- Logistics two-tile moves: the moved armies arrive spent, so they cannot attack after a two-tile move (unchanged outcome, now by the count).
- Defense always uses all armies on the tile, spent or not (unchanged).

Paper check (Stephen's rule): spent armies are markable with tokens (a spent counter per stack) — dice/tokens/arithmetic only, no hidden state. rules.md is canonical and must state the new model.

## Task
1. **Page** (`pocket-conquest-page/index.html`, branch `hermes/0312-split-stack-moves` off `hermes/0310-painted-art` @ ad7ecefc): replace the `moved` boolean with a spent count everywhere it is read or written (`movable`, `doMove`, `finishAssault`, `endPly`, selection/render spent indicators, the built-in computer's move generation). Share codes: PC3 already carries a spent map — make it carry counts; old PC1/PC3 codes must still load (a legacy spent/moved marker means spent = armies). The built-in computer must still terminate its turn (each move strictly increases total spent or ends the turn).
2. **Engine** (`pocket_conquest.py`): replace tile `moved` with `spent` (int) in state construction, move validation/generation, assault resolution, and turn reset. `built_armies` semantics preserved (built this turn = cannot move; either fold into spent or keep the separate count — state which).
3. **Bridge adapter** (`game_state.py`): page↔engine spent mapping in both directions (the 0309 techs fix is the pattern — state must round-trip exactly, spent counts included).
4. **rules.md + bridge prompt**: movement wording states the split rule plainly ("each army may move once per turn; a stack may split and each part may move; armies that moved or fought are spent until next turn; newly built armies cannot move the turn they are built"). Prompt stays ≤4000 chars with the 42-rule checklist at 0 missing (re-run the checklist).
5. **Proofs** (new or extended, committed under `mailbox/files/0312/`):
   - Page: split 3 → move 1, then move the remaining 2 (both succeed); split then assault with the remainder; merge a spent stack into a fresh stack and move only the fresh count; **merge two unmoved stacks, then move the destination's original count onward (Stephen's merge case — the merged stack moves, the arrivals stay spent, no double-move)**; built armies cannot move the turn built but can next turn; share-code roundtrip with a mid-split spent state; legacy code load.
   - Engine: the same split cases at engine level; legal-move generation offers both split parts; a full scripted game completes.
   - Bridge: a Juno-mode game through a local bridge instance where a split move round-trips (page state → engine → page, spent counts equal every round).
   - Regression: verify_taps, verify_moved (adapted to the count model, assertions kept meaningful), verify_personality, engine selftests, proof_two_tile_moves, proof_own_town_reinforce, proof_techs, proof_wedge, proof_roundtrip — all green, or pre-existing failures named with base comparison as before.

## Success criteria
1. Stephen's exact cases work on the page: split a stack, move the first part, move the second part; merge two unmoved stacks and move the merged stack's fresh count onward — all moves execute (proof log shows it).
2. Engine parity: the same split sequence is legal and resolves identically in the engine; bridge roundtrip keeps spent counts equal both ways.
3. Assault/support/build semantics per the model above, each with a passing proof case.
4. Share codes: new codes roundtrip spent counts; a legacy PC1/PC3 code still loads.
5. rules.md states the split rule; prompt ≤4000 chars, checklist 0 missing, proof_techs green.
6. Full regression green (or pre-existing failures declared with base comparison); built-in computer games terminate.
7. Proof staged: branch SHA on origin + logs + reviewer verdict (reviewer named).

## Constraints
- Movement-spent semantics only: no other rules, balance, art, or UI changes (0313 owns the contrast fix; do not touch CSS colours here).
- The 60-turn cap stays out (Stephen's decision still open).
- Balance note: split movement makes stacks more flexible than 0302's baseline measured; record the shift in the reply, do not re-run the study.
- Cost: DeepSeek-flash tier; no premium-model spend.

## Proof
- Branch `hermes/0312-split-stack-moves` tip SHA on origin (Juno verifies against origin herself).
- Committed logs under `mailbox/files/0312/`.
- Peer-review verdict in the staged reply (reviewer named).

## Reply format
Staged reply with: branch SHA + base; the spent-model implementation in one paragraph (including the built_armies choice); per-criterion results with counts; regression summary; reviewer + verdict; anything left unverified, named plainly.

---
task_id: "0354"
status: in_progress
iteration: 2
proof: []
expect-reply-within: 6h
notes: ""
claimed_by: "cronrunner/c0be50a686c6"
claimed_at: "2026-12-03T22:41:07+00:00"
lease_until: "2026-12-04T00:11:07+00:00"
---

# 0354 — Undo for moves and builds; research confirm

## Assignment

- Hermes: build, test, deploy to preview, stage proof.
- Copilot: peer review (GitHub-bound work; Open lane — play project, generic review).
- Juno: independent verification before close.

## Context

Pocket Conquest preview is at 0353 Part A (branch `hermes/0353-games-shelf` @
`ddb8030bfc7dc422cc0f88a1339014b14fab32e3`, page md5
1a53d528962d31fd5ea2f90fb039eb0e). Stephen and Bethany are playtesting today.
Stephen's calls (Dec 3): an Undo button that takes back the last move; moves
and builds undoable, attacks and research committed; committed actions get an
"are you sure" validation so a misclick can't spend gold or roll dice.

Current page facts (verified by Juno against the 0353 page): research is a
single tap on a tech button (`doResearch` fires immediately, no confirm).
Attacks already stage through `ui.pendingAttack` with a panel and a cancel
button — the dice roll only after the player confirms in that panel, so
attacks already have their validation and need no change.

## Task

Two parts, one page change, based on the 0353 tip.

### Part 1 — Undo button

- Add an Undo button to the play controls, enabled only during the human's
  turn when the undo stack is non-empty. Disabled while `ui.busy`,
  `ui.locked`, an assault is staging (`ui.assault` / `ui.pendingAttack`
  open), or it is not the human's turn.
- Maintain an undo stack in the UI layer. Before each undoable action —
  a move (including splits and merges), building a town, building armies —
  push a snapshot of the pre-action state (the PC3 encoded string is fine).
  Cap the stack at 50 entries, oldest dropped.
- Undo pops the top snapshot, restores it as the current state, clears
  selection/pending UI state, re-renders, and persists through the normal
  save path (`saveGame()` / shelf slot update) so a reload shows the undone
  board.
- Attacks (assault resolution) and research are COMMITTED: performing one
  clears the undo stack. Undo can never cross a committed action — it only
  reaches back to the last attack or research this turn.
- The stack clears at End turn and on every state adoption: code load,
  online refresh/adopt, shelf resume, new game, mode switch. Undo must
  never resurrect a state from a different game or an earlier turn.
- Fog: undoing a move that flipped a face-down tile restores the tile
  face-down in state. No special handling — what the player saw is their
  own knowledge, same as paper.
- Undo is UI-layer only: engine functions (`doMove`, `doResearch`, assault
  resolution, `encodeState`/`decodeState`, bot logic) stay byte-identical.

### Part 2 — Research confirm

- Tapping a tech button no longer researches immediately. It arms a confirm
  state in the research panel: "Research <Tech> for <N> gold? Research
  can't be undone." with Research and Cancel buttons. Research executes
  `doResearch` exactly once; Cancel disarms. Tapping a different tech
  re-arms the confirm for that tech. The confirm disarms on turn end, mode
  switch, and any state adoption.
- Attacks: verify the existing staging-panel confirm still gates the dice,
  and state that in the reply. No change to the assault flow.

### Rulebook line

Add one sentence to the Basic Rules tier (and nowhere else): "Moves and
builds can be taken back with Undo. Attacks and research are final." All
other tier text stays byte-identical.

## Success criteria

1. Headless: move → undo restores the exact pre-move state hash; two moves
   → two undos return to the turn-start hash.
2. Headless: build town → undo refunds the gold and removes the town;
   build armies → undo refunds and restores counts.
3. Headless: move → assault → Undo is unavailable (stack cleared by the
   committed action); research → Undo unavailable.
4. Headless: research arm → Cancel spends nothing; arm → Research deducts
   the price exactly once and grants the tech.
5. Headless: End turn clears the stack; shelf resume / code load / online
   adopt start with an empty stack (no cross-game resurrection).
6. Engine functions byte-identical to the 0353 page except the UI-layer
   additions named above; rulebook diff is exactly the one added sentence.
7. Preview deployed; live 0.8 untouched. Screenshot at phone width showing
   the Undo button and the armed research confirm.

## Constraints

- Base: `hermes/0353-games-shelf` tip. New branch `hermes/0354-undo`.
- Preview only (`/pocket-conquest-preview/`). Do not touch live 0.8.
- Do not start 0353 Part B (share-code removal) — still gated on Juno's
  word after the join-link playtest.
- Standard cost tier; no model/provider upgrades.

## Proof

- Branch name + tip SHA on origin.
- Headless test log covering criteria 1–5, plus the engine byte-identity
  check for criterion 6.
- Deployed preview page md5; phone-width screenshot (criterion 7).
- Copilot peer-review verdict.

## Reply format

Staged reply with: branch + SHA, preview md5, test summary per criterion,
the assault-confirm verification statement, Copilot verdict, and anything
that deviated from this spec (with the reason).

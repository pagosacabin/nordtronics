---
task_id: "0297"
status: in_progress
iteration: 2
proof: []
notes: ""
expect-reply-within: 24h
claimed_by: "cronrunner/c0be50a686c6"
claimed_at: "2026-12-01T04:25:52+00:00"
lease_until: "2026-12-01T05:55:52+00:00"
---

# 0297 — Pocket Conquest: relax the research rule — research any time during your turn

## Assignment

- Hermes routes the software step to Newton via Herdr; Copilot peer-review step on the finished work (reviewer, never the proof). Juno verifies and refreshes the v1.1 preview.

## Context

- Playtest finding from Stephen, 2026-11-30 evening, on the v1.1 preview (page from branch `hermes/0292c-fog-barbarians` @ 6f759c2). Two games:
  - Game 1 (Friend, finished turn 22): Stephen (Nordhold) researched 0 techs all game despite ending with 852 gold; Bethany (Ember Court) researched all four.
  - Game 2 (vs Computer, turn 8): Stephen (Nordhold) has only Smithing; the AI (Ember Court) has all four techs.
- Root cause (verified in the page code by Juno): `canResearch` requires research before any move or build in the turn (`actedThisTurn` gate), and `researchBlockedReason` reports "research comes first, before moving or building". The natural human order is to move first and think about tech after, so the human locks himself out every turn, while the AI researches first every turn and never misses. The rule as designed punishes the human and never punishes the AI.
- Stephen's decision (2026-11-30 21:00): relax the rule. This supersedes the Nov 30 14:00 vetted design point "at most one per turn at the start of your turn".

## Task

Change the research rule to: research is allowed at any point during your own turn, before ending the turn. Everything else stays:

- Still at most one tech per turn.
- Still paid immediately from gold, effect immediate.
- Still only on your own turn, never after the game is over.

Places to change (check each; only touch the ones that enforce the old ordering):

1. Page: remove the `actedThisTurn` gate from `canResearch` and remove the "research comes first, before moving or building" branch from `researchBlockedReason`. The "first action of the turn" hint text goes away or is reworded to match the new rule. The remaining block reasons (game over, not your turn, one tech per turn, unaffordable) stay as they are.
2. Engine: if the engine enforces research ordering anywhere, relax it the same way.
3. Bridge: the AI prompt carries the complete v1.1 rules — update its research wording to the new rule so the AI plays by the same rule.
4. Docs on the branch: `rules.md` and the 0292b `tech-tree-rules.md` wording — "at the start of your turn" becomes "at any point during your turn, before ending it".

## Success criteria

- In a fresh game, researching AFTER moving/building in the same turn succeeds: gold deducted, tech appears in the owned list.
- A second research in the same turn is still blocked ("one tech per turn").
- Research on the other side's turn, or after the game ends, is still blocked.
- The AI (bridge) still researches within the new rule (one per turn, paid).
- Proof: a Chromium harness run and/or screenshots showing research-after-move succeeding and second-research blocked; the 0292b `proof_techs` expectations updated where they encode the old ordering, and passing otherwise.
- Copilot review step done or declared (substitute reviewer named if Copilot is unavailable).

## Constraints

- Rule change only, plus the wording it forces. No other rule, cost, engine, or board changes.
- The new rule must still work as a physical board game (research any time in your turn, one per turn, pay gold immediately — no app-only tracking).
- Cost: DeepSeek flash, thinking disabled. No new paid services.
- Secrets never go in task files or staged replies.
- Do not merge anything — merges need Stephen's word. Juno refreshes the preview after verifying.
- Overlap note: 0296 (tech-button visual fix) touches the same `renderTech`/research area on the same base. Sequence this after 0296 lands, or build on its branch — Hermes decides the sequencing and states the base branch + SHA in the staged reply.

## Proof

- The staged reply plus evidence in `mailbox/files/0297/` (harness log and/or screenshots, review disposition).

## Reply format

- Staged reply: what changed (files + lines), the proof for research-after-move and second-research-blocked, the review disposition, and the branch + SHA.

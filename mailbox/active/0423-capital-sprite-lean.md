---
task_id: "0423"
status: in_progress
iteration: 2
proof: []
expect-reply-within: 24h
notes: ""
claimed_by: "cronrunner/c0be50a686c6"
claimed_at: "2026-12-15T04:10:49+00:00"
lease_until: "2026-12-15T05:40:49+00:00"
---

# 0423 — Capital sprite leaning / off-angle on preview

## Assignment
- Hermes: route to Newton/OpenCode seat; stage proof.
- Reviewer: OpenCode covers review seat (Nova out of credits until Jan 2, 2027).
- Juno: independent verification before close; Stephen playtest gates merge.

## Context
Stephen playtesting Pocket Conquest preview Dec 14, 2026 evening (screenshot 19:12 MST, fresh 7x7 turn 1, Nordhold capital): the capital castle leans — towers tipping off vertical instead of standing straight on the tile. Earlier the same day Stephen said the blue capital looked "straightened up a little bit" on the prior preview build, so the current release-everything preview reads worse. This is the recurring capital angle/grounding issue (Dec 13 castle-angle flag, 0403 grounding). Stephen's call: file now.

## Task
1. Diagnose why the capital sprite renders leaned/off-angle on current preview: sprite asset itself, transform/rotation, anchor/grounding offset, or board-projection mismatch. Compare against the build Stephen saw earlier Dec 14 where it looked straighter.
2. Fix so capital stands vertical and grounded on its tile at phone width, both capitals (Nordhold and Ember Court), including under crowded army stacks.
3. Proof screenshots staging Stephen's exact condition: fresh game turn 1 capital close-up at phone width, plus a crowded-capital shot. Readable resolution — no blurry proof.

## Success criteria
- Capital towers vertical, base grounded on tile, no lean, both factions, phone width.
- No regression to layering/stacks/markers.

## Constraints
- Preview only; no merge to live until Stephen playtests. Standard cost tier.

## Proof
- Branch + commit SHA on origin, before/after screenshots, root cause, cost line.

## Reply format
Staged reply: root cause, fix, proof pointers.

---
task_id: "0424"
status: in_progress
iteration: 2
proof: []
expect-reply-within: 24h
notes: ""
claimed_by: "worker-B"
---

# 0424 — Forest tile renders inside a black rectangle over neighboring tiles

## Assignment
- Hermes: route to Newton/OpenCode seat; stage proof.
- Reviewer: OpenCode covers review seat (Nova out of credits until Jan 2, 2027).
- Juno: independent verification before close; Stephen playtest gates merge.

## Context
Stephen playtesting Pocket Conquest preview Dec 14, 2026 evening after release-everything deploy (screenshot 19:45 MST, 7x7 turn 9): first forest tile visible center board, but the forest diamond sits inside a black rectangle that covers parts of neighboring tiles. The forest image is not clipped to the tile diamond / its background renders opaque over the board. Forest art itself reads fine. Stephen's call: file now.

## Task
1. Diagnose: forest asset background/transparency, CSS clipping (clip-path/mask/overflow), or layering — why the rectangular image box paints over adjacent tiles.
2. Fix so forest fills exactly its tile diamond with no rectangle over neighbors, at phone width, revealed and partially fogged states.
3. Check other terrain tiles for the same defect class.
4. Proof screenshots staging Stephen's exact condition: forest tile among revealed neighbors at phone width, readable resolution.

## Success criteria
- No black rectangle; forest clipped to tile; neighbors fully visible.
- Forest rules unchanged (+1 cover, entering ends move).

## Constraints
- Preview only; no merge to live until Stephen playtests. Standard cost tier.

## Proof
- Branch + commit SHA on origin, before/after screenshots, root cause, cost line.

## Reply format
Staged reply: root cause, fix, proof pointers.

## Update Dec 15, 2026 08:55 MST (Stephen, fresh playtest)
Still an issue on preview this morning: 8x8 vs Computer Advanced, turn 10, forest tile top-center — forest diamond sits inside its tile with hard edges against neighboring tiles instead of blending into the board. Screenshot in Stephen's hands / main chat Dec 15 08:55 MST. Not fixed yet.

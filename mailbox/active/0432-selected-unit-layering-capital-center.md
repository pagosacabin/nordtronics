---
task_id: "0432"
status: in_progress
iteration: 2
proof: []
expect-reply-within: 24h
notes: ""
claimed_by: "worker-B"
---

# 0432 — Selected unit renders in front of buildings; capital centered on its tile

## Assignment
- Hermes: route to Newton/OpenCode seat; stage proof.
- Reviewer: OpenCode covers review seat.
- Juno: verification; Stephen playtest gates close.

## Context
Stephen playtest Dec 15, 2026 14:37 MST (8x8 Advanced turn 4 screenshot): selected unit hidden behind capital castle sprite; capital skewed right of its tile, spilling over neighbors. Stephen's rule: selected unit in front of capital/town buildings; unselected in background is fine. Capital should sit on top of its tile. Cohesion rule (Stephen Dec 15): art must be cohesive with neighbouring tiles, checked in proof screenshots. Related: 0403 layering/grounding, 0423 capital lean fix staged.

## Task
1. Layering: selected unit (and its marker) renders in front of capital/town/building sprites; unselected units keep current background layering.
2. Capital grounding: center capital sprite on its tile diamond; no skew/spill over neighbors beyond intended overhang.
3. Check towns/other buildings for same offset class.
4. Proof screenshots staging Stephen's exact condition: selected unit adjacent/on capital tile at phone width, readable resolution; capital among revealed neighbors.

## Success criteria
- Selected unit fully visible in front of buildings; capital centered/grounded; cohesion holds.

## Constraints
- Preview only; no live merge until Stephen playtests. Standard cost tier.

## Proof
- Branch + SHA, before/after screenshots, cost line.

## Reply format
Staged reply: root causes, fix, proof pointers.

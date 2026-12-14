---
task_id: "0422"
status: in_progress
iteration: 2
proof: []
expect-reply-within: 24h
notes: ""
claimed_by: "worker-B"
---

# 0422 — Research panel: description line must follow the selected tech

## Assignment
- Hermes: route to Newton/OpenCode seat; stage proof.
- Reviewer: OpenCode covers review seat (Nova out of credits until Jan 2, 2027).
- Juno: independent verification before close; Stephen playtest gates merge.

## Context
Stephen playtesting Pocket Conquest preview Dec 14, 2026 (screenshot 15:03 MST): in the Research panel he tapped Smithing — confirm box correctly reads "Research Smithing for 10 gold?" — but the description line above it still shows the Cartography one-liner ("Cartography — reveal the foe capital and all fixed terrain."). Selecting any tech leaves the description stuck on Cartography. Stephen's call: file now.

## Task
1. Fix the Research panel so the description line always shows the currently selected tech's one-liner (Smithing selected -> Smithing description, Banking -> Banking, Fortification -> Fortification, Cartography -> Cartography).
2. Verify every researchable tech's one-liner exists and renders; no tech may fall back to another tech's text.
3. Proof screenshots on phone width staging the exact condition: Smithing selected with Smithing description visible, plus one other tech selected. Readable resolution.

## Success criteria
- Tapping each available tech updates the description line to that tech's own one-liner before confirming; confirm box unchanged.
- No regression to research purchase flow.

## Constraints
- Preview branch only; no merge until Stephen playtests. Standard cost tier.

## Proof
- Branch + commit SHA on origin, screenshots, test results, cost line.

## Reply format
Staged reply: root cause, fix, proof pointers.

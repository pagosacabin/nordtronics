---
task_id: "0433"
status: in_progress
iteration: 2
proof: []
expect-reply-within: 24h
notes: ""
claimed_by: "cronrunner/c0be50a686c6"
claimed_at: "2026-12-15T23:10:59+00:00"
lease_until: "2026-12-16T00:40:59+00:00"
---

# 0433 — Split-attack locks the remainder stack (only attackers should be spent)

## Assignment
- Hermes: route to Newton/OpenCode seat; stage proof.
- Reviewer: OpenCode covers review seat.
- Juno: verification; Stephen playtest gates close.

## Context
Stephen playtest Dec 15, 2026 15:41 MST: split attack from a 20-stack sending 6 — the 6 go, but the remaining 14 are marked unable to move, though they were never involved in the attack. Stephen's rule: only the attacking portion is spent; the remainder keeps its move and can split-move elsewhere same turn.

## Task
1. Reproduce: stack 20, split-attack 6, remainder 14 cannot move/split.
2. Fix moved/spent tracking to the attacking portion only; remainder retains full move options (including further splits, each spent portion tracked separately).
3. Check split-move (non-attack) for same defect class; check bot uses same rule (fog/fairness parity).
4. Regression tests for split-attack remainder + chained splits.

## Success criteria
- Remainder moves after split-attack; attackers spent; tests green.

## Constraints
- Preview only; no live merge until Stephen playtests. Standard cost tier.

## Proof
- Branch + SHA, test output, before/after evidence, cost line.

## Reply format
Staged reply: root cause, fix, proof pointers.

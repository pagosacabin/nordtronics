---
task_id: "0426"
status: in_progress
iteration: 2
proof: []
expect-reply-within: 24h
notes: ""
claimed_by: "worker-B"
---

# 0426 — Pin interactive Hermes to the token-slice roster

## Assignment
- Hermes: implement pin, verify, stage proof.
- Reviewer: OpenCode covers review seat (config).
- Juno: independent verification before close.

## Context
Stephen Dec 15, 2026: pin interactive to the roster. 0416 audit: interactive on blind openrouter/free flips to paid DeepSeek on 20 req/min limit / stream stalls (58/30/1 calls Dec 12-14); worker-B token-slice roster does not flip. 0421 hard-blocked paid OpenRouter fallback; $9.8078 of $10 deposit remains and must never be spent.

## Task
1. Pin interactive Hermes primary to the token-slice roster (same roster worker-B runs), free models in known order.
2. DeepSeek direct fallback only at the 1,000/day free ceiling or genuine free-lane failure — never paid OpenRouter (0421 block stays).
3. Verify: show interactive config, run a burst that would previously flip, show no paid call and no DeepSeek fallback before ceiling; report OpenRouter balance before/after.

## Success criteria
- Interactive serving from roster; burst test clean; balance unchanged.

## Constraints
- Keep DeepSeek (Stephen Dec 14). Secrets never in task/staged. Standard cost tier.

## Proof
- Config diff, burst-test evidence, balance readings, cost line.

## Reply format
Staged reply: what changed where, verification.

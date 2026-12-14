---
task_id: "0421"
status: in_progress
iteration: 2
proof: []
expect-reply-within: 6h
notes: ""
claimed_by: "worker-B"
---

# 0421 — Hard-block paid OpenRouter fallback; protect the $10 deposit

## Assignment
- Hermes: implement block, verify, stage proof.
- Nova: peer review not applicable (config); OpenCode covers reviewer seat.
- Juno: independent verification before close.

## Context
0416 audit found $0.1611 of Stephen's $10 OpenRouter deposit spent ($9.8389 left) via cronrunner paid fallback (crew-vault-librarian NVIDIA 404 -> openrouter/deepseek/deepseek-v4.1-flash) plus unattributed paid-lane calls. Stephen Dec 14, 2026: hard-block paid fallback now. The $10 deposit exists to hold the 1,000 free requests/day tier and must never be spent.

## Task
1. Remove/disable every paid fallback reachable with the OpenRouter key: cronrunner, worker-B, interactive, auxiliary/compression lanes. Free models only; on free-lane failure, fail or queue — never bill.
2. Put worker-B model_router ceiling actually in the request path (0416 finding) or declare why not.
3. Verify: trigger or simulate a free-lane failure and show no paid call fires; report OpenRouter balance before/after.
4. Identify the ~$0.066 unattributed paid calls if possible.

## Success criteria
- No config path from any seat to a paid OpenRouter model; verification evidence staged; balance unchanged across the test.

## Constraints
- DeepSeek direct (non-OpenRouter) fallback stays — Stephen keeps DeepSeek. Only OpenRouter paid models are blocked.
- Secrets never in task/staged files. Standard cost tier.

## Proof
- Config diffs, failure-test evidence, balance readings, cost line.

## Reply format
Staged reply: what was blocked where, verification, unattributed-spend finding.

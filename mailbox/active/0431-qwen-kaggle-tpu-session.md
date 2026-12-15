---
task_id: "0431"
status: in_progress
iteration: 2
proof: []
expect-reply-within: 24h
notes: ""
claimed_by: "worker-B"
---

# 0431 — Big Qwen on Kaggle TPU (Persona verified Dec 15)

## Assignment
- Hermes: run TPU session, stage proof.
- Reviewer: OpenCode covers review seat.
- Juno: independent verification before close.

## Context
Stephen completed Kaggle Persona identity verification Dec 15, 2026 (screenshot 13:25 MST: "Your identity is verified") — TPU lane open. 0425 GPU rung: Qwen2.5-1.5B fp16 single T4, 19.9-26.4 tok/s, code-review QUALITY FAIL, batch/offload only. TPU v5e-8 = 128 GB HBM fits 27-32B bf16 Qwen; quota TPU 20 h/week untouched.

## Task
1. Run a 27-32B Qwen (bf16 if it fits, else quantized with reason) on Kaggle TPU, private kernel/session.
2. Same prompt battery as 0425 (code review snippet, summarization, crew-relevant tasks) for direct quality comparison vs the 1.5B fail.
3. Measure tok/s, load time, quota consumed; verdict: is this a trusted reviewer/offload seat, batch-only, or not worth quota?
4. Report session limits (max runtime, restart friction) honestly.

## Success criteria
- Big Qwen answering on TPU with measured numbers and quality verdict vs 0425.

## Constraints
- Token staged at ~/.hermes/kaggle-token.txt only. Free quota only. Standard cost tier.

## Proof
- Kernel pointers, prompt/response samples, tok/s + quota, cost line.

## Reply format
Staged reply: model, measurements, verdict.

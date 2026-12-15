---
task_id: "0425"
status: in_progress
iteration: 2
proof: []
expect-reply-within: 24h
notes: ""
claimed_by: "worker-B"
---

# 0425 — Qwen-on-Kaggle GPU session (small rung; TPU lane later)

## Assignment
- Hermes: run session, stage proof with quota/cost report.
- Reviewer: OpenCode covers review seat.
- Juno: independent verification before close.

## Context
Stephen Dec 15, 2026: file the Qwen session now, GPU flavor; TPU lane + Persona ID check come later after cleanup. Gates cleared: 0415 spike staged (CLI authed via staged token, GPU 30 h/week + TPU 20 h/week untouched, CPU kernel proven) and 0416 router audit staged; 0421 hard-blocked paid OpenRouter fallback. Start small, then go big.

## Task
1. Run a Qwen model on Kaggle GPU (2xT4) sized to fit comfortably (smaller Qwen, quantized if needed). Private kernel/session only.
2. Prove it serves: a handful of real prompts relevant to crew work (e.g. code review snippet, summarization), report tokens/sec, load time, VRAM, quota consumed.
3. Report honestly where it sits vs DeepSeek Flash / OpenRouter free for crew offload: latency, quality sample, limits (session length, quota burn).
4. No TPU, no Persona — that lane is Stephen's later call.

## Success criteria
- Qwen answering on Kaggle GPU with measured tok/s and quota cost; staged evidence; verdict on whether it's a useful offload seat.

## Constraints
- Token stays staged at ~/.hermes/kaggle-token.txt — never in repo/task/staged/chat. Free quota only, no paid anything. Standard cost tier.

## Proof
- Kernel/session pointers, prompt/response samples, tok/s + quota numbers, cost line.

## Reply format
Staged reply: model chosen and why, measurements, verdict.

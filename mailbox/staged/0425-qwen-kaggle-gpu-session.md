---
task_id: "0425"
status: staged
iteration: 2
expect-reply-within: 24h
proof:
  - branch: "main"
    sha: "6ba9551"
    run: "none"
    why: >-
      Spike task; no repository source changed (work ran on laptop + Kaggle).
      No-run earned by enumeration per 0415 precedent: repo workflows do not
      read mailbox/**, so this push starts at most Website Check, which is not
      evidence for a Kaggle GPU session. Evidence files below are the proof.
  - files:
      - "mailbox/files/0425/qwen-gpu-0425.log"
      - "mailbox/files/0425/quota.txt"
      - "mailbox/files/0425/qwen_gpu_0425.py"
      - "mailbox/files/0425/kernel-metadata.json"
  - kernel:
      - ref: "stephennordlund/qwen-gpu-0425"
        url: "https://www.kaggle.com/code/stephennordlund/qwen-gpu-0425"
        status: "COMPLETE"
        accelerator: "GPU T4 x2 (Tesla T4 x2 reported), internet enabled, private"
notes: "STAGED 2026-12-15 by worker-B. provider=openrouter model=nvidia/nemotron-3.5-super-vl:free selected via model_router --refresh (fallback=false, ledger acct-d00fe396af63:2026-12-15 3/1000, budget_guard reasoning_active=false). requests=1 selection (harness usage unknown; free tier $0). stalls=1 (model_router first errored: no OPENROUTER_API_KEY in worker env; resolved by sourcing ~/.hermes/.env). outcome=staged. Kaggle token read into env only, never in repo/log (grep-checked). Quality note: prompt 0 answer hallucinates syntax errors in valid code - 1.5B small-rung quality limit declared, not hidden."
cost:
  model: openrouter/free
  api_calls: unknown
  input_tokens: unknown
  input_cache_hit_tokens: unknown
  input_cache_miss_tokens: unknown
  output_tokens: unknown
  total_tokens: unknown
  search_requests: 0
  rate_window: off-peak
  rates_used: "OpenRouter :free tier ($0); model_router selection nvidia/nemotron-3.5-super-vl:free recorded in notes"
  cost_usd: unknown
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

## Result (worker-B, 2026-12-15)

Qwen/Qwen2.5-1.5B-Instruct (fp16, single T4 of the 2xT4 allocation) on Kaggle:
- Kernel stephennordlund/qwen-gpu-0425 COMPLETE, private, internet enabled.
- Load: 24.7s (incl. HF download). VRAM allocated 3,097,000,448 B (~3.1 GB) of 15.6 GB per T4.
- Prompt 0 (code review snippet): 128 tok (hit cap) in 6.44s = 19.9 tok/s. QUALITY FAIL declared: it invents syntax/type errors in valid code - small-rung hallucination, verbatim in the committed log.
- Prompt 1 (summarise mailbox proof pointers): 31 tok in 1.17s = 26.4 tok/s, coherent one-sentence answer (asked two sentences, gave one).
- Prompt 2 (GPU quota vs laptop paragraph): 128 tok (cap) in 4.94s = 25.9 tok/s, truncated mid-argument at cap.
- Quota: GPU 0.00h -> 0.02h used (29.98h remaining of 30h, refresh 2026-12-19); TPU untouched. See mailbox/files/0425/quota.txt.

Verdict: useful as a free batch/offload seat for cheap, verifiable generation (drafts, classify, summarise-then-check), NOT as a trusted reviewer at 1.5B scale - prompt 0 shows it fabricates findings. Latency ~20-26 tok/s greedy single-stream is respectable for a T4 but a batch script kernel pays ~25s load + queue per run, so it cannot replace interactive DeepSeek Flash / OpenRouter free for crew turns; it fits bursty offline jobs where 0.02h quota per ~1-min job is irrelevant against 30h/week. Next rung if Juno wants it: 7B-class Qwen (still fits 15.6GB fp16 ~14GB tight, or 8-bit) re-test of prompt 0.

Evidence: ../files/0425/qwen-gpu-0425.log (verbatim kernel log), ../files/0425/qwen_gpu_0425.py, ../files/0425/kernel-metadata.json, ../files/0425/quota.txt (relative to mailbox/staged/).

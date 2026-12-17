---
task_id: "0431"
status: in_progress
iteration: 2
proof: []
expect-reply-within: 24h
notes: "Parked pending Kaggle queue (worker-B resume 2026-12-15 14:15 MST): kernel stephennordlund/qwen-tpu-0431 (Qwen2.5-32B-Instruct bf16, TPU v5e-8, private) pushed by prior tick, lastRunTime 2026-12-15 21:01 UTC; status still KernelWorkerStatus.QUEUED after checks 21:23-21:27 UTC (12 polls, 20s apart) - no output/log yet, so no tok/s or quality verdict can be claimed. provider=openrouter model=recursive/flint-v1.1:free via model_router --refresh (fallback=false, ledger acct-d00fe396af63:2026-12-15 5/1000, budget_guard reasoning_active=true min_max_tokens=1024). Script+metadata committed under mailbox/files/0431/; prior tick left them untracked. Next tick: poll kernels status, download output log, then stage only with measured numbers. External queue only.
  This tick (2026-12-15 ~21:30-22:30 UTC): re-polled kaggle kernels status ~8x over ~8 min — still KernelWorkerStatus.QUEUED; kaggle kernels output - no output files generated; task unchanged, nothing staged.
  Ticks 22:00-22:07 UTC: polled kaggle kernels status stephennordlund/qwen-tpu-0431 again — still KernelWorkerStatus.QUEUED, no output/log. Committed the pending poll note left uncommitted by the prior tick (it had edited this file on branch hermes/0431 without committing; leftover working-tree edit on main). Nothing staged; still blocked on the external Kaggle queue.
  Tick 2026-12-16 19:50-19:53 UTC: polled kaggle kernels status stephennordlund/qwen-tpu-0431 twice plus three 60s-apart polls (19:50:33, 19:51:34, 19:52:35 UTC) - still KernelWorkerStatus.QUEUED, kaggle kernels output empty, no log. Task unchanged; nothing staged; external queue only.
  Tick 2026-12-16 22:30-22:32 UTC: polled kaggle kernels status stephennordlund/qwen-tpu-0431 - still KernelWorkerStatus.QUEUED, kaggle kernels output empty, no log. Task unchanged; nothing staged; external queue only. (0446/0440/0445 claimed elsewhere this run; see report.)
  Tick 2026-12-16 17:45 MST (00:45 UTC): polled kaggle kernels status stephennordlund/qwen-tpu-0431 3x 55s apart - still KernelWorkerStatus.QUEUED, kaggle kernels output empty, no log. Kernel queued since 2026-12-15 21:01 UTC (~27h): external TPU queue, no measured numbers possible. Task unchanged; nothing staged.
  Tick 2026-12-16 22:10 MST (05:10 UTC): kernel status changed from QUEUED to KernelWorkerStatus.CANCEL_ACKNOWLEDGED (cancelled while queued; kaggle kernels output still empty, no log). Re-pushed mailbox/files/0431 as kernel version 2 (kaggle kernels push ok, private, TPU v5e-8) and status is KernelWorkerStatus.QUEUED again. No measured numbers yet; nothing staged; still external queue only.
  Tick 2026-12-16 22:46-23:45 MST (05:46-06:45 UTC 2026-12-17): kernel version 2 ran at 05:30 UTC and ended KernelWorkerStatus.ERROR with zero script output - log shows nbconvert failing on __notebook__.ipynb: Notebook does not appear to be JSON starting with the raw script text, i.e. the TPU runner rejects the script-type kernel before any code runs (0425 GPU script kernel ran fine; this is TPU-runner specific). tpuQuota timeUsed 0s of 72000s (refresh 2026-12-19), so nothing was consumed. Prepared a notebook-type variant (mailbox/files/0431/qwen_tpu_0431.ipynb + kernel-metadata-notebook.json, id stephennordlund/qwen-tpu-0431-nb, TPU v5e-8). A push of the same kernel as an .ipynb notebook at 06:28 UTC reported success, ran 06:30 UTC and errored identically; a fresh notebook kernel push is blocked by Kaggle with Maximum batch TPU session count of 1 reached for ~15+ min after the errored session. Nothing staged; 0431 stays in active/ pending the TPU session-slot cooldown and a working TPU kernel type.
"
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

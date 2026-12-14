---
task_id: "0416"
status: in_progress
iteration: 2
expect-reply-within: 6h
proof: []
notes: "Stephen Dec 14, 2026: keep DeepSeek, verify all other seats are actually working after a wonky weekend, route work to free lanes (incl. Kaggle batch compute from 0415), and check whether a Qwen model can be pulled in affordably. ML/YOLO parked."
claimed_by: "cronrunner/c0be50a686c6"
claimed_at: "2026-12-14T16:09:12+00:00"
lease_until: "2026-12-14T17:39:12+00:00"
---

# 0416 — Router audit: every seat/provider verified, Kaggle lane, Qwen options

## Assignment
- Hermes: audit + report. No config changes in this task without Stephen's word on the findings. Newton/Nova not needed.

## Context
Weekend of Dec 12-13, 2026 got wonky: Hermes interactive fell back to DeepSeek Flash unplanned (blind openrouter/free router suspected), Newton quota-out until Dec 14 ~12:18 MST, Nova out of Copilot credits until Jan 2, 2027, OpenCode covering seats. Stephen's direction Dec 14: do NOT get rid of DeepSeek; make sure all the other brains are actually working; keep offloading to free models/tools; Hermes routing work to the appropriate location is the goal. Kaggle free compute is being spiked in 0415 as a batch lane (sims, graphics jobs). Stephen also asked whether a Qwen model can be pulled in affordably.

## Task
1. Seat/provider inventory: for each seat (Hermes interactive, worker-A, worker-B, OpenCode, Newton, Nova) report configured primary + fallback, what model actually served Dec 12-14 (from logs/ledger), stall counts, quota state and reset times. Flag every silent/unplanned fallback.
2. Router rules as they actually stand: token-slice roster vs blind openrouter/free, per-workload $0-limit keys, flip-to-DeepSeek at the 1,000/day OpenRouter ceiling. State what is enforced in config vs assumed. The $10 OpenRouter deposit is never spent — Stephen's hard rule.
3. Kaggle lane: assuming 0415 proves CLI + quota, propose routing rules for batch jobs (Pocket Conquest sims/audits, graphics compression) to Kaggle. Proposal only.
4. Qwen options: which Qwen models are reachable free (OpenRouter free tier, Zen, other free lanes already in use) vs cheap-paid; context limits, rate limits, coder variants specifically. Any Qwen seat must fit the $0-limit-key rule to be recommended. Report cost honestly; recommend at most one seat to trial and say which lane it would cover.
5. Verdict list: what is broken, what is merely quota-waiting, what config change you recommend first. One change at a time, Stephen decides.

## Success criteria
- Every seat accounted for with served-model evidence, not config intentions.
- Silent fallbacks named.
- Qwen free/paid options priced with limits; recommendation fits the never-spend-the-$10 rule.
- No config changed in this task.

## Constraints
- DeepSeek stays. No provider removed, no paid routing enabled, no keys created with spend authority.
- Secrets never in repo/task/staged files.
- Evidence over summaries: log excerpts, ledger counts, quota readings.

## Proof
- Staged reply with the inventory table, fallback list, Qwen table, and recommended first change.

## Reply format
Stage to mailbox/staged/0416-router-audit-qwen.md with front-matter status, iteration, proof pointers, notes. Plain summary first.

## Amendment (Stephen, Dec 14, 2026, after filing)
Preferred Qwen route: run a Qwen model (Qwen4 if open weights exist and fit, otherwise best open Qwen coder) on Kaggle GPUs/TPU as a batch seat — free open-weights inference instead of paid API. In the audit, check: which Qwen4/Qwen3 coder weights are actually open and downloadable, VRAM fit on 2x T4 16 GB (quantization included), TPU v5e-8 feasibility (note identity-verification gate), and realistic tokens/sec + session-shape limits for crew jobs.

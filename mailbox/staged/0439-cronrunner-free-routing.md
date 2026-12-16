---
task_id: "0439"
status: in_progress
iteration: 2
proof: []
expect-reply-within: 24h
notes: ""
claimed_by: "hermes-interactive"
claimed_at: "2026-12-16T16:15:00+00:00"
notes_2026_12_16: "Pickup confirmed 09:15 MST by hermes interactive session (worker-B lane dead: 40 consecutive provider-unresponsive failures; stale worker-B claim released). ETA: staged before 12:00 MST today."
---

# 0439 — Cronrunner on free model; time constraints only for paid DeepSeek

## Assignment
- Hermes: audit + implement routing rule, stage proof.
- Juno: independent verification (live config + a tick log).
- Stephen: approval of any paid-tier change.

## Context
Stephen (Dec 16, 2026): cronrunner should run every 15 minutes no matter what, on a FREE model. Time constraints apply only when a job runs standard (paid) DeepSeek; free-plan seats run full bore with no time constraint, including overnight number-crunching. Overnight Dec 15-16 throughput was thin; Stephen wants architecture/infrastructure decisions while awake, crunch queued at night.

## Task
1. Audit current state: which model/provider cronrunner itself runs on; which seats/jobs run paid DeepSeek vs free (OpenRouter free rotation, Nemotron free, OpenCode Zen free, Kaggle); what time constraints/windows currently bind each.
2. Move cronrunner to a free model if it is not already; prove with config + one tick log showing free model.
3. Implement rule: 15-min tick unconditional; time constraints gate ONLY paid-DeepSeek work; free seats unrestricted by time. Paid fallback stays hard-blocked (0421); $10 OpenRouter deposit never spent; DeepSeek stays available, not removed.
4. Report overnight capacity: what crunch can queue tonight (Kaggle GPU/TPU quota, free seats) with no paid spend.

## Success criteria
- Table: seat/job, model, paid/free, time constraint before/after.
- Cronrunner proven on free model (config excerpt + tick evidence).
- No paid spend incurred by this task; balances reported before/after.

## Constraints
- Do not remove DeepSeek. Do not unblock paid OpenRouter fallback.
- Any change that increases paid usage needs Stephen approval first — stage, don't apply.

## Proof
- Evidence in mailbox/files/0439/; config diffs; tick log excerpt.

## Reply format
Staged: audit table, changes made, overnight crunch capacity, balances, cost.

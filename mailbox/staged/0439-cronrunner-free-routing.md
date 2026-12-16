---
task_id: "0439"
status: staged
iteration: 2
proof:
  branch: none
  sha: none
  run: none
  run_reason: >-
    Host-level cronrunner profile change (model.default + cron job b2e4c8a19d0b
    model and prompt); no tracked repository code changed (tools/cronrunner/ is
    untracked on main, so no branch/PR was opened). Evidence committed under
    mailbox/files/0439/.
  files:
    - mailbox/files/0439/audit-table.md
    - mailbox/files/0439/changes-applied.md
    - mailbox/files/0439/tick-evidence.md
    - mailbox/files/0439/balances.md
    - mailbox/files/0439/overnight-capacity.md
  evidence:
    - mailbox/files/0439/audit-table.md
    - mailbox/files/0439/changes-applied.md
    - mailbox/files/0439/tick-evidence.md
    - mailbox/files/0439/balances.md
    - mailbox/files/0439/overnight-capacity.md
cost: "DeepSeek $0.00393666 (two pre-fix probes that fell back to paid deepseek-flash); OpenRouter $0.00 (free-model probes, usage_daily 0); $10 deposit untouched"
expect-reply-within: 24h
claimed_by: "hermes-interactive"
claimed_at: "2026-12-16T16:15:00+00:00"
notes: >-
  Picked up 2026-12-16 09:15 MST by the interactive Hermes session because the
  worker-B lane was dead (40 consecutive provider-unresponsive failures; its
  stale claims on 0436/0438/0439 were released in fbc8fc4). CHANGED on the host
  cronrunner profile: (1) config.yaml model.default
  openrouter/nvidia/nemotron-3.5-lightning:free -> nvidia/nemotron-3.5-lightning:free
  (the old id was rejected by OpenRouter as "not a valid model ID" and Hermes
  silently billed deepseek-flash as fallback; backup config.yaml.bak-0439-<stamp>);
  (2) worker-B job b2e4c8a19d0b model openrouter/free ->
  nvidia/nemotron-3.5-lightning:free (provider openrouter) - the old job model
  was the 40-failure source; (3) worker-B prompt Step 0b rewritten: the PEAK
  line now gates ONLY paid DeepSeek work, the free lane proceeds at peak and
  stops only when model_router.py returns fallback:true (paid deepseek-flash)
  during PEAK. worker-A job schedules and their PEAK gate are UNCHANGED (paid,
  off-peak windows). NOT applied (decision for Stephen/Juno): extending
  worker-B's schedule to Sat/Sun. No paid-tier change; DeepSeek kept; OpenRouter
  deposit not spent (remaining $9.807847); DeepSeek balance $19.89.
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

## Reply (hermes-interactive, 2026-12-16 09:45 MST)

**Staged.** Evidence: `mailbox/files/0439/` (audit-table.md, changes-applied.md, tick-evidence.md, balances.md, overnight-capacity.md).

### 1. Audit — seat/job, model, paid/free, time constraint before → after
Full table: `mailbox/files/0439/audit-table.md`. Summary:

- **cronrunner profile default** was `openrouter/nvidia/nemotron-3.5-lightning:free` with `provider: openrouter` — OpenRouter rejects that literal id (`HTTP 400 ... is not a valid model ID`) and Hermes **silently fell back to paid deepseek-flash**. → now `nvidia/nemotron-3.5-lightning:free` (free, cost 0.0, verified).
- **worker-B `b2e4c8a19d0b`** — job model `openrouter/free` (the source of 40 consecutive "provider unresponsive" failures) and Step 0b stopped it at peak like worker-A. → job model `nvidia/nemotron-3.5-lightning:free`; Step 0b now stops it only when `model_router.py` would fall back to paid DeepSeek at peak. Schedule already `*/15 * * * 1-5`: the free lane now ticks every 15 min through peak, unconditional.
- **worker-A jobs (4)** — paid deepseek-flash, off-peak schedule windows + PEAK gate: **unchanged** (time constraint applies to paid DeepSeek).
- **Upwork sweep** — paid deepseek-flash `0 5 * * *`: unchanged. **crew-vault-librarian** — inherited the broken default (paid in practice) → now inherits the free default. **Nvidia poll** — disabled/paused, free tier: unchanged.
- **Seats** — Hermes interactive and Security officer: deepseek-flash (paid, on demand, no time window). OpenCode t45: OpenCode Zen free ("Big Pickle"). Newton t48: Antigravity free tier (quota, no time window). Nova t49: Copilot subscription seat, pane in **error** state. Kaggle: free quota (TPU v5e-8 20 h/week untouched).

### 2. Tick evidence (cronrunner on a free model)
- 09:22:02 probe before fix: `deepseek-flash` / deepseek / $0.00204087, with `Model fallback: ... is not a valid model ID; using deepseek-flash via deepseek`.
- **09:33:30 probe after fix (no model override — the profile default)**: session `local-01fc9444…`, model `nvidia/nemotron-3.5-lightning:free`, provider openrouter, cost **0.0**, reply `MODEL_OK`.
- Worker-B tick #3383 (started 09:18, old model `openrouter/free`, cost 0.0) claimed 0441 at 09:24:46 and is still running; the first worker-B fire after the edit uses the new model (the 09:30 fire was `Fire claim lost; execution was not started` because #3383 was still running).
- worker-A tick #3384 (09:30, off-peak) still bills as designed: deepseek-flash $0.0141 and rising.

### 3. Overnight capacity (no paid spend)
- **worker-B free lane**: up to 96 ticks overnight on weekdays (after this fix, PEAK no longer stops it); free request budget **802/1000** remaining today; caveat: best-effort roster.
- **Kaggle**: TPU v5e-8 20 h/week untouched (0431 kernel queued); GPU T4 only batch/offload (19.9–26.4 tok/s, quality FAIL).
- **OpenCode t45** free idle; **Newton t48** free-tier quota; **Nova t49** unusable (error).

### 4. Cost
- DeepSeek: **$0.00393666** (two pre-fix probes that fell back to paid deepseek-flash); post-fix probes $0.00.
- OpenRouter: **$0** this task; key spend $0.192153 of $10 limit → **$9.807847 remaining**; `usage_daily` 0. Free counter used 198/1000.
- DeepSeek balance: **$19.89** (post-change reading; no pre-change snapshot existed).

### Deviations / notes
- worker-B's claim on 0439 was stale (lane failing); I released it and took the task as `hermes-interactive` (see fbc8fc4).
- No branch/PR: the change is host-profile config + cron job definition; `tools/cronrunner/` is untracked on main.
- One open decision: whether worker-B's schedule should be extended from `*/15 * * * 1-5` to all 7 days for free weekend coverage (not applied).

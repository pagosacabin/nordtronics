# 0439 — Changes applied (host cronrunner profile, 2026-12-16 ~09:28-09:32 MST)

## 1. `~/.hermes/profiles/cronrunner/config.yaml` — model.default

```diff
 model:
-  default: openrouter/nvidia/nemotron-3.5-lightning:free
+  default: nvidia/nemotron-3.5-lightning:free
   provider: openrouter
```
Backup: `~/.hermes/profiles/cronrunner/config.yaml.bak-0439-<stamp>` (written before the change).
Applied with `hermes -p cronrunner config set model.default "nvidia/nemotron-3.5-lightning:free"` (comment-preserving ruamel write).

## 2. Job `b2e4c8a19d0b` (worker-B) — model

`openrouter/free` → `nvidia/nemotron-3.5-lightning:free`, provider stays `openrouter`.
Applied with `hermes -p cronrunner cron edit b2e4c8a19d0b --model ... --provider openrouter`.
Reason: the old job model produced 40 consecutive `Provider has been unresponsive` failures (cronrunner executions 3377-3381 history, last failure 08:50 MST), while a direct probe of the new id answered in ~4 s at cost 0.0.

## 3. Job `b2e4c8a19d0b` (worker-B) — prompt Step 0b rewritten (the 0439 rule)

```diff
-## Step 0b — off-peak guard (hard stop, identical to worker-A)
-
-Check the injected `PEAK:` line (UTC-based):
-- `PEAK: OFF-PEAK ...` — proceed normally.
-- `PEAK: PEAK ...` — Do NO task work this run: do not edit the mailbox, do not stage, do not push, do not open a task. Reply exactly `off-peak guard: skipping` and stop.
+## Step 0b — off-peak guard (paid DeepSeek ONLY; 0439 rule; worker-B is a free lane)
+
+Check the injected `PEAK:` line (UTC-based):
+- `PEAK: OFF-PEAK ...` — proceed normally.
+- `PEAK: PEAK ...` — this guard binds ONLY a run that calls paid DeepSeek. worker-B's own model is a free OpenRouter `:free` model, so worker-B PROCEEDS at peak: free seats run full bore at any hour, 15-minute tick unconditional.
+- The ONE stop case for worker-B: when `model_router.py` returns `fallback: true` (free ceiling reached, meaning the call would route to paid `deepseek/deepseek-flash`) AND the line is `PEAK: PEAK ...`. In that case do NO task work this run — do not edit the mailbox, do not stage, do not push, do not open a task — reply exactly `off-peak guard: skipping (paid fallback)` and stop.
+- `PEAK: PEAK ...` with `fallback: false` (a free model was selected) is NOT a stop: proceed with the task.
```

## 4. Not changed (deliberately)

- worker-A job schedules and their PEAK gate: paid DeepSeek, keep the time constraint (Stephen: time constraints apply when a job runs standard paid DeepSeek).
- No new job, no paid-model change, no OpenRouter deposit spend.
- `tools/cronrunner/jobs-worker-b.json` in the repo is **untracked** (`?? tools/`) — the repo copy is not under git; the live definition is the profile's `cron/jobs.json` and is quoted above. This file is a snapshot for the record only.

---
task_id: "0412"
status: inbox
iteration: 3
expect-reply-within: 6h
proof: []
notes: "Iteration 3 (Dec 11, 2026, 12:28 MST, Stephen): FULLY AUTOMATED free-model rotation — no manual switchovers, ever. Worker-B token-slices across the available OpenRouter free models (rotate per task or per N requests so no single model is hammered; per-model rate limits make spreading worthwhile even though the 1,000/day ceiling is per-account). When the daily free budget is spent, DeepSeek Flash automatically resumes for the rest of the day; next day resets to free rotation. Use the openrouter/free router or an explicit rotation list refreshed from the live model list at worker start — either way, roster changes require zero human action. Juno's morning briefing reports which models served (visibility only, no action). Iteration 2 stands: 300 s stale timeout on cronrunner; worker-A DeepSeek Flash; OpenRouter trial via OpenCode runs interactively in parallel (Stephen approved Dec 11, 12:23 MST) and its measurements inform worker-B's final shape."
---

# 0412 — Split the mailbox worker into two parallel jobs

## Assignment
- Hermes: design + implement the split on the cronrunner profile (or a second profile if that's cleaner), prove parallel claiming.
- Juno: verifies job config + a two-task parallel proof from the log.
- Stephen: no action; informed of the new shape.

## Context
Current shape: one mailbox-worker job per weekday on the cronrunner profile (Fri = 7aff6948c2c1). One run claims one task and grinds it; long builds (PC-02 today) starve the queue for hours. The mailbox lifecycle (inbox → active → staged) already provides the claim lock: a task moved to active/ is claimed. v1.0.2's scheduler submits due jobs to a persistent per-profile pool (cron.max_parallel_jobs, currently unset = unbounded), so two worker jobs CAN run concurrently — the missing piece is a second job. Cost guard (off-peak double-rate windows 01:00–04:00 and 06:00–10:00 UTC Mon–Fri) applies to both.

## Task
1. Add a second mailbox-worker job on the cronrunner profile (same schedule family as the weekday workers), OR a second profile with its own worker job — your call, state why. Name them so logs distinguish them (e.g. worker-A / worker-B).
1b. Providers (iteration 2): worker-A stays DeepSeek Flash; worker-B runs on OpenRouter (free model, nemotron-3-ultra-550b:free if still listed — verify first). Set deepseek-flash stale_timeout_seconds to 300 on cronrunner. Worker-B reports provider/requests/stalls/outcome per run; on approaching the 1,000/day free ceiling, fall back to DeepSeek Flash for the rest of the day.
2. Claim discipline: each run picks the highest-priority UNCLAIMED inbox task; the inbox→active move is the claim; if a task is already in active/, the other run skips it. Guard against both runs grabbing the same file in the same minute (claim by move + re-list before starting work; if the move fails because the file vanished, pick the next).
3. Lane split (soft, not hard): prefer game/Pocket-Conquest tasks in one lane and infra/propane/HA tasks in the other, so a PC-02-class build can't starve bench work; either lane may take any task when its lane is empty.
4. Keep the cost guard and wake gate behavior identical for both (status: inbox wake, off-peak skip).
5. Proof: with at least two inbox tasks waiting, show both jobs running concurrently in the log (overlapping timestamps, different session ids, different tasks claimed), and no double-claim. If the queue is empty at proof time, stage the proof on the next two filings and say so.
6. Document the new shape where the old one is described (mailbox README pickup section + cronrunner jobs listing in your reply).

## Success criteria
- Two worker jobs exist and both fire on schedule.
- Concurrent-run proof: overlapping runs on different tasks, no double-claim, both stage replies normally.
- Cost guard + wake gate unchanged in behavior.
- README/jobs listing updated.

## Constraints
- Do not disturb the currently running PC-02 run — implement around it; the new job picks up other tasks.
- No provider change for worker-A (DeepSeek Flash fast tier stays; cost guard stays). Worker-B on OpenRouter free per iteration 2 — $0 spend; the $10 credit is a ceiling-raiser, not a budget to burn: no paid models without Stephen's word.
- Newton/Nova routing unchanged.

## Proof
- Staged reply: jobs listing (ids, schedules), log excerpt showing overlap, claim-discipline description.

## Reply format
Standard staged reply: task number, what changed, proof pointers, notes.

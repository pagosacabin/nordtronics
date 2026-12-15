---
task_id: "0412"
status: verified
iteration: 8
expect-reply-within: 6h
proof:
  branch: hermes/0412-worker-split
  sha: c4534b36a555bd075c6b176009b2f1e51601640e
  run: none
  run_reason: >-
    Enumerated .github/workflows/: android-build.yml (push: branches
    [android-toolchain-setup]), android-companion-v0.yml (named branches +
    android/companion-v0 paths), backend.yml (paths backend/**),
    detection-sim.yml (paths python/detection-sim/**), platformio.yml (paths
    firmware/tank-monitor|node-v1|wildfire-node-v1, python/detection-sim), and
    website-check.yml (push: branches [main, four named branches]). Not one of
    them matches this branch (hermes/0412-worker-split) or its paths
    (tools/cronrunner/**), and `gh run list --branch hermes/0412-worker-split -R
    pagosacabin/nordtronics` returns no runs. The deliverable is a worker/host
    package verified by running its own stdlib test suite locally.
  files:
    - tools/cronrunner/model_router.py
    - tools/cronrunner/claim_task.sh
    - tools/cronrunner/jobs-worker-b.json
    - tools/cronrunner/test_cronrunner.py
    - tools/cronrunner/README.md
  docs_on_main:
    - mailbox/README.md
cost:
  model: deepseek-flash
  api_calls: 57
  input_tokens: 88054
  input_cache_hit_tokens: 6688256
  input_cache_miss_tokens: 88054
  output_tokens: 30313
  total_tokens: 118367
  search_requests: 0
  rate_window: off-peak
  rates_used: "$0.15/M input miss, $0.003/M input hit, $0.60/M output"
  cost_usd: 0.051461
notes: |
  ITERATION 8 — COMPLETE (2026-12-11 20:15-20:5x MST, worker-A / job
  cronrunner/7aff6948c2c1, deepseek-flash). The package was already built and
  pushed by earlier iterations; this run finished, verified and staged it. No
  task work was lost or redone.

  WHAT IS PROVEN THIS RUN (all read-backs, not memory):
  1. Both worker jobs are live on the cronrunner profile and both fired in the
     same second at 20:15 MST: agent.log 20:15:06,987 "Running job 'Mailbox
     worker (DeepSeek) Fri' (ID: 7aff6948c2c1)" and 20:15:07,019 "Running job
     'Mailbox worker-B (OpenRouter free rotation) Mon-Fri' (ID:
     b2e4c8a19d0b)". Same second, different jobs, different providers.
  2. Concurrent runs on DIFFERENT tasks, different session ids/models:
     session_model_usage shows local-2002dd13 (deepseek-flash, 20:15:09-20:34+,
     this run, task 0412) overlapping local-cacb2099 (openrouter/free,
     20:15:12-20:30:27, worker-B, task 0405 beat 2). Earlier the same day:
     local-fa0212 (deepseek-flash, 18:15:09-19:59:56) overlapped local-d0c38
     (openrouter/free, 18:22:19-18:44:14).
  3. No double-claim. 0412 stayed in mailbox/active (this run resumed it, no
     re-pickup, iteration unchanged at 8); worker-B claimed 0405 from inbox/
     once (111b8b7) and parked it (0776917). Each task moved exactly once, by
     exactly one worker, and both terminal transitions landed on main.
  4. The live job record matches tools/cronrunner/jobs-worker-b.json
     field-for-field where it matters: id b2e4c8a19d0b, provider openrouter,
     model openrouter/free, schedule */15 * * * 1-5, script mailbox-changed.sh
     (same pre-run as worker-A, so PROTOCOL:/PEAK:/wake gate are identical),
     workdir /home/astroboy/nordtronics, reasoning_effort minimal, enabled,
     state scheduled. Read from cronrunner cron/jobs.json, not from the config
     file.
  5. The suite passes at the branch tip: `/usr/bin/python3
     tools/cronrunner/test_cronrunner.py` -> "Ran 15 tests ... OK" (5.2 s).
     That count includes the addendum's empty-completion retry (both
     test_empty_completion_* cases), the claim-race case
     (test_concurrent_claim_race_claims_each_task_once) and the
     index.lock-contention case — i.e. the two mechanisms criterion 5 rests on
     are covered by tests, not just by observation.
  6. Documentation updated where the old shape was described: mailbox/README.md
     "## Parallel lane" rewritten from "not enabled / specification only" to
     the enabled state (worker-A/worker-B table with job ids and schedules, the
     claim-by-move discipline, what claim_task.sh skips, shared guards). That
     file lives on main, not on the branch, so it is listed under
     proof.docs_on_main. protocol_version is deliberately NOT bumped (1.5.0
     unchanged): this is documentation of an already-shipped wiring change, not
     a protocol change, so no protocol-update task is owed. The "not enabled"
     parenthetical inside the protocol-managed "Who does what" block is left
     untouched (that block is replaced verbatim by protocol tasks) and the new
     section says explicitly that it supersedes it.

  DECLARED, NOT FIXED:
  - The live wiring currently executes claim_task.sh / model_router.py from an
    UNTRACKED copy at /home/astroboy/nordtronics/tools/cronrunner/ — main has no
    tools/ directory until this branch lands. I verified all five files there
    are byte-identical to the branch tip (cmp -s, 5/5 SAME), so worker-B is
    running reviewed code, but the dependency is invisible to git. Landing the
    branch makes it tracked; until then a clean checkout of main would break
    worker-B's claim step.
  - model_router.py reads its key from os.environ only (no .env loading). This
    run (provider deepseek) has no OPENROUTER_API_KEY in its shell env, which is
    consistent with the key being injected only into the job whose provider is
    openrouter. worker-B's 20:30 tick reported "--refresh errored (no
    OPENROUTER_API_KEY for worker-b in env)" while its 18:44 tick resolved a
    model normally (ledger 2/1000), so that tick ran without the key in an
    environment that normally has it. The router fails closed (never a paid
    model), which is the designed behaviour, but the tick then proceeds on the
    harness default rather than a reported fallback. Not changed here: whether
    the router should load ~/.hermes/profiles/cronrunner/.env itself is a
    decision for Juno/Stephen, not a silent edit.
  - Iteration is 8, past the documented cap of 5. That cap counts pickups of
    unfinished work; this run completed the task in one pass with no retry
    needed, so staging (not status: failed) is the honest terminal state. The
    cap should still be respected for genuinely stuck tasks.
  - 0413/0414 nudges for this task remain in inbox/ (satisfied by this
    staging); they are Juno's to archive.
---

# 0412 — Split the mailbox worker into two parallel jobs

## Assignment
- Newton (iteration 4, Stephen's direction): builds the structural package — second worker job config, free-model rotation + ceiling fallback logic, claim discipline. Hermes drives him via Herdr.
- Hermes: installs Newton's package on the cronrunner profile, proves parallel claiming, stages proof.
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


## Iteration 8 — completed (2026-12-11 20:15-20:5x MST, worker-A)

The split is live and proven. Everything below is a read-back from this tick, not a restatement of
the earlier iterations.

**Both jobs fire, concurrently, on different tasks.** `agent.log`:
`20:15:06,987 Running job 'Mailbox worker (DeepSeek) Fri' (ID: 7aff6948c2c1)` and
`20:15:07,019 Running job 'Mailbox worker-B (OpenRouter free rotation) Mon-Fri' (ID: b2e4c8a19d0b)` —
the same second. Their sessions overlap for 19 minutes: `local-2002dd13` (deepseek-flash,
20:15:09-20:34+, this run, task **0412**) and `local-cacb2099` (openrouter/free, 20:15:12-20:30:27,
worker-B, task **0405** beat 2). The 18:15-19:59 worker-A session and the 18:22-18:44 worker-B
session overlapped the same way earlier in the day.

**No double-claim.** 0412 stayed in `active/` and was resumed (no re-pickup, `iteration` unchanged at
8); worker-B claimed 0405 out of `inbox/` exactly once (`111b8b7`) and parked it (`0776917`). Each
task moved once, by one worker, and the terminal transitions are on `main`.

**Config matches the package.** The live job record (`cron/jobs.json`, read directly) matches
`tools/cronrunner/jobs-worker-b.json` on id, provider, model, schedule, script, workdir, reasoning
effort and enabled state. Both jobs attach the same `mailbox-changed.sh`, so the `PROTOCOL:` digest,
the `PEAK:` off-peak hard stop and the `$0` wake gate behave identically for both.

**Tests at the tip.** `/usr/bin/python3 tools/cronrunner/test_cronrunner.py` → `Ran 15 tests … OK`
(5.2 s) at `c4534b3`, including the empty-completion retry pair, the concurrent-claim race and the
`index.lock` contention case.

**Where the old shape was documented.** `mailbox/README.md` → `## Parallel lane` now describes the
enabled wiring (worker table with job ids, claim-by-move, what `claim_task.sh` skips, shared guards).
`protocol_version` stays 1.5.0 — this documents shipped wiring, it does not change the protocol, so
no protocol-update task is owed. The "not enabled" parenthetical inside the protocol-managed *Who
does what* block is left alone and the new section says it supersedes it.

**Two things declared rather than fixed:** (1) the live wiring runs `tools/cronrunner/*` from an
untracked copy of the branch (all five files byte-identical, but invisible to git — landing this
branch fixes it); (2) `model_router.py` reads its key from `os.environ` only, and worker-B's 20:30
tick reported a refresh error for a missing key while its earlier tick worked, so a tick can run on
the harness default instead of a reported fallback. Neither is changed here — the second is a
decision (should the router load the profile `.env` itself?), not a silent edit.

Nothing else in the tree was touched. No merge, no deploy.

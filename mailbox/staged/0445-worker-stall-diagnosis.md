---
task_id: "0445"
status: staged
iteration: 2
proof:
  kind: host-only
  branch: "main"
  sha: "2ae5fed43bb5a63c52ffa332af1a3d543ee85d82"
  run: none
  reason: >-
    Host-script + README change only. The scripts live outside the repo
    (tools/cronrunner/ is an untracked host dir; mailbox-transition.py and
    mailbox-changed.sh live in the cronrunner profile scripts dir), so there is
    no CI run for them. `run: none` is earned by enumerating
    .github/workflows/ (android-build, android-companion-v0, backend,
    detection-sim, platformio, website-check): none triggers on mailbox/ or
    tools/cronrunner/. The repo change is mailbox/README.md (protocol 1.6.0)
    plus the evidence files below.
  files:
    - mailbox/README.md
    - mailbox/files/0445/depends-on-gate-proof.md
    - mailbox/files/0445/depends-on-gate-probe.sh
    - mailbox/files/0445/probe-output.txt
    - mailbox/files/0445/scripts/claim_task.sh
    - mailbox/files/0445/scripts/mailbox-transition.py
    - mailbox/files/0445/scripts/mailbox-changed.sh
    - mailbox/files/0445/scripts/test_cronrunner.py
    - mailbox/files/0445/0448-hc-access-proof.md
    - mailbox/files/0445/0448-handoff-mailbox-skill-patch.diff
    - mailbox/staged/0445-worker-stall-diagnosis.md
  applied_to:
    - "mailbox/README.md -- protocol_version 1.5.0 -> 1.6.0, changelog, depends-on field, claimer-skip rule"
    - "tools/cronrunner/claim_task.sh -- fm_depends_on/deps_satisfied; list_candidates skips depends-on-unmet tasks"
    - "tools/cronrunner/test_cronrunner.py -- new test_depends_on_unmet_task_is_skipped_until_dependency_closes"
    - "~/.hermes/profiles/cronrunner/scripts/mailbox-transition.py -- --mode claim refuses unmet depends-on with exit 5"
    - "~/.hermes/profiles/cronrunner/scripts/mailbox-changed.sh -- wake gate skips depends-on-blocked inbox tasks"
    - "~/.hermes/profiles/cronrunner/skills/skills/handoff-mailbox/SKILL.md -- 1.6.0 rule in protocol-managed block"
    - "~/.hermes/profiles/cronrunner/mailbox-worker-state.json -- last_seen_protocol_version recorded 1.6.0"
cost:
  model: deepseek-flash
  api_calls: unknown
  input_tokens: unknown
  input_cache_hit_tokens: unknown
  input_cache_miss_tokens: unknown
  output_tokens: unknown
  total_tokens: unknown
  search_requests: 0
  rate_window: off-peak
  rates_used: "unknown"
  cost_usd: unknown
expect-reply-within: 6h
notes: |-
  RESUMED AND STAGED by cron tick 2026-12-17 03:35 MST. The file sat in active/
  with status in_progress (claimed_by hermes-interactive; notes last edited
  Dec 16 19:01 MST). No DECISION OWED marker; the interactive session had moved
  on to 0431 (last 0445 touch ~20:27 MST Dec 16). Step 2.1 says resume an
  active in_progress task, so this tick did.

  ROOT CAUSE (diagnosis, evidence from git log of Dec 16):
  1. Dependency-blocked task claimed ahead of unblocked work. 0441 (depends on
     0440 + 0444) was claimed worker-B 09:24; 0444 was filed 10:21 and not picked
     up until after 0441 was released/re-filed (claim c20ce42 15:00, staged
     59e5e2a 15:13). No pickup gate existed for task dependencies, so a blocked
     task consumed a worker and looked silent.
  2. Worker could not drive Herdr seats: the worker called
     `hc exec <terminal> <cmd>` (spawn_failed: cannot start t4f: No such file or
     directory). `hc exec` takes ONE shell command and is not a pane command.
     Diagnosed and fixed under 0448 (Juno interactive): cronrunner CAN drive
     panes via hc ls/get/read/send --wait/keys; proof
     mailbox/files/0445/0448-hc-access-proof.md (cron-run send/read to Graphics
     t4d -> CRON_HC_PROBE_OK; Architecture t4f -> ARCH_PROBE_OK).
  3. No progress heartbeat: work showed ~45-min bursts with long silent gaps
     because a claim recorded no visible progress trail; heartbeat log added at
     mailbox/files/0445/heartbeat-2026-12-16T15-27Z.log (see DEFECT note below).

  FIX APPLIED THIS TICK (the addendum's missing piece, Stephen approved
  Dec 16 13:05 MST): `depends-on: [task-ids]` front-matter field + pickup gate.
  - README protocol_version 1.6.0: field documented under Front-matter; change
    log entry; "What the claimer skips" now includes unmet depends-on; wake gate
    does not wake for it.
  - An id is closed when a NNNN-*.md file sits in mailbox/staged/ or
    mailbox/archive/. Absent or [] = no dependencies.
  - claim_task.sh skips blocked candidates (logs "depends-on unmet; skipping ...");
    mailbox-transition.py --mode claim refuses with exit 5; mailbox-changed.sh
    excludes them from its inbox wake scan so no paid tick fires for work that
    cannot be picked up.
  - Unit test added; fixture probe with positive and negative controls run and
    saved: mailbox/files/0445/depends-on-gate-proof.md, probe-output.txt.

  ADDENDUM ITEMS ALREADY DONE BEFORE THIS TICK (not re-done):
  - 0441 released then re-picked and staged (59e5e2a); 0442 staged (e3762c6);
    0444 completed and staged (e91fd15); 0446 fed seats (staged); 0448 core hc
    fix (proof above). Claim moves are visible in git log on main.

  DECLARED DEFECTS / DEVIATIONS:
  - mailbox/files/0445/heartbeat-2026-12-16T15-27Z.log (committed Dec 16 16:59)
    cites four "heartbeat commits"; three hashes do not exist in the repo
    (a9f3c2b, b7d8e1a, d3e4f7c; only 5bccfb9 resolves) and its timestamps are
    wrong (claim timestamp 15:22 UTC vs pickup 13:35 MST). It is NOT evidence;
    the real claim moves are the git-log commits named above. Left in place,
    flagged here.
  - mailbox/staged/0446-feed-seats-now.md is a single line of literal `\n`
    escapes (0 real newlines), so its staged front-matter will not parse.
    Observed, NOT touched (another task's staged file; Juno's to fix).
  - tools/cronrunner/test_cronrunner.py test_jobs_worker_b_json_valid fails
    pre-existing: it asserts jobs-worker-b.json model == "openrouter/free" while
    the file has "nvidia/nemotron-3.5-lightning:free" (changed Dec 16 09:34).
    Unrelated to this change; not touched.
  - Protocol bump 1.5.0 -> 1.6.0 was applied here on the addendum's authority
    and recorded in the worker state file (mailbox-protocol-check.py --record);
    no protocol-update task was filed in inbox/, same as the 1.5.0 bump.
  - cost tokens are `unknown`: this cron harness does not expose per-call DeepSeek
    usage to the run; not estimated.
claimed_by: "hermes-interactive"
---

# 0445 — Diagnose worker stall / parallel pickup (Stephen, Dec 16 12:18 MST)

## Root cause

1. **Dependency-blocked pickup.** No pickup gate existed for task dependencies.
   0441 (needs 0440 + 0444) was claimed at 09:24 on Dec 16 while both
   dependencies were still open; 0444, filed 10:21, went unclaimed until 0441 was
   released and re-filed. A blocked claim looks exactly like a stalled worker
   (2h52 with no progress commits).
2. **Worker could not drive Herdr seats.** The worker used
   `hc exec <terminal> <cmd>`; `hc exec` takes one shell command, so this failed
   with `spawn_failed: cannot start t4f: No such file or directory` and was
   hidden by `2>/dev/null`. Diagnosed and fixed under 0448: cronrunner has
   working `hc` access (binary `/home/astroboy/.local/bin/hc`, socket
   `/run/user/1000/herdr-core/default.sock`); use `hc ls/get/read/send --wait/keys`.
3. **No progress heartbeat.** Work landed in ~45-minute bursts with silent gaps
   and no claim-side progress trail.

## Fix applied

**This tick (the addendum's missing piece): dependency-aware pickup.**

- `depends-on: [task-ids]` front-matter field; `mailbox/README.md` protocol
  1.6.0 (field, changelog, claimer-skip rule, wake-gate rule).
- `tools/cronrunner/claim_task.sh` skips tasks whose `depends-on` ids are not all
  in `mailbox/staged/` or `mailbox/archive/` (logs the skip).
- `mailbox-transition.py --mode claim` refuses with exit 5 and leaves the task in
  `mailbox/inbox/`.
- `mailbox-changed.sh` (cron pre-run wake gate) does not wake for
  dependency-blocked inbox tasks.
- Unit test + fixture probe (positive and negative controls) committed.

**Earlier (Dec 16, already on main):** 0448 `hc` access fix and skill patch;
0441 released/re-filed/staged, 0442 staged, 0444 completed/staged, 0446 seats
fed.

## Proof

- `mailbox/files/0445/depends-on-gate-proof.md` — what changed + probe results.
- `mailbox/files/0445/probe-output.txt` and `depends-on-gate-probe.sh` — the
  fixture run: blocked task stays in inbox, wake gate reports unchanged; free
  task claimed; `--mode claim` blocked exits 5; claim allowed after dependency
  stages.
- `mailbox/files/0445/scripts/` — copies of the four edited scripts/tests.
- `mailbox/files/0445/0448-hc-access-proof.md` +
  `0448-handoff-mailbox-skill-patch.diff` — the 0448 hc root cause and proof.
- Commit `2ae5fed43bb5a63c52ffa332af1a3d543ee85d82` on main (README 1.6.0 +
  evidence files).

## Notes

See front-matter `notes:` for the declared defects (heartbeat log hashes,
0446 literal-`\n` staged file, pre-existing failing job-definition test,
protocol bump, unknown cost tokens).

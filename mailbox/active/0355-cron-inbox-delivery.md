---
task_id: "0355"
status: in_progress
iteration: 2
blocked: true
proof: []
expect-reply-within: 6h
notes: |
  PARKED ON ONE HUMAN CLICK — no proof block, nothing staged, and NOT blocked on a
  config question: delivery and the sweep switch are both done and verified. The only
  unperformed success criterion is 2's second half ("a reply continued it in-context"),
  which the server permits from the Desktop renderer ONLY.

  WHY THE CLICK IS NOT AVAILABLE TO A TICK: continuation of a filed run is gated by
  `gateway/session_inbox.py: CONTINUE_SOURCES = frozenset({'gui'})`, and the surface is
  derived by the gateway, never from request parameters. A CLI/TUI/native-ticket client
  resolves to 'cli' and keeps the read-only refusal. Proven, not assumed — this run
  resumed the test thread from the CLI and got, verbatim:
    "Details: This chat belongs to a scheduled job and only runs that job, so your
     message was not run. Start a new chat to send it."
  A cron tick cannot click the running Desktop (Electron started without a debugging
  port), and driving Stephen's live window was ruled out rather than attempted.

  WHAT IS DONE AND VERIFIED (evidence: ../files/0355/)

  Step 1 — probe (complete).
   - Sweep job: id 892982733bba, name "Upwork lead sweep (read-only) 5AM MDT",
     schedule `0 5 * * *` (local MT), workdir /home/astroboy/nordtronics,
     model deepseek-flash / provider deepseek, and BEFORE this task
     `deliver: local`, `failure_deliver: local`.
   - Installed version: v0.23.6 (tag v0.23.6, HEAD a6d60eda2aa6, 2026-12-01).
     DECLARED CORRECTION: the task says "the CLI install is v0.23.5"; the live CLI
     reports v0.23.6 and the installed tree is at the v0.23.6 tag, so the probe was
     run against v0.23.6. Nothing was updated by this task.
   - `deliver: inbox` IS valid on the installed build — sourced from the installed
     code, not docs: cron/inbox.py:24/33 (INBOX_PLATFORM, is_inbox_token),
     cron/scheduler_delivery.py:663 (resolves to the inbox target),
     cron/scheduler_preflight.py:371 (passes preflight with no adapter),
     cron/inbox.py:37 (refused only for a `no_agent` script-only job; the sweep is
     agent-based). `_preflight_check_delivery(job)` returns None for this job.
     DOC DEFECT worth telling Juno: `hermes cron create --help` still lists
     origin/local/telegram/…/bot-chat/room and omits `inbox`, although the store
     accepts and persists it.

  Step 2 — throwaway test (delivery verified; continuation leg unperformed).
   - Job 452ea3fd3e34 "0355 inbox test (throwaway)", prompt "Reply with exactly this
     single line and nothing else: 0355 inbox test", `--deliver inbox --repeat 1`,
     created in the DEFAULT profile and fired by the live gateway ticker at 10:20:41.
   - The run session local-7671b64bbf6e04736201a22c4775ee584301f4e235cf145f6eb47ab4adb0acc9
     is filed, unread, with preview "0355 inbox test" — read through the Desktop's own
     RPC (`inbox.list` over the gateway): `{"items":[{…,"unread":true,"running":false}],
     "unread_count":1}`. It sits in the DEFAULT profile's Inbox, which is the profile
     the running Desktop is bound to (…/Hermes/active-profile.json: "local":"default"),
     so it is visible to Stephen unread right now; it stays as the test thread.
   - Its transcript holds the run's own prompt and reply (state.db, 3 messages), i.e.
     the context a continuation would load.
   - Throwaway job DELETED (job removed; only the thread remains). A second throwaway
     (6a24b016d76a) was created in cronrunner first and never fired — see the scheduler
     note below — and was also deleted.

  Step 3 — switch + manual run (complete, both outputs verified).
   - `deliver` changed local -> inbox and NOTHING else: schedule, prompt, workdir,
     model/provider, failure_deliver (local) and enabled all byte-identical before/after
     (…/files/0355/sweep-job-before-after.json).
   - Manual run 2026-12-04 10:25:13 -> 10:28:26, execution status completed,
     `delivery_outcome: delivered`. Both outputs:
     (a) handoff file rewritten as usual: handoff/upwork-leads/2026-12-04.md,
         35,833 B @05:06 -> 45,644 B @10:28, with the sweep's own commits
         dcdb218 / cb6d1c2 / 6dcbdb1 pushed to main (remote == local, 0/0);
     (b) Inbox thread in the CRONRUNNER profile: job_id 892982733bba, unread, preview
         "**14 live leads** (+2 that filled today) … File: ~/nordtronics/handoff/
         upwork-leads/2026-12-04.md …", session
         local-dcf2f81514f0dbfa7efcebf6f8f9d2991891bb4266a754af1dba47fb6362d547.
     NOTE for Stephen: this thread lives in the cronrunner profile's Inbox — the Desktop
     must be switched to that profile (profile rail) to see it; the default profile shows
     only the test thread.

  DECLARED DEVIATIONS / SELF-CAUSED FAULTS
   1. The first manual sweep trigger was run in the foreground and my 180 s tool timeout
      killed it mid-run at 10:24:58; its execution row is left `unknown` ("owner exited
      before a durable terminal state"). Nothing was half-written: the detached re-run at
      10:25 rewrote the file and its own reconciliation commits are the last two on main.
   2. `cron tick` is single-flight and this worker run holds it from 10:00, so no other
      cronrunner job can fire during a tick that is itself running an agent job — that is
      why the throwaway test was run in the default profile (live gateway ticker) and why
      the sweep had to be triggered directly rather than at the next tick.
   3. The CLI refusal probe appended one system notice row to the test thread
      ("This chat belongs to a scheduled job…"). It is the throwaway thread, so it was left.

  DECISION OWED (Stephen, ~5 seconds): open the Desktop Inbox on the DEFAULT profile,
  open the unread "0355 inbox test (throwaway)" item, send any one-line reply, and confirm
  it answers with the run's context loaded. Then file a nudge (or push to main) so a tick
  wakes, verifies the continued session (marker `cron_inbox_continued`, policy source
  `gui`, transcript growing) and stages this task with that evidence. Nothing else is
  outstanding — the sweep is already switched and will file tomorrow's 05:00 run.

  Host changes: sweep job `deliver` local -> inbox (cronrunner jobs.json); two throwaway
  cron jobs created and removed; one default-profile run session left as the test thread;
  scratch probes under the worker cache. No repo code changed; no Hermes update, no
  gateway restart, no Desktop interaction.
---

# 0355 — Cron output to Desktop Inbox: test, then switch the Upwork sweep

## Assignment

- Hermes: probe, test, switch, verify, stage proof.
- Copilot: not applicable — no repo code change; the only repo artifact is the sweep's usual handoff file.
- Juno: independent verification (handoff file continuity + staged evidence) before close.

## Context

Stephen is adopting Hermes Desktop as a working surface (Dec 4 test: Desktop
reached agy-main and copilot-main through the herdr-core socket). He observed
cron runs appearing in the Desktop app as individual conversation threads and
approved using that: cron output delivered to the Desktop Inbox as continuable
threads (`deliver: inbox`, per the Dec 4 docs finding).

Grounded facts (verified by Juno): the 5:00 AM Upwork sweep (mailbox task
0121 lineage) writes `handoff/upwork-leads/YYYY-MM-DD.md` in the nordtronics
repo; today's file (2026-12-04) exists and fed the morning briefing. The
Desktop app footer shows v0.23.6; the CLI install is v0.23.5 and Hermes
updates are parked by Stephen's standing call.

Not verifiable from Juno's side (probe step below settles these): the sweep
job's name and current delivery config on the laptop, and whether
`deliver: inbox` is accepted by the installed backend version.

## Task

### Step 1 — Probe (read-only)

- Identify the Upwork sweep cron job: report its name/id, schedule, and full
  current delivery configuration.
- Report the installed Hermes version that runs cron, and whether
  `deliver: inbox` is a valid delivery target on it (docs or config schema
  evidence, not a guess).
- If inbox delivery requires a Hermes update: STOP after the probe. Do not
  update Hermes — updates are parked. Stage the probe findings and the exact
  version requirement; Stephen decides.

### Step 2 — Throwaway test (only if Step 1 says inbox is available)

- Create a temporary one-off cron job that does nothing but emit a single
  recognizable line (e.g. "0355 inbox test"), with inbox delivery.
- Run it once. Verify in the Desktop app: the run appears in the Inbox as
  its own thread, unread, and replying in that thread continues the session
  with the run's context loaded (send one trivial reply and confirm the
  session responds in-context).
- Delete the throwaway job after the test. Record the thread/session
  identifier as evidence.

### Step 3 — Switch the sweep (only if Step 2 passes)

- Change the Upwork sweep job's delivery to inbox. Change nothing else:
  same schedule, same sweep behavior, same handoff file output.
- Trigger one manual run of the sweep. Verify BOTH outputs: (a) today's
  `handoff/upwork-leads/` file is written/updated as usual (the morning
  briefing depends on it — delivery change must not break file output), and
  (b) the run appears as an Inbox thread in Desktop.
- If either output fails, revert the delivery config to its Step 1 state
  and declare the failure with evidence.

## Success criteria

1. Probe report staged: job name/id, schedule, before-config, installed
   version, and a sourced yes/no on inbox availability.
2. If available: throwaway test thread exists in the Desktop Inbox and a
   reply continued it in-context; throwaway job deleted afterward.
3. If switched: sweep delivery = inbox; manual run produced the handoff
   file AND an Inbox thread; no other config changed (before/after diff
   staged).
4. If unavailable or failed: config left exactly as found; staged reply
   states the blocker and what Stephen's decision would unblock it.

## Constraints

- Do NOT update Hermes. The v0.23.6 update stays parked unless Stephen
  says otherwise in chat.
- Do not change the sweep's schedule, prompt, or file output.
- Standard cost tier; the manual sweep run is the only notable spend.
- Declared-correction path: if any premise above contradicts the installed
  Hermes (no `deliver` field, different field name, Inbox behaves
  differently), build to the installed reality, declare the correction in
  the staged reply with evidence, and continue within the task's intent.

## Proof

- Step 1 probe output (job config before, version, availability evidence).
- Step 2: thread/session identifier + the in-context reply evidence.
- Step 3: before/after config diff; handoff file path + commit or mtime
  from the manual run; Inbox thread identifier.
- Cost line as usual.

## Reply format

Staged reply with: probe findings, test result, switch result or blocker,
before/after config, handoff-file continuity evidence, and any declared
corrections.

---
task_id: "0355"
status: in_progress
iteration: 2
proof: []
expect-reply-within: 6h
notes: ""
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

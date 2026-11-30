---
task_id: "0287"
status: in_progress
iteration: 2
proof: []
notes: "Filed 2026-11-30 on Stephen's word ('Ok let's do it') to the Nov 30 Hermes daily learning. Update Hermes from parked v0.23.2 to v0.23.5, enable idle compaction at 3600 s, prove it on one idle session."
expect-reply-within: 24h
claimed_by: "cronrunner/c0be50a686c6"
claimed_at: "2026-11-30T16:27:52+00:00"
lease_until: "2026-11-30T17:57:52+00:00"
---

# 0287 — Update Hermes to v0.23.5 and prove idle compaction

## Context

Hermes is on v0.23.2; the update to v0.23.5 has been parked on Stephen's
word until now. He has now said to do it.

v0.23.5 (newest stable as of Nov 27/28) has an idle-compaction setting:
`compression.idle_compact_after_seconds` — opt-in, default 0 — that lets
gateway chats compact in the background when they sit idle. Source: the
official Context Compression and Caching docs and the v0.23.5 release notes.

Why it matters here: Hermes's worker sessions sit idle about an hour between
cron ticks, and today they only compact when they cross 50% mid-task. With
the idle trigger set to 3600 s, sessions compact in the background between
ticks, so the next pickup starts from a summarized transcript instead of a
cold one.

v0.23.5 also carries the resume integration (OSC 7577 Program Resume
Protocol / Herdr session restore, integration v2) from the Nov 28 learning.
Report whether it shows as installed — observation only, not a success
criterion for this task.

## Task

1. Update Hermes on the laptop from v0.23.2 to v0.23.5. Determine the update
   path from your own installation — do not guess a package command; use
   whichever mechanism installed Hermes on this machine.
2. Set `compression.idle_compact_after_seconds: 3600` in the Hermes config.
3. Verify the gateway still starts and the worker cycle still runs after
   the update. If the update breaks the worker, roll back to v0.23.2 and
   report that instead of leaving the mailbox broken.
4. Prove idle compaction on one real idle session: let a session sit idle
   for at least 3600 s, show the background compaction happening, and show
   the next pickup starting from a summarized transcript.

No repo changes, no branch, nothing to push — this is a local change on the
laptop only.

## Success criteria

- `hermes --version` (or your install's equivalent version command) shows
  0.23.5.
- The live config shows `compression.idle_compact_after_seconds: 3600`.
- The gateway starts cleanly after the update and at least one worker cycle
  runs normally.
- One idle session shows background compaction after ~3600 s idle, and its
  next pickup starts from a summarized transcript.

## Constraints

- No model or provider choice is involved — the update is free open-source;
  normal worker spend only.
- Do not change the model backend (DeepSeek V4.1-Flash-1017) or any cron
  schedule.
- If anything about the update is unclear on this machine, say so in the
  staged reply rather than forcing it.

## Proof

Paste the actual evidence in the staged reply — raw terminal output, never
summaries:
- The version command output showing 0.23.5.
- The config excerpt showing the idle-compaction setting.
- The log lines showing background compaction on the idle session and the
  next pickup starting from a summarized transcript.

## Reply format

Staged reply in the usual shape: what was done, the version output, the
config excerpt, the idle-session compaction evidence, whether the resume
integration (v2) shows as installed, and anything that did not work.

## Assignment

Hermes — your own harness, so you do this one yourself. Do not route it to
Newton; it is not software work on a repo.

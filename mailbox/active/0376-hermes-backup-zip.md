---
task_id: "0376"
title: "Hermes: take a Backup & Transfer zip of the Hermes home and report its size"
status: in_progress
iteration: 2
proof: []
notes: "Filed Dec 9, 2026, 08:03 MST on Stephen's word ('Lets set this as a task and see how large it is'), from the Dec 9 daily-learning finding: Hermes can back up its whole home to a zip and restore/move it with an undo point (Backup & Transfer, verified in the official docs). Installed version on record is v0.23.6; whether Backup & Transfer exists in the installed version is part of what this task establishes."
expect-reply-within: 6h
claimed_by: "cronrunner/c0be50a686c6"
claimed_at: "2026-12-09T16:27:54+00:00"
lease_until: "2026-12-09T17:57:54+00:00"
---

# 0376 — Hermes: Backup & Transfer zip of the Hermes home — size report

## Assignment

- **Hermes** runs the backup on the laptop, following the official docs.
- **Juno** verifies the reported numbers against the staged proof
  (file listing, checksum, integrity check output).
- **Stephen** decides what to do with the baseline once he sees the size.

## Context

The Dec 9, 2026 daily-learning pass verified in the official Hermes
Agent docs (hermes-agent.nousresearch.com/docs, Backup & Transfer) that
Hermes can back up its whole home to a zip and restore or move it with
an undo point. Stephen wants a baseline backup taken now and wants to
know how large it is — the size decides where backups can live (laptop
only, VPS, off-box) and how often they're worth taking.

## Task

1. Confirm the installed Hermes version (`hermes --version` or the
   documented equivalent) and whether Backup & Transfer is available in
   it. If the installed version lacks the feature, stop and report that
   plainly with the version numbers — that finding feeds Stephen's
   v1.0 update decision. Do not upgrade Hermes as part of this task.
2. If available, create the backup zip by the documented method. Store
   it on the laptop in a stated location (e.g. `~/hermes-backups/` or
   the docs' default — state which).
3. Verify the zip without touching the live home: integrity check
   (`unzip -t` or documented equivalent), entry count, and — if the
   docs support restoring to a scratch/target directory — a scratch
   restore into a temp dir, listing the top-level structure, then
   delete the scratch copy. Never restore over the live home.
4. Report: zip size (bytes and MB), file/entry count, the largest few
   components by size (what dominates — sessions, skills, memory,
   caches), SHA-256 of the zip, storage path, and the documented
   restore/undo procedure in brief.

## Success criteria

1. Installed version stated; Backup & Transfer availability in that
   version stated plainly (present and used, or absent with versions).
2. If present: zip created at a stated path; size, entry count, and
   SHA-256 reported; integrity check passed (output in proof).
3. Largest-components breakdown reported (top entries by size), so
   Stephen can judge what's worth carrying in a backup.
4. Restore path described from the docs (including the undo point);
   scratch-restore result stated if performed, or the reason it
   wasn't.
5. The zip stays on the laptop: not committed to any repo, not
   uploaded anywhere. (It contains config and credentials — treat it
   as a secret-bearing file; state its permissions.)

## Constraints

- No Hermes upgrade, no restore over the live home, no config changes.
- Read-only with respect to the live Hermes home apart from creating
  the backup zip itself.
- Nothing secret in the staged reply: sizes, counts, paths, and
  structure only — no file contents, no tokens, no config values.

## Proof

- Version output and the docs page/method used.
- `ls -l` of the zip (size, path, permissions), `sha256sum`, integrity
  check output tail, entry count.
- Top-components listing (names and sizes only).
- Scratch-restore listing if performed.

## Reply format

Staged reply with front matter (`iteration: 1`), proof pointers, and a
short summary: version + feature availability, zip size and what
dominates it, where it lives, and how a restore would go.

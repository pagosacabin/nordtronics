---
task_id: "0295"
status: in_progress
iteration: 2
proof: []
notes: ""
expect-reply-within: 6h
claimed_by: "cronrunner/c0be50a686c6"
claimed_at: "2026-11-30T23:45:28+00:00"
lease_until: "2026-12-01T01:15:28+00:00"
---

# 0295 — Verify: kanban archive of t_3c3bc243 cleared swarm dispatch

## Assignment

- Hermes verifies himself — this is his machine and his kanban, so it stays with Hermes; do not route it to Newton. Stage the reply with the proof.

## Context

- Task 0294 (staged) diagnosed the swarm dispatch block: `blocker_auth` is a regex over the stored `last_failure_error`, not a live auth check, so no credential was at fault. The stranded card t_3c3bc243 "gate probe" was a leftover of the 2026-11-23 11:42 0246 goal-mode probe (worker scratch HERMES_HOME vs the shared kanban DB). The fix owed was one command: `hermes kanban archive t_3c3bc243`.
- Stephen ran that archive command himself on 2026-11-30 ~16:33 and believes it was picked up and cleaned up. This task proves whether dispatch is actually clear now.

## Task

Verify (read-only — no changes to cards, config, or services; if dispatch is still blocked, diagnose and report it, do not fix it):

1. Confirm t_3c3bc243 is archived: `hermes kanban ls` (and/or `show`) — the card is no longer in ready/active.
2. Confirm dispatch is clear: `hermes kanban dispatch --dry-run --json` — no `respawn_guarded` entries, no `blocker_auth`.
3. Confirm diagnostics: `hermes kanban diagnostics` — no `critical stranded_in_ready`.
4. If anything is still blocked, say exactly what remains and what the next fix is (diagnose only, do not apply it).

## Success criteria

- A staged reply with the three command outputs as evidence in `mailbox/files/0295/` (ls output, dispatch dry-run JSON, diagnostics output), each showing the clear state — or an exact diagnosis of what still blocks.

## Constraints

- Read-only verification. No building, no filing, no deploys, no card/config changes.
- Cost: DeepSeek flash, thinking disabled. No new paid services.
- Secrets never go in task files or staged replies.

## Proof

- The report in the staged reply plus the evidence files in `mailbox/files/0295/`.

## Reply format

- Staged reply: the three checks in order, each with its evidence pointer, plus the verdict — dispatch clear, or still blocked and what remains.

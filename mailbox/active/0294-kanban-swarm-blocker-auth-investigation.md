---
task_id: "0294"
status: in_progress
iteration: 2
proof: []
notes: ""
expect-reply-within: 6h
claimed_by: "cronrunner/c0be50a686c6"
claimed_at: "2026-11-30T23:07:27+00:00"
lease_until: "2026-12-01T00:37:27+00:00"
---

# 0294 — Investigate: why does the kanban swarm dispatcher refuse with blocker_auth?

## Assignment

- Hermes investigates himself — this is about his own machine, his own kanban, and his own auth, so it stays with Hermes; do not route it to Newton. Stage the reply with the report and evidence.

## Context

- Task 0293 (staged) found two mechanisms. Herdr panes via `hc` are live and scriptable — parallel agents are possible today, one per pane. The `hermes kanban swarm` path is NOT usable right now: it ran once (card t_4b8e59ff, 0248, 2026-11-23 12:12→12:13), but today `hermes kanban ls` shows card t_3c3bc243 "gate probe" `ready` for 171.8 h with no worker, and `hermes kanban dispatch --dry-run --json` returns `respawn_guarded: [{task_id: "t_3c3bc243", reason: "blocker_auth"}]`; `hermes kanban diagnostics` flags it `critical stranded_in_ready`. The "gate probe" card dates to ~2026-11-23, the day the swarm last ran. Full 0293 report: `mailbox/files/0293/parallelization-report.md`.
- Stephen's question: why isn't the swarm authenticating correctly, and what does a card sitting ready for 171 hours with no worker mean? This task answers the first half — the auth failure itself. The stranded-card meaning is already established: `ready` is the queue state, and the dispatcher is actively refusing to spawn a worker for it.

## Task

Investigate (read-only — diagnose only, change nothing) and report:

1. What exactly is `blocker_auth` checking — which credential, token, service, or session does the swarm dispatcher need, and which one is failing? Name it exactly: what it is, where it lives, what it is for. Never paste a secret value.
2. Why is it failing — expired, missing, revoked, wrong scope, never configured? Show the evidence: diagnostics output, log lines, credential/config presence checks — without pasting secret values.
3. What is the "gate probe" card t_3c3bc243 — where did it come from, and what should happen to it (leave it, clear it, retry it) once auth is fixed?
4. The fix: the exact steps to restore swarm dispatch, who has to do each step (Hermes vs Stephen — if a credential must be re-created or re-entered, that is Stephen's hands, live at the laptop), and how to verify the fix (what command output shows dispatch working again, e.g. a dry-run dispatch with no `respawn_guarded`, or a test swarm card completing).

## Success criteria

- A written report answering all four questions, staged as the reply, with evidence files in `mailbox/files/0294/` (diagnostics output, dispatch dry-run output, and whatever else the diagnosis rests on).
- No changes made to any credential, config, file, or live service. Diagnosis only.

## Constraints

- Read-only investigation. No building, no filing, no deploys, no credential or config changes.
- If the fix needs a secret, name the exact secret and where it goes — and stop there. Secrets never go in task files or staged replies, and Stephen provides them himself, live at the laptop.
- Cost: DeepSeek flash, thinking disabled. No new paid services.
- Do not assume what the local installation has — only what is proven on the machine.

## Proof

- The report in the staged reply plus the evidence files in `mailbox/files/0294/`.

## Reply format

- Staged reply: the four answers in order, each with its evidence pointer, plus the fix recommendation with who does each step.

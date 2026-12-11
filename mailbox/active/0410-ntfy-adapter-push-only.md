---
task_id: "0410"
status: in_progress
iteration: 2
expect-reply-within: 6h
proof: []
notes: "Filed Dec 11, 2026, 07:24 MST on Stephen's 'Lets do it' to the daily-learning finding: Hermes native ntfy adapter, push-only mode for cron alerts. Context: Dec 7 topic leak via public repo; current publishers read the rotated topic from /home/astroboy/.hermes/ntfy-build-topic.txt via ~/.hermes/bin/ntfy-build-publish. Topic names never enter repo/task files."
---

# 0410 — Hermes native ntfy adapter, push-only (version check + adopt if available)

## Assignment
- Hermes: version check, configuration, proof.
- Nova: not required (config/docs task, open lane).
- Stephen: decides the v1.0.2 update question if the adapter needs it.

## Context
Daily learning Dec 11, 2026: the Hermes Agent framework ships a native ntfy adapter with a push-only mode for cron alerts. Push-only narrows exposure vs the current hand-rolled publish path. Laptop Hermes is v0.23.6; newest stable is v1.0.2 (Dec 10, 2026). The v1.0.0 unattended-turn guard (refusing merges/releases/pushes to main in self-started turns) is why the update is parked: it could block the cronrunner's mailbox main-branch pushes unless allowlisted. Stephen approved pursuing the adapter Dec 11, 2026.

## Task
1. Version check: does the installed v0.23.6 include the native ntfy adapter with push-only mode? Answer from the installed code/docs on the laptop, not from upstream docs alone. Name the exact config surface (file, keys) if present.
2. If present in v0.23.6: configure push-only publishing for the cron/task-close alerts, reading the topic from the existing private staged file (never hardcode, never write the topic name into any repo file). Keep the existing publishers working until the adapter path is proven; then switch the task-close/build notifications to the adapter and retire or keep the shell publishers as fallback — state which and why.
3. Proof: send one test notification through the adapter path to Stephen's phone topic and record the ntfy receipt (message id + timestamp) in the staged reply. Stephen confirms receipt on his phone; that confirmation gates close.
4. If the adapter is NOT in v0.23.6: do not update. Report exactly what v1.0.2 changes for the mailbox loop: the unattended-turn guard's allowlist mechanism (config keys), whether mailbox main-branch pushes can be allowlisted, and the smallest safe update path. Stephen decides the update separately.

## Success criteria
- Version question answered from installed code with the config surface named.
- Either: adapter push-only live with a receipt-proven test notification and old path disposition stated; or: a precise v1.0.2 allowlist report Stephen can decide on.
- No topic name appears in any repo file, task file, or staged reply.

## Constraints
- No Hermes update in this task under any outcome.
- Secrets/topics stay in Stephen's staged private files; read at runtime only.
- Cost: off-peak guard applies as usual.

## Proof
- Staged reply with: version-check evidence (command output pointer), config diff summary (no secret values), ntfy receipt id + timestamp for the test notification (or the allowlist report).
- Stephen's phone receipt confirmation closes it.

## Reply format
Standard staged reply: task number, what was found, what changed, proof pointers, notes.

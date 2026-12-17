---
task_id: "0449"
status: in_progress
expect-reply-within: 6h
claimed_by: "worker-B"
---

# 0449 — Adopt protocol 1.7.0: seat onboarding + proof bar

## Assignment
- Hermes: fold draft into mailbox/README.md as protocol 1.7.0, feed onboarding packet to every seat pane, collect acks.
- Seats: read packet, ack one line naming lane + current task.
- Juno: verify README on origin + acks before close.

## Context
Stephen Dec 17, 2026: workers held to a standard nobody showed them. Draft approved and in repo: `mailbox/files/protocol/protocol-1.7-draft.md`, commit 917ec12. Dec 16 evidence: untracked grill doc claimed committed, screenshots claimed absent, review of nonexistent branch, TPU kernel claimed QUEUED never existed.

## Task
1. Fold draft into `mailbox/README.md`, bump protocol to 1.7.0, keep 1.6.0 depends-on gate.
2. Feed onboarding packet (protocol, crew map, lane, proof bar, escalate rules) to Graphics, Architecture, Security, OpenCode, Newton, Nova panes. Verify pane IDs live.
3. Each seat acks one line: lane + current task. Record acks in `mailbox/files/0449/seat-acks.md`.
4. Commit + push; staged reply with proof pointers, cost line, defects declared.

## Success criteria
- README 1.7.0 on origin; every live seat acked in committed file; no seat left un-onboarded without declared reason.

## Constraints
- No secrets/topic names in repo/task/staged. Free models for cron; interactive Hermes drives panes.
- Proof bar applies to this task itself: committed = pushed + verified.

## Proof
- README commit SHA on origin, seat-acks.md path, pane IDs verified live.

## Reply format
Staged reply: README SHA, acks per seat, defects, cost.

---
task_id: "0418"
status: in_progress
iteration: 2
proof: []
expect-reply-within: 6h
notes: ""
claimed_by: "cronrunner/c0be50a686c6"
claimed_at: "2026-12-14T18:15:34+00:00"
lease_until: "2026-12-14T19:45:34+00:00"
---

# 0418 — Update Hermes to v1.0.3

## Assignment
- Hermes: update, verify, stage proof.
- Nova: peer review not applicable (no repo code change).
- Juno: independent verification before close.

## Context
Stephen approved Dec 14, 2026: update crew from v1.0.2 stable to v1.0.3 (shipped Dec 12; headline: /goal waiting-on-you auto-recheck ~2/5/10 min). Two-wide mailbox workers (0412) and cronrunner profile must survive the update.

## Task
1. Record before-state: version, profiles, cron jobs, worker config.
2. Update to v1.0.3 by the documented path.
3. Verify: version reports 1.0.3; cronrunner tick runs; mailbox pickup still claims; interactive session starts; Desktop Inbox delivery (0355) still works.
4. If anything breaks: roll back to v1.0.2 and stage the failure with evidence. Do not leave the crew half-updated.

## Success criteria
- Version 1.0.3 live, all profiles/jobs intact, one pickup cycle observed clean, or clean rollback with evidence.

## Constraints
- No provider/router config changes in this task (0416 owns that).
- Standard cost tier. Secrets never in task/staged files.

## Proof
- Before/after version output, job list diff, pickup-cycle evidence, cost line.

## Reply format
Staged reply: before/after, verification results, any declared corrections.

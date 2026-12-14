---
task_id: "0419"
status: in_progress
iteration: 2
proof: []
expect-reply-within: 6h
notes: ""
claimed_by: "worker-B"
---

# 0419 — Roll Desktop Inbox delivery to remaining cron jobs

## Assignment
- Hermes: inventory, switch, verify, stage proof.
- Nova: peer review not applicable (config only).
- Juno: independent verification before close.

## Context
0355 proved deliver: inbox and switched the Upwork sweep only. Stephen approved Dec 14, 2026: roll quasi-interactive inbox delivery to the remaining cron jobs, so each cron run lands in the Hermes Desktop Inbox as a continuable thread, and questions/blockers surface there. Sequence after 0418 (v1.0.3 update) so delivery is verified on the new version.

## Task
1. Inventory every cron job: name, schedule, current delivery config.
2. Switch each job to deliver: inbox, one at a time, verifying after each: run produces its normal output AND an Inbox thread. Revert any job whose output breaks; declare it.
3. Exclude nothing silently: jobs that cannot take inbox delivery are listed with the reason.
4. Confirm a question/blocker from a cron run surfaces in its Inbox thread (the 0355 continuation behavior).

## Success criteria
- Every cron job either delivers to Inbox verified, or is listed with a sourced reason it cannot. No job output broken.

## Constraints
- Do not change schedules, prompts, or file outputs. Delivery config only.
- Standard cost tier. Secrets never in task/staged files.

## Proof
- Before/after config per job, thread identifiers, output-continuity evidence, cost line.

## Reply format
Staged reply: job table before/after, verification per job, exceptions with reasons.

## Amendment (Stephen, Dec 14, 2026)
Alert path required: Stephen must learn a question is waiting without watching the Desktop. 0355 delivery alone does not alert Juno or Stephen's phone. Add: when a cron run surfaces a question/blocker in its Inbox thread, also fire an ntfy ping (existing task topic via VPS script) naming the job and thread, so Stephen knows to go answer it. Verify with one test question end to end: thread appears, phone pings, reply continues session.
Either alert path satisfies Stephen (Dec 14): ntfy phone ping, or a mailbox marker Juno's 30-min watch picks up and relays. Prefer whichever Hermes can prove end to end; both is fine.

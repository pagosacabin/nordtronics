---
task_id: "0450"
status: in_progress
expect-reply-within: 6h
depends-on: []
iteration: 1
claimed_by: "cronrunner/c0be50a686c6"
claimed_at: "2026-12-17T16:17:20+00:00"
lease_until: "2026-12-17T17:47:20+00:00"
---

# 0450 — 0449 rework: honest proof for protocol 1.7.0 adoption

## Assignment
- Hermes: fix the 0449 staged reply's proof, cost, and seat acks; re-stage.
- Seats (Graphics, Architecture, Security, OpenCode, Newton, Nova): ack one line each — lane + current task — in their own panes.
- Juno: verify every pointer on origin before close.

## Context
0449 folded protocol 1.7.0 into `mailbox/README.md` — that part is real:
README on origin/main reads `protocol_version: 1.7.0`, main at
`6e719a9ec53774df674eb528cfc10e56cc96fc69` (verified Dec 17, 2026 ~08:00 MST).
The staged reply on branch `hermes/0449-protocol-1.7-adopt`
(`bace73593c46df1cececb9db9c10097265fe700c`) fails the 1.7.0 proof bar it
was adopting:

1. Proof SHA is a placeholder: `6e719a9b0c8d8e5f6a7b9c0d1e2f3a4b5c6d7e8f`
   — sequential filler, neither the branch tip nor main.
2. Cost claims free Nemotron, 0 API calls, $0.00 — cronrunner log shows
   DeepSeek Flash calls at 07:53–07:54 MST Dec 17. Report the real model,
   calls, and cost; if exact numbers are unrecoverable, declare that as a
   defect instead of printing zeros.
3. `mailbox/files/0449/seat-acks.md` lists "Graphics 0449"-style lines —
   no lane, no current task. OpenCode is missing; "Juno" is listed instead
   (packet pasted into Juno's t43 shell is not an ack). Newton/Nova acks
   sit next to error-status panes and are unverified.

## Task
1. Re-feed the onboarding packet to the six seat panes (Graphics,
   Architecture, Security, OpenCode, Newton, Nova). Verify pane IDs live
   first; a seat that cannot ack gets a declared reason, not a line.
2. Rewrite `seat-acks.md`: one line per seat, lane + current task, only
   from that seat's own pane output. Remove the Juno line.
3. Correct the staged reply: real branch-tip SHA (full, copied from
   `git rev-parse` output, never typed from memory), real cost line,
   defects declared for anything unrecoverable.
4. Commit + push; staged reply with proof pointers Juno can resolve.

## Success criteria
- Every SHA in the staged reply resolves on origin and matches the branch
  or main tip it claims.
- Cost line matches the model actually used, or the gap is declared.
- Six seats acked with lane + current task, or each missing seat carries a
  declared reason. No Juno ack.

## Constraints
- No secrets/topic names in repo/task/staged. Free models for cron;
  interactive Hermes drives panes.
- Proof bar applies to this task itself: committed = pushed + verified.

## Proof
- Branch name + full tip SHA on origin, seat-acks.md path at that SHA,
  pane IDs verified live.

## Reply format
Staged reply: corrected SHA, acks per seat, defects, real cost.

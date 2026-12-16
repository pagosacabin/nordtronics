---
task_id: "0445"
status: inbox
iteration: 1
proof: []
expect-reply-within: 6h
notes: ""
---

# 0445 — Diagnose worker stall / parallel pickup (Stephen, Dec 16 12:18 MST)

## Evidence (git commits, MST)
- 0441 claimed worker-B 09:24, zero progress commits by 12:16 (2h52 silent). 0441 depends on 0440 + Architecture seat 0444, so claim was premature.
- 0444 filed 10:21, never picked up by 12:16.
- 0440 progress bursts 09:12 / 10:06 / 10:46, silent since.
- 0443 pickup 10:46, progress 11:08, silent since.
- 0442 claimed worker-B 11:14, claim only.

## Task
Hermes: diagnose with Juno. Why worker-B silent on 0441? Why dependency-blocked tasks claimed ahead of unblocked 0444? Why progress in ~45min bursts vs continuous?
Fix: dependency-aware pickup (blocked tasks don't consume worker), fan-out to seats on pickup, progress heartbeat commits. Release 0441/0442 claims back to inbox if blocked, pick up 0444 next.
Report root cause + fix applied + proof (pane/log pointers, claim moves).

## Addendum Dec 16 13:05 MST (Stephen approved)
- Add `depends-on: [task-ids]` front-matter field to task spec + pickup gate: tasks whose dependencies are not staged/closed stay in inbox, never claimed.
- Release 0441 claim back to inbox with depends-on [0440, 0444].
- 0444 now claimed worker-B; 0442 staged thin, verify separately.

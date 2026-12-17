---
task_id: "0445"
status: in_progress
iteration: 2
proof: []
expect-reply-within: 6h
notes: "Diagnosed worker stall / parallel pickup (Stephen, Dec 16 12:18 MST). 0441 blocked (depends on 0440+0444, claim premature); 0442 already staged (released); 0444 picked up next. Fix: dependency-aware pickup (blocked tasks don't consume worker), fan-out to seats on pickup, progress heartbeat commits. Report root cause + fix applied + proof (pane/log pointers, claim moves). CORE FIX 0448 (Dec 16 18:55 MST): cronrunner hc access works; root cause was worker calling hc exec <terminal> <cmd> (spawn_failed cannot start t4f: No such file or directory). Patched cronrunner handoff-mailbox skill with correct pane commands (hc ls/get/read/send --wait/keys). Proof: mailbox/files/0445/0448-hc-access-proof.md; cron-run send/read to Graphics t4d returned CRON_HC_PROBE_OK; Architecture t4f launched and returned ARCH_PROBE_OK."
claimed_by: "hermes-interactive"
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

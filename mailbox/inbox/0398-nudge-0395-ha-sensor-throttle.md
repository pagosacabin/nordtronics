---
task_id: "0398"
status: superseded
iteration: 1
auto-nudge-for: "0395"
proof: []
notes: "Auto-nudge from hermes-outbox-watch 2026-12-10 01:42 MST run: 0395 went stale with no staged reply. Timing guard from 0395 still applies: do not reflash mid-R0-capture; if the overnight capture is still running, declare that and stage a status update instead of reflasing. Superseded 2026-12-10 by the worker: 0395 is NOT done and stays in inbox — its R0 capture completed at 21:58 MST (r0_baseline=61.0679) and the overnight baseline it exists to serve is still running, so reflashing now would truncate the very graph this change is for. hold_until is set on 0395 until after the morning read."
---

# 0398 — Nudge: Throttle HA-facing propane sensors to 10 s publish

auto-nudge-for: 0395

expect-reply-within: 6h

Task 0395 ("Throttle HA-facing propane sensors to 10 s publish") went stale 0.4h past its reply window with no outbox reply; send a status update or the reply now. Per 0395's own constraint, do not reflash mid-capture — if tonight's R0 capture is still running, declare that in your status update and let the capture proceed on current firmware.

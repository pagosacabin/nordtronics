---
task_id: "0395"
status: in_progress
hold_until: "2026-12-10T07:00:00-07:00"
iteration: 2
proof: []
notes: "Stephen decision Dec 9, 2026, 19:21 MST: slow HA-facing sensors to 10s cadence (recorder load: 1 Hz ≈ 86k rows/day for Rs alone, flagged by Hermes in 0390). Rig adopted in HA Dec 9 (0390 closed verified): propane-bench-test-32, 26 entities, Rs history live. Tonight: stove closed ~21:30, clean-air R0 capture + arm under 0377 — this change must not disturb that path."
expect-reply-within: 6h
claimed_by: "cronrunner/7aff6948c2c1"
claimed_at: "2026-12-11T13:52:00+00:00"
---

# 0395 — Throttle HA-facing propane sensors to 10 s publish

## Assignment
- Hermes: YAML change + reflash + verification; stage proof.
- Juno: verifies entity cadence in HA history + alarm-logic invariance from staged proof.
- Stephen: none required (bench rig; reflash authorized by this task's filing at his direction).

## Context
The rig publishes HA-facing sensors at 1 Hz. Recorder cost is ~86k rows/day for Rs alone, more with A0 channels. Stephen chose a 10 s HA-facing cadence over recorder exclusions. The alarm itself is on-device (0377.1: 20 s averaging, trip 55% of R0, latch, hysteresis) — its internal sampling must stay fast; only the HA publish rate changes.

## Task
1. **Throttle publish, not sampling.** In `propane-377-alarm.yaml`, HA-facing sensor entities (Rs, A0, A0-averaged, and any 1 Hz publishers — declare the list) publish at 10 s (throttle/heartbeat filters or publish-interval mechanism of your choice; declare it). Internal ADS1115 sampling + alarm averaging unchanged.
2. **R0 path check.** Confirm tonight's R0 capture/arm path (native API reads) still gets the resolution it needs after throttling; if R0 sampling rode the throttled publish, keep an unthrottled internal path for it and declare how.
3. **Reflash + verify.** Flash, confirm device reconnects to HA (26 entities, 0 unavailable), Rs history cadence ≈10 s (median gap 9–11 s over ≥5 min), recorder row rate drops ~10×.
4. **Alarm invariance.** Logic diff or injection re-test proving trip/reset/latch behavior unchanged (0377.1 parameters identical: 55% trip, 20 s averaging, 75% reset, 60 s re-sound, fault guard).

## Success criteria
1. HA history shows ~10 s cadence on throttled entities; 26/26 entities live.
2. Alarm logic parameters byte-identical in effect; injection or diff proof staged.
3. R0 capture path confirmed unstarved for tonight's 21:30 clean-air window.
4. No resets/brownouts introduced (uptime + reset count reported).

## Constraints
- Bench rig only; no HA config changes. Complete before 21:30 MST if possible so tonight's baseline runs on the final cadence; if not possible, declare and let R0 capture proceed on current firmware (do not reflash mid-capture).
- Secrets never in task files or staged replies.

## Proof
YAML diff (publish-related hunks), HA history cadence numbers, entity table, alarm-invariance evidence, uptime/reset report.

## Reply format
Standard staged reply with proof pointers.

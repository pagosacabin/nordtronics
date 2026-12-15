---
task_id: "0428"
status: in_progress
iteration: 2
proof: []
expect-reply-within: 24h
notes: ""
claimed_by: "worker-B"
---

# 0428 — Propane rig breadboard → protoboard (mobile build; baseline after)

## Assignment
- Hermes: prepare build package (layout, parts, wiring map); Stephen solders/builds at bench.
- Reviewer: OpenCode covers review seat.
- Juno: verification against 0377 iteration-10 circuit.

## Context
Stephen Dec 15, 2026 lifted the propane hold for this rung. His sequence: breadboard proved circuit (0377 iteration 10: alarm logic + hysteresis work, Dec 11 trip was bench inject), now solidify onto protoboard so the rig is stable and mobile; baseline (S_air clean vs combustible) comes after, at the tank. Baseline may later require a resistor/divider change — protoboard must allow component swaps. Rig currently disarmed, off since Dec 13. Thresholds derived/unverified (warn ~10% LEL, alarm ~25% LEL); Stephen holds final arming call. No gas work without his protocol and presence.

## Task
1. Protoboard layout from the iteration-10 circuit: placement, wiring map, power, sensor mounting with airflow, test points (A0/ADS raw, supply rails).
2. Parts list from on-hand stock first; flag anything missing (no purchase without Stephen).
3. Bench verification procedure post-build: power-up checks, raw readings in clean air, hysteresis re-check via inject, mobility check.
4. Explicitly carry forward open calls (temp compensation vs fixed R0, R0 display) as post-baseline decisions, not build blockers.

## Success criteria
- Build package Stephen can solder from directly; verification steps with expected readings stated in advance.

## Constraints
- No arming, no gas testing in this task. Standard cost tier.

## Proof
- Layout + wiring map + parts list staged; photo of built board when Stephen builds.

## Reply format
Staged reply: package contents, missing parts if any.

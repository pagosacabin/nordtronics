---
task_id: "0405"
status: in_progress
iteration: 2
proof: []
notes: "Stephen direction Dec 10 2026 10:04 MST: find the alert point BEFORE the explosive range — alert before it gets explosive, not as it is explosive. Current trip (0.55 x R0) is empirical and uncalibrated. Propane LEL = 2.1% (21,000 ppm); detector practice: warn at 10% LEL (~2,100 ppm), alarm by 25% LEL (~5,250 ppm). Bench facts: R0 61.07 kOhm (Dec 9 21:58 MST), MQ-6 on A0 via 100k/100k divider, rig ~6 ft from wood stove; Dec 10 tank-change release + stove smoke pulled Rs/R0 only to ~0.85 (real nuisance data point)."
expect-reply-within: 6h
claimed_by: "worker-B"
---

# 0405 — LEL calibration: map Rs/R0 to %LEL, two-stage warn/alarm

## Assignment
- Hermes: datasheet curve extraction, ppm/%LEL mapping for THIS rig's divider, firmware two-stage thresholds + HA %LEL entity, bench verification protocol. NO real-gas tests without Stephen present — protocol first, Stephen approves method, then tests run with him at the bench.
- Juno: verify the math independently (curve extraction vs datasheet, divider math vs measured R0), vet the gas-test protocol for safety before Stephen sees it.
- Stephen: approves gas-test method; present for all real-gas bench work; final threshold call.

## Context
0377 proved the alarm logic (trip 0.55×R0, latch, hysteresis) but the threshold is empirical — nobody knows what concentration 0.55×R0 represents. A propane alarm must warn BEFORE the explosive range: LEL 2.1% = 21,000 ppm; warn at 10% LEL (2,100 ppm), alarm at 25% LEL (5,250 ppm). The MQ-6 datasheet gives a sensitivity curve (Rs/Ro vs ppm for propane/LPG), but its Ro is defined under datasheet test conditions (specific load resistance, 1,000 ppm reference conventions vary by revision) — the curve must be re-anchored to this rig: 100k/100k divider, clean-air R0 61.07 kΩ measured, sensor ~6 ft from a wood stove (smoke is the known interferent; Dec 10 tank-change + smoke event = Rs/R0 ~0.85 nuisance data point).

## Task
1. **Curve extraction.** From the MQ-6 datasheet (Hanwei, current revision — cite revision/date): digitize the propane sensitivity curve (Rs/Ro vs ppm, log-log). State the datasheet's Ro definition and test circuit (load resistance RL, Vc, VH) exactly.
2. **Re-anchor to this rig.** Convert: our measured quantity is Rs (from divider voltage with RL = 100 kΩ effective — verify against the actual divider topology on the bench rig and state it). Derive ppm as a function of Rs/R0_clean-air for THIS rig, with the re-anchoring math shown. Cross-check: where does the current 0.55 trip land in ppm and %LEL? Where does the Dec 10 tank-change event (Rs/R0 ~0.85) land? Both numbers stated with uncertainty bounds from curve-reading tolerance.
3. **Two-stage thresholds.** Warning stage at 10% LEL, alarm stage at 25% LEL, expressed as Rs/R0 fractions for this rig. Warning = distinct HA state + softer on-device indication (LED pattern / short chirp); alarm = existing 0377 latch behavior. Both fractions HA-tunable like the 0377 tunables; defaults from the curve math. Rate-of-change consideration: state whether a fast-rise warning (e.g., Rs/R0 falling >X%/min) is warranted by the curve shape, with numbers — Stephen decides.
4. **HA %LEL entity.** Publish estimated %LEL (from the mapping) as an HA sensor, clearly labeled estimated/uncalibrated until bench verification completes. 0396 card gains the %LEL readout (coordinate with 0396's staged card; small amendment, no redesign).
5. **Bench verification protocol (Stephen approves before any gas).** Metered releases: known-volume enclosure or measured-flow method producing calculable ppm steps bracketing 10% and 25% LEL equivalents at safe absolute concentrations (target steps well under LEL in open bench air; enclosure volume math shown). Safety bounds: maximum release quantity, ventilation, no ignition sources, stove cold/off during tests, abort criteria. Each step: predicted Rs/R0 from the mapping vs measured; acceptance = measured within stated tolerance band, else curve re-anchor corrected and re-verified. NO test runs without Stephen present and method approved in chat first.
6. **Interferent check.** With thresholds set from the curve, re-evaluate the stove-smoke nuisance margin: worst observed smoke-only dip (Dec 9–10 data) vs the 10% LEL warning fraction. If smoke alone can cross the warning fraction at 6 ft placement, state the placement guidance numerically (distance or re-baseline requirement) rather than weakening thresholds.

## Success criteria
1. Mapping delivered with math shown; Juno's independent recomputation agrees within stated tolerance.
2. Current 0.55 trip and the tank-change event both located in ppm/%LEL with uncertainty bounds.
3. Two-stage thresholds implemented as tunables; %LEL entity live in HA labeled estimated.
4. Bench protocol approved by Stephen, executed with him present; measured vs predicted within tolerance at both bracket steps, or mapping corrected and re-verified.
5. Smoke-nuisance margin stated numerically against the warning threshold.
6. Final claim the rig can honestly make, in one sentence (e.g., "warns at ~10% LEL ±X, alarms at ~25% LEL ±Y, bench-verified") — no stronger than the evidence.

## Constraints
- Safety: no real-gas work without Stephen present + approved method. No test may produce a flammable mixture in open room air — enclosure math must show concentrations stay below 25% LEL at the sensor with the release quantities used, and total released quantity stays trivially small.
- Start small: curve math and firmware stages first (no gas), protocol second, gas last.
- Bench rig only; final-install placement guidance is an output, not a change in this task.
- Cost: standard tier; no purchases (any needed parts named for Stephen's call).

## Proof
Datasheet citation + digitized curve data, mapping math (worked, with rig divider values), threshold table, HA entity evidence, approved protocol text, bench test logs (predicted vs measured per step), final honest-claim sentence.

## Reply format
Staged reply in two beats: (1) mapping + thresholds + protocol for Stephen's approval (stage before any gas work); (2) after bench verification, final staged reply with test evidence. Front matter per protocol (status, iteration, proof, notes).

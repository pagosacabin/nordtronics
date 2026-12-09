---
task_id: "0377"
title: "Propane alarm logic: empirical threshold + latch-until-acknowledged"
status: in_progress
iteration: 2
filed_by: juno
filed_at: "2026-12-09T09:12:00-07:00"
expect_reply_within: 6h
proof: []
notes: "Stephen decided 2026-12-09 09:11 MST: empirical threshold + latch until acknowledged (Juno recommendation, Hermes lean). Supersedes the old 2.50 V convention."
claimed_by: "cronrunner/c0be50a686c6"
claimed_at: "2026-12-09T16:45:23+00:00"
lease_until: "2026-12-09T18:15:23+00:00"
---

# 0377 — Propane alarm logic: empirical threshold + latch-until-acknowledged

## Assignment

- **Hermes:** implement and bench-prove the alarm logic below on the rung-2b rig (ESP32 DevKit V1, ADS1115 @ 0x48 on GPIO21/22, MQ-6 on A0 through the 100k/100k divider, LED GPIO25, buzzer GPIO26 via 100 Ω).
- **Nova:** no review needed (bench firmware, open lane — generic review only if Hermes wants a second pair of eyes).
- **Juno:** verify staged proof; spec owner for the threshold/latch decisions recorded here.

## Context

Stephen's decision (Dec 9, 2026, 09:11 MST, on Juno's recommendation and Hermes's lean): the propane alarm ships with an **empirical threshold** derived from the settled clean-air baseline, and it **latches until acknowledged**. The old 2.50 V convention is retired. Rationale: there is no calibration gas on the bench, so no honest Rs/R0 ratio exists; and a propane alarm that silences itself when the reading dips has failed at its one job.

Standing facts this builds on:

- MQ-6 live on A0, Rs ≈ 50–58 kΩ and climbing at last report; burn-in running since Dec 8, 2026, 12:35 MST (24 h mark ≈ Dec 9, 12:35 MST).
- Buzzer is a passive 5V piezo (Same Sky CPI-2316-5-85T) — alarm must drive a tone, not a level. Rung 1b proved LED + buzzer.
- Unused ADS1115 channels A1/A2/A3 were floating at ~0.55 V. Parking rule (Dec 5): park unused channels with 10 kΩ to GND or they drift into false alarms.
- The buzzer and LED must fire on-device whether or not WiFi or Home Assistant are up.

## Task

1. **Establish the settled baseline.** From the burn-in log, determine when Rs has settled (define settled explicitly, e.g. drift < 5% over a rolling 4 h window in clean air) and record the settled clean-air Rs value with the evidence. If it has not settled yet, say so and state what remains.
2. **Alarm threshold:** alarm when the averaged Rs falls below **55% of the settled baseline** (starting value; see tunables). Averaging window **20 s** (starting value) so single-sample spikes (the 42 kΩ dips seen in rung 2b) cannot trip it.
3. **Latch policy:** once tripped, the alarm **latches**. Buzzer tone + LED continue until acknowledged. Acknowledgement requires BOTH an explicit ack action AND Rs recovered above **75% of baseline** (reset hysteresis); an ack while gas is still present silences nothing permanently — if Rs is still below the reset level, the alarm re-sounds after a 60 s quiet period. Ack surfaces: Home Assistant entity/button AND a physical ack input on the device if a spare GPIO/button is available (name what you used; if none, HA-only ack is acceptable for this rung, with the on-device ack noted as a follow-up).
4. **Tunables exposed to Home Assistant:** threshold fraction, averaging window, reset fraction. Defaults as above; values persist across reboot (NVS/ESPHome globals with restore).
5. **Park A1/A2/A3** with 10 kΩ to GND before the alarm logic goes live, and show the parked channels reading ~0 V.
6. **Autonomy:** alarm path (sensor → threshold → buzzer/LED) must work with WiFi down and HA down. Prove it by test, not assertion.
7. **Sensor-fault guard:** if A0 reads open/short/out-of-plausible-range (e.g. Rs pinned at rail or divider fault), raise a distinct fault indication (different LED pattern / HA fault entity), never a silent pass.

## Success criteria

- Settled baseline value stated with the burn-in evidence behind it (log excerpt or summary statistics), or an explicit "not settled yet" with the remaining condition.
- Bench proof of the full logic by simulated Rs steps (resistor substitution or equivalent): below-threshold sustained → alarm; spike-only → no alarm; ack while still below reset → re-sound after quiet period; ack after recovery → clear. Each case shown in the log with timestamps.
- Parked channels A1/A2/A3 read ~0 V (values in the staged reply).
- WiFi-down test: alarm still fires on-device.
- Fault guard demonstrated (disconnect A0 → fault indication, not silence).
- Tunables visible and adjustable from HA; reboot persistence shown.
- A brief, safe real-gas response check is OPTIONAL and only with Stephen present/approving the method in the staged reply beforehand — simulated proof is sufficient to stage this task. Do not improvise a gas test.

## Constraints

- Start small: this rung is logic + proof on the existing rig. No enclosure work, no board spin, no Figaro channel in this task (Figaro comparison is a later rung).
- Captive-portal WiFi provisioning stands; no staged password files; Stephen enters WiFi credentials himself if re-provisioning is needed.
- Secrets never in task files or staged replies. Stephen stages any needed input at `/home/astroboy/.hermes/`.
- Cost: no purchases in this task. If a part is needed (e.g. an ack button), name it in the staged reply for Stephen's call.

## Proof

- Branch + tip SHA on origin with the alarm firmware/config.
- Staged reply containing: settled-baseline evidence, threshold math (baseline × fraction), the four logic test cases with log excerpts, parked-channel voltages, WiFi-down result, fault-guard result, HA tunable entities.
- Juno verifies branch SHA on origin and reads the staged evidence against these criteria.

## Reply format

Staged reply with front matter (`status: staged`, proof pointers), a short "what was proven" list mapped to the success criteria above, and any open item named plainly (e.g. baseline not yet settled, on-device ack deferred).

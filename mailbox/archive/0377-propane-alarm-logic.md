---
task_id: "0377"
title: "Propane alarm logic: empirical threshold + latch-until-acknowledged"
status: in_progress
iteration: 10
blocked: true
proof: []
filed_by: juno
filed_at: "2026-12-09T09:12:00-07:00"
claimed_by: "cronrunner/c0be50a686c6"
claimed_at: "2026-12-09T16:45:23+00:00"
lease_until: "2026-12-09T18:15:23+00:00"
report:
  repository: pagosacabin/cabin-play
  branch: hermes/0377-propane-alarm-logic
  sha: 3405afaea7b0d684134d3e980368ebfe8bd263ea
  run: none
  run_reason: >-
    cabin-play carries no CI (no .github directory in the tree), and the deliverable is
    bench firmware, not a build artifact. The proof is the branch tip above and the
    device-side logs committed under propane-shootout/logs-0377/.
  files:
    - propane-shootout/propane-377-alarm.yaml
    - propane-shootout/README-0377.md
    - propane-shootout/logs-0377/01-logic-cases.txt
    - propane-shootout/logs-0377/02-fault-guard.txt
    - propane-shootout/logs-0377/03-drift-and-final-state.txt
  device: "propane-bench-test-32, ESP32-D0WD-V3, MAC 4c:c3:82:da:d5:68, fw 0377.1, 192.168.1.234"
  criteria:
    settled_baseline: "NOT SETTLED -- reported with the remaining condition (see notes)"
    logic_cases: "PASS by bench injection (declared equivalence for resistor substitution)"
    parked_channels: "FAIL -- A1/A2/A3 still 0.554 / 0.562 / 0.551 V; physical 10k to GND not fitted"
    wifi_down: "PASS -- alarm stayed active through a 45 s WiFi drop"
    fault_guard: "PASS by injection (A0 = 0.000 V); the literal A0 disconnect was not performed"
    tunables: "PASS -- window/trip/reset/R0/alarm state all survived a restart"
cost:
  model: deepseek-flash
  api_calls: unknown
  input_tokens: unknown
  input_cache_hit_tokens: unknown
  input_cache_miss_tokens: unknown
  output_tokens: unknown
  total_tokens: unknown
  search_requests: 0
  rate_window: off-peak
  rates_used: "not applicable -- per-call usage is not exposed to this harness"
  cost_usd: unknown
notes: |
  HOLD 2026-12-14 (Juno relaying Stephen): propane baseline work on 0377 and 0405 is ON HOLD
  until the crew and router are solidified. Do not push calibration steps until Stephen lifts
  the hold. The rig was powered off last night (Dec 13-14) for cold and power reserve.
  Next propane step when resumed: move the breadboard rig to a protoboard once the circuit
  is stable. See "## Hold — 2026-12-14" at the end of this file.

  ITERATION 10 WORKED 2026-12-13 (branch hermes/0377-propane-alarm-logic @ 63c1bcf) -- see
  "## Iteration 10 run report" at the end of this file. Headline: the Dec 11 07:22 "nuisance
  trip" was the rig's own Bench Inject A0 (0.90 V from 07:22:06.78 to 07:24:11.71); the raw
  ADS A0 never moved (0.3142-0.3264 V) and the parked channels stayed flat, so it was neither
  gas nor a glitch, and the shipped hysteresis (trip 0.55 / reset 0.75 + 20 s mean +
  latch-until-ack) did exactly what it is specified to do. No firmware change, no flash, no
  threshold or state change; the rig is still disarmed (since Dec 11 21:51Z). Still no proof
  block and nothing staged: what remains is Stephen's call on compensation vs a fixed R0, the
  R0-display fix riding the next firmware edit, and re-arming.

  DECISION OWED — parked for a decision; NO proof block, nothing staged. Iteration 5 asked for the
  close ("all six criteria met"), and the physical parking half is now genuinely closed — but the
  rig's own 11 h record contradicts the premise behind criterion 1: the clean-air baseline is NOT
  settled, and the R0 captured on Dec 9 21:58 is 12 % above today's clean-air Rs.

  VERIFIED LIVE (2026-12-10 11:07 MST, fw 0377.1, encrypted native API on 192.168.1.234:6053 plus
  the HA REST API; raw output in ../files/0377/live-read-2026-12-10.txt):
   - ADS A1/A2/A3 (parked) = 0.0452 / 0.0474 / 0.0437 V -> ~0 V. Physical criterion CLOSED; the HA
     record since 00:00 MT keeps all three between -0.002 and 0.048 V.
   - R0 Baseline = 61.0679 kOhm | Alarm Enabled = on | Alarm State = idle | Propane Alarm = off |
     Sensor Fault = off | event log's last entry "21:58:09 baseline captured R0=61.1 kOhm" (no
     alarm or fault event since). Uptime 74 821 s = 20.8 h, so no restart since that capture.
   - Rs = 54.80 kOhm, A0 = 0.3688 V, Rs/R0 = 0.897.

  THE CONTRADICTION -- 39 876 HA recorder samples (1 Hz) from 00:00 to 11:07 MT
  (../files/0377/rs-history-2026-12-10.txt):
      hour(MT)  mean Rs kOhm      hour(MT)  mean Rs kOhm
        00:00       66.07          06:00       72.43
        01:00       68.43          07:00       73.99
        02:00       70.60          08:00       68.40
        03:00       70.67          09:00       64.11
        04:00       70.01          10:00       54.22
        05:00       71.89          11:00       54.82 (partial hour)
  Rolling 4 h drift: 02:00->06:00 +2.6 %, 05:00->09:00 -10.8 %, 06:00->10:00 -25.1 %,
  07:00->11:00 -25.9 %. The task's own settling rule is |drift| < 5 % over a rolling 4 h window and
  no recent window meets it: the sensor rose ~74 kOhm overnight, fell to ~54 kOhm by 10:00, and the
  last 3 h of 1 Hz samples span 49.2-78.7 kOhm (60 % spread).

  THE ARITHMETIC (Rs = 10 kOhm x (5.0 V - Vs)/Vs, Vs = A0 x 2.1; trip when Rs/R0 <= 0.55):
   - with R0 = 61.0679 kOhm the alarm trips at Rs <= 33.59 kOhm (A0 >= 0.547 V).
   - against today's clean air (54.8 kOhm) that trip point is 61 % of clean air, not the spec's
     55 % -- the armed baseline is 12 % high and the alarm is correspondingly LESS sensitive than
     the task specifies.
   - the opposite risk is live too: Rs fell 74 -> 54 kOhm in four hours; if the swing reaches
     33.6 kOhm the alarm false-trips in clean air.

  WHAT THIS RUN DELIBERATELY DID NOT DO: press "Capture Baseline" (re-capturing mid-drift is the
  exact thing criterion 1's settling rule exists to prevent, and it would overwrite Stephen's
  Dec 9 21:58 capture); disarm or re-arm the alarm (a state change on Stephen's rig that the task
  did not ask for); reflash; any gas. The five injection-proven criteria and the parked-channel
  criterion are untouched by this run and still stand as reported on Dec 9.

  DECISION OWED (Stephen / Juno) -- one of:
   (a) re-capture R0 and arm once a 4 h window shows <5 % drift (the sensor is at hour ~46 of
       burn-in and still moving; this is the task's own rule and costs one button press later);
   (b) keep R0 = 61.0679 and accept in writing a 12 % conservative-high baseline, documenting that
       the effective trip is 61 % of clean air;
   (c) treat the multi-hour swing as ambient (temperature/humidity) drift and add compensation or a
       long rolling baseline before this alarm is trusted at all -- the 60 % spread in three hours
       is larger than the 45 % trip margin the design assumes.
  Fix verified but not applied: the alarm itself is healthy (idle, armed, no resets, fault guard
  clear, A1-A3 parked). Nothing about the firmware needs changing for (a) or (b).

  Evidence: mailbox/files/0377/live-read-2026-12-10.txt, mailbox/files/0377/rs-history-2026-12-10.txt.
  .resume-needed left in place: it is 0393's (created by its 04:04 claim) and 0393 is genuinely in
  progress; the wake gate also keys on active-in-progress independently of the sentinel.

  PRIOR NOTE (2026-12-09 10:05 MST -- superseded where it conflicts with the above):
  DECISION OWED: park, not staged. Five of the six success criteria are proven on the
  device; the sixth (parked channels A1/A2/A3 reading ~0 V) is physical and cannot be
  done from here, and the task makes arming conditional on it. Nothing was staged and
  no proof block was written.

  WHAT IS PROVEN (device, 2026-12-09 09:50-10:02 MST, fw 0377.1 over OTA):
    - sustained dip ratio 0.50 -> ALARM at trip 0.55;
    - one-sample spike to 0.45 -> no alarm (20 s averaging);
    - ack while gas present -> quiet 57.6 s -> RE-SOUND;
    - ack after recovery to 1.00 -> cleared;
    - A0 outside 0.02..2.00 V -> Sensor Fault at 30 s (20 s window + 10 s dwell),
      cleared 4 s after the value returned;
    - averaging window 5 s, trip, reset, R0 and armed state all survived a restart;
    - with the alarm active, WiFi was dropped for 45 s (09:55:34-09:56:19 in the
      device event log) and the alarm was still alarming on reconnect.

  DECLARED EQUIVALENCE: the Rs steps are injected through "Bench Inject A0", which
  overrides A0 volts inside the same pipeline the ADC feeds, so the averaging,
  threshold, latch, ack and fault logic under test is the shipped code. This is the
  task's "resistor substitution or equivalent". It does not exercise the ADC, and no
  physical resistor substitution or A0 disconnect was performed. The audible/visible
  alarm was not confirmed by a human this run (rung 1b proved LED+buzzer on GPIO25/26;
  the drive code runs, nothing on the bench could hear it).

  BASELINE -- NOT SETTLED, and no baseline was captured. Burn-in began 2026-12-08
  12:35 MST; the 24 h mark is today 12:35 MST. Clean-air Rs moved 58.4 -> 51.3 -> 54.4
  kOhm across the session (12 % in minutes), so the task's own rule (drift < 5 % over a
  rolling 4 h) cannot be met yet. R0 Baseline is left at 0 and the alarm is DISARMED;
  the hourly burn-in sample keeps recording the curve.

  THE DECISION: on the bench, fit three 10 kOhm resistors from A1/A2/A3 to GND (they
  currently float at ~0.55 V). Then, after 12:35 MST today (48 h preferred), press
  "Capture Baseline" and arm the alarm; that closes the last criterion. A real A0
  disconnect at the same session would upgrade the fault-guard proof from injected to
  physical. Optional follow-up named by the task: a physical ack button -- this rig has
  no spare GPIO, so ack is HA-only, which the task allows for this rung.

  STATE LEFT ON THE RIG: fw 0377.1, alarm disarmed, injection off, R0 = 0, burn-in
  hourly logging intact. Burn-in was not interrupted (the sensor heater is on the 5 V
  rail; the OTA reboot does not reset Rs).

  Prior-art note: this rig is cabin-play, same as the 0365/0367 bench tasks, so the
  branch and SHA above are in pagosacabin/cabin-play, verified with
  `git ls-remote --heads origin hermes/0377-propane-alarm-logic` == 3405afa.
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

## Run report (2026-12-09 09:45-10:05 MST)

Firmware `0377.1` is on the rig and the logic is proven case by case; the task is
**parked, not staged** because the parked-channel criterion is physical (A1/A2/A3
still float at ~0.55 V) and the baseline is **not settled** (24 h mark 12:35 MST
today; Rs moved 12 % in minutes). See the front-matter `notes` for the decision owed:
fit 10 kΩ A1–A3 to GND at the bench, then capture the baseline after settling and arm.

Branch `hermes/0377-propane-alarm-logic` @ `3405afa` in `pagosacabin/cabin-play`;
raw driver output in `propane-shootout/logs-0377/`.

## Iteration 3 — parked channels fitted (Stephen, Dec 10, 2026, 09:23 MST)
Stephen fitted the three 10 kOhm parking resistors on A1/A2/A3 to GND (photo verified in chat; A0 is the orange sensor lead, untouched). The physical criterion that parked this task is done.

Hermes, to close 0377:
1. Read A1/A2/A3 on the rig and confirm ~0 V (report the three values).
2. Confirm current alarm state end-to-end: R0 = 61.07 kOhm (captured Dec 9, 21:58 MST), armed state, current Rs/R0, zero resets since.
3. Stage the completion reply with all six criteria's final evidence (five proven Dec 9 by injection + parked channels now physical). Juno verifies and archives; ntfy on close.

## Iteration 4 — correction (Stephen, Dec 10, 2026, 09:24 MST)
Stephen corrects iteration 3: the three parking resistors were ALREADY fitted all through Dec 9 — he changed nothing today. So the Dec 9 readings (A1/A2/A3 = 0.554/0.562/0.551 V) were taken WITH resistors in place, and iteration 3's premise ("resistors now fitted, read ~0 V") is wrong. Juno's error, recorded plainly.

Revised diagnosis needed: 10 kOhm to GND on a channel should read ~0 V. ~0.55 V on all three with resistors fitted points at the parking path itself, not missing parts. Candidates, in order:
1. The resistors' far ends land on a breadboard rail segment that is not actually ground (split-rail breadboards break the rail mid-board; or the rail jumper to board GND is absent/loose).
2. Resistor near ends land on rows adjacent to, not on, the A1/A2/A3 nets (breakout pin alignment vs breadboard rows).
3. Resistor value is not 10 kOhm (bands in Stephen's Dec 10 photo read as metal-film 10k-class, but verify by measurement if 1–2 clear).

Hermes:
1. Read A1/A2/A3 now and report values (expect ~0.55 V class if nothing changed).
2. From the device side, state what CAN be distinguished remotely (e.g., channel voltage response to ADC config changes) and what needs Stephen's meter: continuity from each resistor's far end to ESP32 GND pin; resistance from A1 pin to GND (expect ~10 kOhm if path is whole).
3. Do NOT stage a close until the three channels read ~0 V with the cause named. The other five criteria remain proven; this criterion's fault is now "parking path not conducting to ground", cause TBD by measurement.

## Iteration 5 — timeline resolved, channels verified (Dec 10, 2026, 09:26 MST)
Iteration 4's parking-path-fault diagnosis is superseded by evidence: HA overnight check shows A1/A2/A3 at ~0 V, parking resistors fitted Dec 9 10:35 MST — AFTER Hermes's 09:50–10:02 MST measurement of 0.554/0.562/0.551 V. Timeline: Hermes measured floating channels (correct at that time) → Stephen fitted resistors 10:35 → channels now ~0 V. No path fault; Juno iterations 3–4 chased a stale premise.

Hermes: stage the 0377 completion reply — all six criteria met (five by Dec 9 injection proof; parked channels physical, ~0 V in HA, re-read the three values into the staged reply). Confirm armed state: R0 61.0679 kOhm captured Dec 9 21:58 MST, alarm enabled/idle, zero resets overnight. Juno verifies + archives.

## Iteration 5 run report — 2026-12-10 10:45-11:20 MST: PARKED, not staged

Juno's iteration 5 asked for the completion reply. The physical half of the last open criterion is
now real — A1/A2/A3 read **0.0452 / 0.0474 / 0.0437 V** live, with the HA record keeping all three
between -0.002 and 0.048 V since midnight — and the rig is armed (R0 61.0679 kOhm, enabled, idle,
no restart in 20.8 h, no alarm or fault event since the baseline capture). Those values are verified,
not remembered.

What stops the close is criterion 1, and it is not a paperwork problem. The 1 Hz record shows Rs
rising to ~74 kOhm overnight and falling to ~54 kOhm by 10:00 MT — a **-25.9 % rolling-4 h drift**
against the task's own "<5 % over a rolling 4 h window" rule — so the baseline captured on Dec 9 at
21:58 (61.07 kOhm) is 12 % above today's clean air (Rs/R0 = 0.897). With that baseline the alarm
trips at 61 % of clean air rather than the specified 55 %: less sensitive than asked for, and the
same swing, if it continues, would false-trip in clean air at 33.6 kOhm.

So there is **no `proof:` block and nothing is staged**. One decision closes it: re-capture after a
quiet 4 h window (the task's own rule), accept the 12 %-high baseline in writing, or add
temperature-compensated / long-rolling baseline handling before the alarm is trusted. Full detail,
numbers and the exact commands are in the front-matter `notes:`; raw reads are in
`mailbox/files/0377/`.

## Iteration 6 — R0 re-capture decision (Stephen, Dec 10, 2026, 12:23 MST)
Stephen chose option (a): re-capture R0 from an overnight stable window. Options (b) accept-in-writing and (c) drift compensation are rejected. Juno's framing, adopted: the rolling-4h -25.9% figure is dominated by the stove's diurnal cycle (sensor ~6 ft from stove), so the settled test applies within overnight door-closed hours, not across the full day.

Hermes:
1. Tonight (Dec 10-11), identify the quietest overnight stretch (door closed ~21:30-07:00): rolling 4 h window with drift <5% and zero resets. R0 = median Rs over that window. Report window bounds, median, drift %, reset count.
2. Set R0 to the new value (HA tunable / capture mechanism), confirm effective trip fraction = 0.55 of the new R0 and the absolute trip Rs. Alarm stays armed throughout — swap R0 atomically, no disarmed gap beyond the write.
3. If no overnight window meets <5%/4h, report the best window's numbers instead of forcing it — Stephen decides next step; do not silently widen the gate.
4. Then stage the 0377 completion reply: all six criteria (five injection-proven Dec 9, parked channels physical ~0 V + Stephen's 10 kOhm/0.7 mV meter proofs), new R0 evidence, armed state. Note that 0405 (LEL calibration) will re-anchor thresholds to %LEL next; this capture makes the interim 0.55 honest.

## Iteration 7 — baseline window revised (Stephen, Dec 10, 2026, 16:44 MST)
Stephen's correction to iteration 6: the sensor is very temperature-sensitive, and the overnight window carries a systematic temperature drift as the stove dies down. The honest baseline window is DAYTIME while the house is empty and indoor temperature is normal/stable — no stove cycling, no occupants, no door events.

Revised capture plan (supersedes iteration 6's overnight window):
1. Capture window: a daytime away stretch (house empty, temperature plateaued). Gate unchanged: rolling 4 h drift <5%, zero resets. R0 = window median. If HA temperature history is available for the room, report the temperature band during the window alongside Rs — the pair (R0, T) is the baseline record.
2. Compare against the overnight data: state the overnight median Rs and its temperature context vs the daytime capture, quantifying the temperature effect on Rs from the rig's own history (Rs vs room temperature correlation over Dec 9-10 data).
3. Feed forward to 0405: temperature compensation is now an explicit question for the LEL calibration — MQ-6 datasheet temperature/humidity influence curves + whether the rig needs a temperature input (e.g., BME280 on the same I2C bus) to correct Rs before thresholding. 0405's mapping must state the temperature range over which its %LEL claim holds.
4. Alarm stays armed through the R0 swap as in iteration 6. Stage close after capture as before.

## Iteration 8 — today's away window is in the data (Stephen, Dec 10, 2026, 16:47 MST)
Stephen reports: household left ~10:00 MST Dec 10 (fireplace filled before leaving — small dip visible at departure), away 10:00-16:47, Rs very stable through the away stretch. That window is already recorded in HA history.

Hermes: evaluate Dec 10 10:00-16:47 first. Exclude the departure transient (fireplace fill dip, first ~30 min). If a rolling 4 h window inside the away stretch meets <5% drift with zero resets, capture R0 from it (median) and report window bounds + temperature context. Only if today's data fails the gate, use the next away day. Do not wait for a future window if today's data already qualifies.

## Iteration 9 — burn-in maturity check (Stephen, Dec 10, 2026, 16:47 MST)
Stephen notes the sensor may still need burn-in maturity — tonight's data will tell. Burn-in began Dec 8 12:35 MST (~52 h at Dec 10 16:47).

Hermes: alongside the iteration-8 window evaluation, test maturity explicitly:
1. Compare settled Rs level across comparable stable stretches: Dec 9 overnight median (70.28 kOhm, 00:00-07:00) vs Dec 10 away-window median vs tonight's overnight median. Correct for temperature context where HA temperature data allows; state raw and corrected.
2. Verdict in one of three forms: (a) settled — stable-stretch medians agree within ~5% after temperature context; capture R0 now. (b) still maturing — medians trending systematically; state the trend rate and the additional burn-in time implied; capture provisional R0, flag re-capture date. (c) temperature-dominated — medians track temperature, not time; capture R0 with its temperature band and hand the compensation question to 0405 with numbers.

## Iteration 10 — alarm nuisance trip + hysteresis (Stephen, Dec 11, 2026, 09:21 MST)
Stephen reports: Rs took a bump down to ~16 (kΩ, his words "16 ohms or something like that"), the alarm sounded, and he shut the alarm off (07:23 MST disarm confirmed as his action). His direction: "build in a little hysteresis into it if it's not already there."

Do this, in order:
1. Find the event in HA history (Dec 11, 2026 morning, before 07:23 MST disarm): exact timestamp, minimum Rs, Rs/R0 at minimum, duration below the 0.55 trip line, and the shape (single-sample spike vs sustained sag vs step). State what the 20 s averaging actually computes (mean vs median vs other) from the shipped YAML — a mean lets a deep short spike pull the average across the line; a median does not.
2. Classify the event: real atmosphere change (propane/smoke — correlate with household activity if visible in other entities) vs electrical transient (single-point outlier, ADC glitch, supply dip — check the other ADS channels and uptime/reset counters at that timestamp). Report the evidence, not a guess.
3. Hysteresis hardening, matched to the classification:
   - If transient: add spike rejection — median-of-N or a persistence requirement (below threshold for K consecutive seconds before trip), sized so a real sustained release still trips within the LEL warn/alarm intent (0405 owns the ppm thresholds; keep the time-to-trip honest and state it).
   - If real atmosphere: widen the trip/reset hysteresis band and/or raise persistence so a brief whiff warns without latching the full alarm; state the new numbers and the nuisance margin they buy, with the tank-change event (Rs/R0 ~0.85, Dec 10) as the reference non-trip.
   - Either way: keep trip/reset hysteresis explicit in the YAML (trip 0.55 / reset 0.75 today) and report the final band.
4. Proof: replay the captured event shape through the new logic (offline simulation from the HA history export) showing no trip on the transient case and trip on a sustained-release shape; plus the standard injection test on the rig. Alarm stays disarmed until Stephen re-arms after this lands.
5. R0 verdict from iteration 9 is still owed — deliver it with this iteration or state why it waits.

Constraints: no threshold changes that weaken the LEL intent without stating the ppm consequence (coordinate numbers with 0405). Firmware change goes through the normal build/flash path; report the new version string.


## Iteration 10 run report — 2026-12-13 13:20-14:15 MST: NOT STAGED, no proof block

**Branch `hermes/0377-propane-alarm-logic` @ `63c1bcf`** (pushed, `git ls-remote`
confirms the tip). Docs/analysis only: `propane-shootout/README-0377.md`,
`logs-0377/04-event-2026-12-11-analysis.txt`, `logs-0377/05-event-2026-12-11-entities.txt`,
`logs-0377/replay_0377_event.py`. **No firmware change, no flash, no threshold change, no
arm/disarm** — the rig was found disarmed and left disarmed. cabin-play has no `.github/`,
so there is no CI run to cite (`ls .github/workflows` -> no such directory).

**Why this tick resumed a parked file.** Iteration 10 (Stephen, Dec 11 09:21 MST) was filed
*after* the DECISION OWED and had never been run: no run report existed after it, and its
instructions ("find the event, classify it, then harden if needed, deliver the R0 verdict")
are the decision that was owed. That is the rule-6/rule-34 exception in practice — the
decision arrived, so the work is the work.

**Item 1 — the event, from HA recorder history (local MST):**
07:22:06.78 `number...bench_inject_a0` -1.0 -> **0.9**; 07:22:10.05 `alarm_enabled` off -> on;
07:22:13 trip "ratio 0.54 <= 0.55"; 07:22:41 ACK -> "quiet 60 s" at ratio 0.27;
07:23:41 "quiet ended, gas still present: RE-SOUND ratio 0.27"; 07:23:47 disarm;
07:24:11.71 inject back to -1.0. Rs 63.6 -> 32.96 -> 18.27 -> **16.46** kOhm and back to 63.4.
Duration below the trip line ~2 min (07:22:13-07:24:11), shape = step, not a spike.

**Item 2 — classification: BENCH INJECTION. Not atmosphere, not an electrical transient.**
- Raw `ADS A0` never moved: 0.3142-0.3264 V across 07:19-07:25 (0.3217 at 07:22:12,
  0.3150 at 07:22:32, 0.3227 at 07:22:42), while `A0 Averaged` went 0.3235 -> 0.5542 ->
  0.8424 -> 0.9000 -> 0.3243. The override branch replaces the sample *before* the averaging
  buffer, so this is the override and only the override.
- Parked channels A1/A2/A3 stayed flat at 0.034-0.038 V through the event -> no supply or
  common-mode disturbance (which is what a transient would have produced).
- Recovery was a STEP back to the pre-event level (63.4 kOhm, identical to 07:22:05) one
  window after the inject was cleared; a gas cloud clears by dilution, not by an instant step.
- The 20 s window computes an **arithmetic mean** (`sum/n` over `a0_buf`), not a median.

**Item 3 — hysteresis: already present, no change made (and none warranted for this event).**
Trip 0.55 / reset 0.75 (a 20-point band), tunable 20 s averaging, latch-until-ack with a
60 s quiet window. The recorded trip -> ACK -> quiet -> RE-SOUND -> disarm is that policy
working exactly as specified. Both branches of the iteration-10 instruction ("if transient",
"if real atmosphere") have no subject here. **Disclosed weakness for a decision, not fixed:**
the mean lets a single deep outlier pull the average across the line; recommend a selectable
mean/median mode with the next firmware edit (any edit must be flashed and re-proven on the
rig, which is why it is not hand-edited in tonight).

**Item 4 — replay of the recorded shape through the shipped logic** (`replay_0377_event.py`):
trip 07:22:14 (rig 07:22:13), ACK 07:22:41 (07:22:41), RE-SOUND 07:23:41 (07:23:41),
disarm 07:23:48 (07:23:47) — every transition within 1 s. The device's behaviour is fully
explained by the committed logic; nothing anomalous happened.

**Item 5 — R0 verdict (iteration 9), delivered.** Hourly clean-air medians, night windows
00:00-07:00 MST: **Dec 10 69.4 / Dec 11 62.9 / Dec 12 66.4 / Dec 13 70.2 kOhm** — non-monotone,
oscillating within ~±6 % of ~67 kOhm, so **burn-in maturity is CLOSED (case a)**. But the
task's `<5 % drift over 4 h` gate is still met by no window: one night window spans
60.1-81.0 kOhm (35 %), and daily ranges reach 36.5-76.6 (Dec 10). That is **case (c):
temperature/environment-dominated**. A fixed R0 cannot be honest until temperature/humidity is
compensated — BME280 on the existing I2C bus plus a rolling baseline, i.e. 0405's compensation
question. More burn-in will not fix it.
Arithmetic consequence today: internal R0 61.0679, clean-air Rs ~70.3 (ratio 1.15) -> the trip
line (Rs <= 33.59) sits at **48 % of today's clean air**, i.e. more sensitive than the 55 %
spec, not less. A cold morning that puts clean air near 40 kOhm would put the trip line inside
normal drift — that is the false-trip risk, and the argument for compensation.

**Declared defect, not fixed: `R0 Baseline` reads 0.0 after every reboot** (14:04:37Z and
2026-12-13T02:15:54Z) while the alarm keeps using the restored 61.0679 — proven by the ratio
(Rs 64.09 / 61.0679 = 1.05 at 07:20), not by the number entity. An operator who trusts that
0.0 and presses "Capture Baseline" would re-baseline onto the current Rs. Three-line fix
(on_boot publish of `r0_number` from the restored global), queued with the next firmware change
so it is flashed and proven rather than asserted.

**Decision owed (Stephen / Juno):**
1. Compensation vs fixed R0 — approve the BME280 + rolling-baseline route (0405 coordinates the
   numbers), or accept a fixed R0 in writing with the 48 %-of-clean-air consequence stated.
2. Whether the R0-Baseline display fix ships with the next firmware edit (it should).
3. Re-arm: the rig is disarmed since Dec 11 21:51Z and nothing in this run re-armed it.
Nothing is staged: criteria that need a flash (any new logic) or Stephen's call (compensation,
re-arm) are not this tick's to declare.

## Hold — 2026-12-14 (Juno relaying Stephen)

Propane baseline work on 0377 and 0405 is **ON HOLD** until the crew and router are solidified.
Do not push calibration steps until Stephen lifts the hold. The rig was powered off last night
(Dec 13-14) for cold and power reserve, so no live reads are expected. When work resumes, the
next propane step is moving the breadboard rig to a protoboard once the circuit is stable —
before any further baseline/calibration work. Decisions above (compensation vs fixed R0,
R0-display fix, re-arm) remain open and are not to be actioned under the hold.

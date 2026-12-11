---
task_id: "0395"
status: verified
iteration: 2
expect-reply-within: 6h
claimed_by: "cronrunner/7aff6948c2c1"
claimed_at: "2026-12-11T13:52:00+00:00"
proof:
  - branch: "hermes/0395-ha-sensor-throttle"
    sha: "a65a95af1c05f6e60876ec50db2ec7bcf0e4b977"
    run: "none"
    why: >-
      Earned by enumeration, not assumed: `pagosacabin/cabin-play` carries no
      `.github/workflows` directory at all (`ls -a .github` -> No such file or
      directory; `git ls-tree -r --name-only origin/main | grep -c '^\.github/workflows'`
      -> 0; `git ls-tree -r --name-only HEAD | grep -i workflow` -> empty). A push
      to `hermes/0395-ha-sensor-throttle` therefore starts no run, so there is no
      run URL to cite. Verification is the bench evidence below, not CI.
  - files:
      - "propane-shootout/propane-377-alarm.yaml"
      - "propane-shootout/README-0395.md"
    commit: "a65a95a"
  - applied_to_device:
      - device: "propane-bench-test-32 (ESP32 devkit, 192.168.1.234)"
        method: "OTA via esphome upload, 2026-12-11 07:04 MST"
        build: "esphome compile config_hash=0x4b5fbd46, 897,168 B app image"
        note: >-
          The committed YAML re-compiles to the same config_hash (0x4b5fbd46), so the
          flashed image is the committed source.
  - gate_log:
      - "mailbox/files/0395/verify-0395.txt"
      - "mailbox/files/0395/cadence-before-after.txt"
      - "mailbox/files/0395/alarm-invariance.txt"
      - "mailbox/files/0395/alarm-injection-retest.txt"
      - "mailbox/files/0395/entities-after.txt"
      - "mailbox/files/0395/yaml-diff.patch"
      - "mailbox/files/0395/history-before.json"
      - "mailbox/files/0395/history-after.json"
      - "mailbox/files/0395/verify-0395.py"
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
  rates_used: "DeepSeek off-peak: $0.15/M input miss, $0.003/M input hit, $0.60/M output"
  cost_usd: unknown
notes: |
  Method: the five 1 Hz entities kept their HA-facing names but became internal 1 s
  sensors with same-named 10 s template mirrors. An ESPHome `throttle` filter was
  rejected because it would also throttle `.state`, and the 1 s alarm interval reads
  id(a0_ads).state to sample, the fault/alarm path reads id(a0_avg).state, and the
  R0 "Capture Baseline" button reads id(rs_kohm).state. This keeps the whole
  on-device chain at 1 s and throttles only the WiFi/recorder path. Declared not
  throttled: Alarm State text (1 s, republishes only on change), Event Log (5 s),
  parked A1-A3 (10 s), uptime/WiFi (60 s), Rs Hourly (1 h) - none of them are 1 Hz
  publishers.

  Measured from the HA recorder (verify-0395.py, re-runnable, PASS in verify-0395.txt):
  post-flash median gap 10.00 s on all five entities; Rs 78,761 -> 8,844 rows/day
  (8.9x), ADS A0 71,628 -> 8,889 (8.1x). "~10x" is met as approximately: the residue
  is the extra publish at each 10 s boundary aligning with HA's second clock, and the
  boot window. 26/26 entities present, 0 unavailable.

  Alarm invariance, two ways: (1) source blocks are byte-identical - the 1 s interval
  + fault guard + latch logic block hashes b0726fd338041d85 in both base and tip, the
  button block cad76df139cd8df0 in both, and all six diff hunks sit inside `sensor:`;
  (2) live injection re-test on the flashed build drove trip (ratio 0.54 <= 0.55),
  ack-while-gas-present -> quiet 60 s, then RE-SOUND at 60 s from the event log,
  with parameters read back at 0.55 / 0.75 / 20 s.

  R0 path: unchanged - the button still reads the internal 1 s rs_kohm; R0 itself
  survived the OTA from NVS (ratio 1.03 against Rs 63 kOhm at clean air), and the
  alarm finished the test disarmed, which is the firmware's power-on default, so
  tonight's 21:30 clean-air capture is unaffected.

  Declared deviation: after the RE-SOUND line, switch.alarm_enabled was turned off at
  14:23:47Z by an HA `switch.turn_off` service call from the same HA user account this
  run's token belongs to (logbook context call_service). This run issued only turn_on
  (14:22:10Z) and the ack press (14:22:41Z) - not the turn_off. Left as found: disarmed.

  No firmware version bump: fw_version stays 0377.1 (behaviour is unchanged; only the
  publish cadence is), so the boot banner and project version still match 0377.

  Uptime at report time ~2.5 ks, monotonic since the OTA boot; no reset or brownout
  after the flash.

  Cost fields are `unknown`: the harness exposes only per-fire totals after the run
  completes (cron/usage_audit.jsonl), not per-call usage during it, and the protocol
  forbids estimating.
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

## Reply — 10 s HA publish shipped, alarm path untouched

**Firmware flashed**: `propane-bench-test-32` OTA at 07:04 MST, config_hash `0x4b5fbd46`.
Branch `hermes/0395-ha-sensor-throttle` @ `a65a95a`; the committed YAML re-compiles to the
same hash, so the image on the board is the committed source.

**What changed** (`propane-shootout/propane-377-alarm.yaml`, 6 hunks, all inside `sensor:`):
the five 1 Hz entities — ADS A0, A0 Averaged, MQ-6 Sensor Volts, MQ-6 Rs, Rs over R0 — are
now `internal: true` 1 s sensors, and same-named 10 s template mirrors publish to HA. The
1 s sampling, 20 s averaging, fault guard, latch/ack/re-sound logic, R0 capture button and
all number/switch/button entities are byte-identical (block hashes in
`alarm-invariance.txt`).

**Cadence, measured from the recorder** (`verify-0395.py`, PASS):
median gap **10.00 s** on all five over the last 10 minutes; Rs **78,761 → 8,844 rows/day**
(8.9×), ADS A0 71,628 → 8,889 (8.1×). 26/26 entities, 0 unavailable.

**Alarm invariance, live**: injection 0.9 V → trip at `ratio 0.54 <= 0.55`; ack while gas
present → quiet 60 s; 60 s later → `RE-SOUND ratio 0.27`; parameters 0.55 / 0.75 / 20 s.
Injection returned to the ADC, fault off, Rs 63 kΩ.

**R0 path**: untouched — the capture button reads the internal 1 s sensor, and R0 survived
the OTA from NVS (ratio 1.03 at clean air). Tonight's 21:30 window is unaffected.

**Deviation declared**: `switch.alarm_enabled` was turned off at 14:23:47Z by an HA
`switch.turn_off` call from this run's HA user account, 6 s after the re-sound — this run
did not issue it (only turn_on + ack). Rig left disarmed, as its power-on default.

**CI**: `run: none`, earned by enumeration — `cabin-play` has no `.github/workflows`.

## JUNO CLOSURE — Dec 11, 2026, 09:21 MST
Verified: cabin-play branch hermes/0395-ha-sensor-throttle @ a65a95a matches the staged proof exactly. Staged measurements accepted: OTA flash 07:04 MST, median publish gap 10.00 s, Rs rows 78,761→8,844/day, alarm injection trip/ack/RE-SOUND passed, internal 1 s alarm path and R0 untouched. Declared deviation resolved: switch.alarm_enabled turned off 07:23 MST was Stephen's own action (confirmed Dec 11, 09:20 MST — "I turned it off — leave it"); rig remains disarmed by his choice. 0395 CLOSED verified.

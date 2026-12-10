---
task_id: "0390"
status: verified
iteration: 3
blocked: false
decision: "Stephen Dec 9, 2026, 18:41 MST: Hermes is AUTHORIZED to perform the HA add via the config-flow API (supersedes the spec's Stephen-does-UI split). The API encryption key is read by Hermes directly from the laptop secrets.yaml at flow time — it never transits Juno, chat, task files, or staged replies; report presence/success only. After the new propane-bench-test-32 adoption verifies (entities live, Rs history accumulating), Hermes is also authorized to delete the stale propane-bench-test entry (7 unavailable entities) so only the real device remains. Stage proof: entity table, history-graph evidence, stale-entry removal confirmation, autonomy statement."
proof:
  - "config flow: esphome handler -> step user {host 192.168.1.234, port 6053} -> device self-identified as propane-bench-test-32 -> step encryption_key -> create_entry"
  - "entry: title 'Propane Bench Test 32', entry_id 01M9ESV0T1M9K2PYRNT8RX1G41, state loaded"
  - "entities: 26 declared (propane-377-alarm.yaml, non-internal) = 26 in HA, 0 missing, 0 unavailable"
  - "history: sensor.propane_bench_test_32_mq_6_rs 200 points / 3.3 min continuous, 1.0s median gap, 46.56 -> 45.78 kOhm; 30-min mark ~02:12Z"
  - "stale entry removed: 01M7RBE0V461JVYB7N74PS71ZC ('Propane Bench') DELETE 200 require_restart=false; 7 unavailable entities gone, 26 new-entry entities remain"
  - "key handling: read from /home/astroboy/cabin-play/propane-shootout/secrets.yaml at flow time inside the executing process; presence + 40-char length class reported; no key material in this file, the reply, or any chat"
expect-reply-within: 6h
claimed_by: "cronrunner/c0be50a686c6"
claimed_at: "2026-12-10T00:48:07+00:00"
lease_until: "2026-12-10T02:18:07+00:00"
cost:
  model: deepseek-flash
  api_calls: unknown
  input_tokens: unknown
  input_cache_hit_tokens: unknown
  input_cache_miss_tokens: unknown
  output_tokens: unknown
  total_tokens: unknown
  search_requests: 0
  rate_window: mixed
  rates_used: "not applicable -- per-call usage is not exposed to this harness"
  cost_usd: unknown
notes: |
  SUPERSEDED (iteration 2 park note; Stephen authorized API add 18:41 MST, adoption executed 18:42 MST). Original park text retained below for record. DECISION OWED: park, not staged. The rig is discovered, reachable and key-ready, and its
  full 26-entity table is measured live; what is missing is the HA config entry itself, which
  this task assigns to Stephen's UI step. Nothing was staged, no proof block was written, no
  HA configuration was changed, and no firmware or tunable was written (the API session was
  read-only). Two decisions are named in the report: who performs the add (Stephen by hand, or
  authorise Hermes to do it through HA's flow API with the host's existing token), and what to
  do with the dead `propane-bench-test` entry already sitting in HA as 7 unavailable entities.
  Files: none changed. Rate window is declared `mixed` because the tick started off-peak
  (00:45 UTC) and the work crossed into the 01:00 UTC peak block.
---

# 0390 — Adopt propane rig into Home Assistant (graphing + entities)

## Assignment
- Hermes: verify ESPHome discovery readiness from the HA network vantage; confirm the API encryption key is present in the rig's secrets (report presence only — never print the key in task files, staged replies, or pane traffic Stephen hasn't asked for); walk Stephen through the HA add-device step; verify entities + history graph; stage proof.
- Stephen: HA UI steps (Settings → Devices & services → ESPHome discovered device, or manual host entry 192.168.1.234), enters the API key himself.
- Juno: verifies staged proof; specs any follow-on (dashboard card, alarm notification) only on Stephen's word.

## Context
The bench rig has run outside HA (native-API reads only). Stephen wants it in HA so Rs/A0/alarm history graphs natively — the wood-stove dip analysis (Dec 9) showed why: trend visibility beats log files. Alarm autonomy is already on-device (0377.1); HA adoption is observability + tunables, not a safety dependency.

## Task
1. **Discovery check.** From the laptop (LAN vantage), confirm the rig advertises ESPHome mDNS and answers on 192.168.1.234:6053; confirm HA (192.168.1.132) can reach it. Report what HA's ESPHome integration will see (device name as configured in the YAML).
2. **Key readiness.** Confirm `api.encryption.key` exists in the rig's secrets.yaml (presence + length class only in the reply; the value stays on the laptop for Stephen to read locally when HA prompts).
3. **Adoption walk-through.** Give Stephen the exact HA clicks. He enters the key. Verify the device appears with entities: Rs (or A0-derived), alarm state/binary, and the 0377 tunables (trip %, reset %, averaging) as number/select entities if exposed; list what actually appeared vs what the YAML declares.
4. **Graph proof.** Stage a screenshot or HA history export showing Rs history accumulating (at least 30 min of data), plus the entity list. Note recorder retention if visible.
5. **Autonomy re-check.** Confirm in the reply that alarm behavior with HA/WiFi down is unchanged (0377.1 on-device logic) — adoption must not become a dependency.

## Success criteria
1. Rig adopted in HA; entity list staged (name, type, state).
2. Rs history graph accumulating in HA (proof staged).
3. API key never appears in any staged file or reply.
4. Overnight R0/arm outcome under 0377 reported alongside (or referenced if staged separately).

## Constraints
- No firmware behavior change for adoption; if the YAML needs an entity addition to expose Rs cleanly, declare it and get Stephen's word before reflashing (bench rig, Stephen present).
- Secrets never in task files or staged replies.
- HA Core upgrade remains a separate decision (diagnostic-first sequencing stands); adoption uses HA as-is.

## Proof
Discovery output, entity table, history-graph screenshot/export, autonomy statement.

## Reply format
Standard staged reply with proof pointers.

## Report at this tick (parked) — 2026-12-09 17:47-17:55 MST

### 1. Discovery — PASS (laptop, LAN vantage)

```
$ avahi-browse -rt _esphomelib._tcp
+ wlo1 IPv4 propane-bench-test-32   _esphomelib._tcp   local
  hostname = [propane-bench-test-32.local]
  address  = [192.168.1.234]   port = [6053]
  txt = ["friendly_name=Propane Bench Test 32" "version=2026.9.1" "config_hash=745aaa51"
         "mac=4cc382dad568" "platform=ESP32" "board=esp32doit-devkit-v1" "network=wifi"
         "api_encryption=Noise_NNpsk0_25519_ChaChaPoly_SHA256"
         "project_name=nordtronics.propane" "project_version=0377.1"]
```

- `ping 192.168.1.234` — 2/2, 5.7 ms avg; TCP 6053 accepts (then holds, as the encrypted API does).
- HA at 192.168.1.132 answers `/api/` with HTTP 200 (host-side long-lived token already present on the laptop).
- What HA's ESPHome integration will see: **`Propane Bench Test 32`**, host `propane-bench-test-32.local` / `192.168.1.234:6053`, encrypted API (`Noise_NNpsk0…`), project `nordtronics.propane` fw `0377.1`, ESPHome 2026.9.1.
- Limit stated plainly: both hosts are on `192.168.1.0/24` and the mDNS record is visible from the laptop's LAN interface, but HAOS exposes no shell here, so *HA's own* mDNS view is inferred from LAN adjacency, not sampled.

### 2. Key readiness — PASS (presence + length class only)

- `~/cabin-play/propane-shootout/secrets.yaml` (mode `600`) contains `api_encryption_key`, **44 characters** (base64 of a 32-byte PSK). The value was never printed to a file, the reply, or pane traffic.
- Stronger than presence: an encrypted API session was established **with that exact stored key** (login accepted, 26 entities listed), so the secret matches what the running firmware expects — not merely "a key exists".

### 3. Entity table — what HA will create on adoption (live, 17:51 MST, 26 entities)

| Entity | Type | Live value |
|---|---|---|
| MQ-6 Rs | sensor (kΩ) | 48.67 |
| MQ-6 Sensor Volts | sensor (V) | 0.852 |
| Rs Hourly Sample | sensor (kΩ) | 51.03 |
| Rs over R0 | sensor | `nan` (R0 = 0) |
| A0 Averaged | sensor (V) | 0.406 |
| ADS A0 | sensor (V) | 0.412 |
| ADS A1 / A2 / A3 (parked) | sensor (V) | −0.0022 each |
| Uptime | sensor (s) | 12481 |
| WiFi Signal | sensor (dBm) | −42 |
| Propane Alarm | binary_sensor (gas) | off |
| Sensor Fault | binary_sensor (problem) | off |
| Alarm Enabled | switch | off |
| Alarm Trip Fraction | number | 0.55 |
| Alarm Reset Fraction | number | 0.75 |
| Averaging Window | number (s) | 20 |
| R0 Baseline | number (kΩ) | 0.0 |
| Bench Inject A0 | number (V) | −1 (off) |
| Acknowledge Alarm | button | — |
| Capture Baseline (R0 = current Rs) | button | — |
| WiFi Off 45s (autonomy test) | button | — |
| Restart | button | — |
| Alarm State | text_sensor | `disarmed` |
| Event Log | text_sensor | (empty) |
| IP Address | text_sensor | 192.168.1.234 |

So the 0377 tunables **are** exposed (trip %, reset %, averaging, R0, inject) as `number` entities, and the alarm is a `binary_sensor` with `device_class: gas`.

### 4. HA-side finding: a stale propane device is already registered

HA holds 7 entities named `propane_bench_*` — `sensor.propane_bench_mq_6_vrl`, `sensor.propane_bench_figaro_vrl`, `number.propane_bench_alarm_threshold`, `switch.propane_bench_buzzer`, `switch.propane_bench_alert_led`, `binary_sensor.propane_bench_gas_alarm`, `binary_sensor.propane_bench_sensor_fault` — and **every one is `unavailable`**. They belong to the superseded ESP32-C3 build (`propane-bench-test`, replaced by this DevKit V1 board in 0365). The current device `propane-bench-test-32` is **not** in HA. Adoption therefore leaves two Propane Bench devices, one permanently dead, unless the old entry is deleted.

### 5. Adoption walk-through (Stephen's step, ~1 minute)

1. HA → **Settings → Devices & services**. Under *Discovered* there should be a **"Propane Bench Test 32"** ESPHome card. If it is absent: **Add integration → ESPHome → host `192.168.1.234`, port `6053`**.
2. Submit → HA asks for the encryption key → paste `api_encryption_key` from `~/cabin-play/propane-shootout/secrets.yaml` (44 chars; Stephen reads it locally — it is not in this file).
3. Confirm 26 entities appear and `MQ-6 Rs` starts graphing.
4. Then (optional cleanup) delete the old **Propane Bench** entry that shows all-unavailable, so history has one device.

### 6. Post-adoption verification Hermes can run without any clicking

The laptop already holds a Home Assistant long-lived token, so criteria 1-3 are verifiable from the next tick, read-only: `GET /api/states` filtered on the new device; `GET /api/history/period/<iso>?filter_entity_id=sensor.<new>_mq_6_rs` over ≥30 min; recorder retention read from the integration. That capability is also why "authorise Hermes to add it" is a real option rather than a suggestion.

### 7. Autonomy re-check — unchanged

The alarm decision path is on-device and does not touch HA: 0377's bench case dropped WiFi for 45 s with the alarm active and it stayed alarming (`WIFI-DOWN begin/end` in the device event log, README-0377). HA adoption adds entity publishing and tunables only; no WiFi/HA path enters the trip, latch, ack or fault logic. This tick wrote nothing to the device — no restart, no tunable, no reflash.

### 8. Criterion 4 (overnight R0/arm) — referenced, still not met

0377 is parked (decision owed on the physical parked channels A1/A2/A3) and its `README-0377.md` is the reference for the overnight half. Baseline is **not settled**: at 10:00 MST clean-air Rs moved 58.4 → 51.3 → 54.4 kΩ in minutes, against a <5 %-over-4 h rule, so `R0 Baseline` stays 0 and the alarm is **disarmed**. Consequence visible in the table above: `Rs over R0` reads `nan` and any graph is raw kΩ until R0 is captured. Right now Rs 48.67 kΩ, hourly sample 51.03 kΩ, uptime 3.5 h (board rebooted ~14:23 MST), so this is not an overnight-stretch reading.

## DECISION OWED

1. **Who performs the HA add.** Stephen by hand (walk-through above), or authorise Hermes to create the ESPHome config entry through HA's config-entry flow API with the host token — in which case criteria 1 and 2 close in the same tick, with the entity list and a ≥30 min history export as proof. Hermes did not do it on its own authority: the task assigns the UI step and key entry to Stephen, and adding a device is a change to Stephen's live HA.
2. **What to do with the dead `propane-bench-test` entry** (delete it, or keep it for whatever history it holds).

Nothing is staged, there is no proof block, and no criterion is claimed as met.


---

# 0390 — ADOPTED via config-flow API (2026-12-09 18:42 MST / 2026-12-10 01:42Z)

Executed by the interactive session under Stephen's 18:41 MST authorisation. Single pen:
cronrunner held a claim on this card from 00:48Z; **no cronrunner work was folded in and the
claim should be released** so it does not re-run the adoption.

## 1. Flow, as executed

```
POST /api/config/config_entries/flow   {"handler":"esphome","show_advanced_options":true}
  -> step user            fields host (required), port (default 6053)
POST .../flow/<id>        {"host":"192.168.1.234","port":6053}
  -> step encryption_key  description_placeholders: name = "propane-bench-test-32"
                          ← HA identified the device by its own configured name
POST .../flow/<id>        {"noise_psk": <read from laptop secrets.yaml>}
  -> create_entry         title "Propane Bench Test 32", state loaded
                          entry_id 01M9ESV0T1M9K2PYRNT8RX1G41
```

Key handling: read directly from `~/cabin-play/propane-shootout/secrets.yaml` inside the
executing process at flow time. Reported: **present, 40-char length class.** The value was
never printed, never written to a task file, never passed through chat or Juno, and is not in
this record.

## 2. Entity table — 26 declared, 26 in HA, 0 missing

Source of truth for "declared": `propane-377-alarm.yaml` (the running build), non-internal
entities. Compared programmatically against `/api/states`.

| entity | state |
|---|---|
| `binary_sensor.propane_bench_test_32_propane_alarm` | off |
| `binary_sensor.propane_bench_test_32_sensor_fault` | off |
| `button.propane_bench_test_32_acknowledge_alarm` | unknown |
| `button.propane_bench_test_32_capture_baseline_r0_current_rs` | unknown |
| `button.propane_bench_test_32_restart` | unknown |
| `button.propane_bench_test_32_wifi_off_45s_autonomy_test` | unknown |
| `number.propane_bench_test_32_alarm_reset_fraction` | 0.75 |
| `number.propane_bench_test_32_alarm_trip_fraction` | 0.55 |
| `number.propane_bench_test_32_averaging_window` | 20.0 |
| `number.propane_bench_test_32_bench_inject_a0` | -1.0 |
| `number.propane_bench_test_32_r0_baseline` | 0.0 |
| `sensor.propane_bench_test_32_a0_averaged` | 0.430115640163422 |
| `sensor.propane_bench_test_32_ads_a0` | 0.423187494277954 |
| `sensor.propane_bench_test_32_ads_a1_parked` | -0.00243750005029142 |
| `sensor.propane_bench_test_32_ads_a2_parked` | -0.00243750005029142 |
| `sensor.propane_bench_test_32_ads_a3_parked` | -0.00262499996460974 |
| `sensor.propane_bench_test_32_alarm_state` | disarmed |
| `sensor.propane_bench_test_32_event_log` | (empty) |
| `sensor.propane_bench_test_32_ip_address` | 192.168.1.234 |
| `sensor.propane_bench_test_32_mq_6_rs` | 45.3560981750488 |
| `sensor.propane_bench_test_32_mq_6_sensor_volts` | 0.903242826461792 |
| `sensor.propane_bench_test_32_rs_hourly_sample` | 46.9576072692871 |
| `sensor.propane_bench_test_32_rs_over_r0` | unknown |
| `sensor.propane_bench_test_32_uptime` | 15961.341796875 |
| `sensor.propane_bench_test_32_wifi_signal` | -38.0 |
| `switch.propane_bench_test_32_alarm_enabled` | off |

Non-numeric states are expected, not faults: the four `button.*` entities are `unknown` until
pressed, `event_log` is an empty text sensor, and `rs_over_r0` is `unknown` because
`R0 = 0.0` — the baseline has not been captured yet (overnight job pending).

## 3. History evidence (Rs accumulating)

```
entity   sensor.propane_bench_test_32_mq_6_rs
window   01:42:13Z -> 01:45:33Z, 200 points, continuous
cadence  1.0 s median gap (2.0 s max), ~60 points/min
values   46.56 -> 45.78 kOhm
30-min   criterion reached ~02:12Z
```

`Rs` was climbing 46.5 → 46.98 through 01:42:28Z and turning over to 45.78 by 01:45:33Z — a
live trace of the wood stove being restoked, which is exactly the trend visibility this task
was raised for.

## 4. Stale entry removed

```
entry    01M7RBE0V461JVYB7N74PS71ZC  "Propane Bench"
DELETE   /api/config/config_entries/entry/01M7RBE0V461JVYB7N74PS71ZC -> 200 {"require_restart": false}
after    0 stale entities remain; 26 new-entry entities present
```

Removed only after the replacement was verified live: 26 entities resident and the recorder
writing. The remaining ESPHome entries on the host are `jk--bms`, `Bench Panel 4.3`,
`C4002 Presence`, `Propane Bench Test 32` — nothing else of Stephen's was touched.

## 5. Autonomy statement

Adoption adds **no** dependency to the alarm path. The trip decision (Rs/R0 against the trip
fraction, reset fraction, latch-until-acknowledged) runs on the ESP32 in the 0377.1 firmware;
HA holds credentials and history, not logic. If HA, the host, or the WiFi drops, the device
still measures and still alarms — the only thing lost is graphing. Tonight's R0 capture and
arming run over the device's native API, not through HA, so the overnight job does not depend
on this adoption either.

## 6. Finding — recorder rate (not changed, flagged for a spec call)

The rig publishes at ~1 Hz, so the recorder stores ~60 rows/min/entity (~86k rows/day for Rs
alone, plus A0 and A0-averaged). At default retention that is a large table for one bench rig.
Options: raise `update_interval` on the HA-facing sensors, or add a recorder `exclude` for the
raw A0/ADS channels and keep Rs. **Not actioned** — it is a tunable decision, and nothing in
this task authorised changing the rig's cadence.

## 7. Open

- `R0 = 0.0` still: overnight watchdog arms after 21:30 on a qualifying 30-min window; Rs is
  still falling with the stove, so nothing will arm before the clean-air window.
- No dashboard card created — Juno specs that on Stephen's word, per the task.


## JUNO CLOSURE — Dec 9, 2026, 19:17 MST
Verified live via Hermes pane re-query at Juno's request: 26 entities, 0 unavailable (5 unknown = four buttons + Rs/R0 with R0 still 0 pending overnight capture); Rs 43.17 kOhm live; history 01:42:13Z→02:17:18Z = 35.1 min / 2095 points — 30-min criterion passed; stale entry 01M7RBE0V461JVYB7N74PS71ZC gone; new entry 01M9ESV0T1M9K2PYRNT8RX1G41 loaded. Key hygiene confirmed (presence/length class only, read at flow time from laptop secrets). Alarm autonomy unchanged (0377.1 on-device). Success criteria 1–3 met; criterion 4 (overnight R0/arm) rides 0377 tonight. Open follow-on decision for Stephen: 1 Hz recorder rate (~86k rows/day for Rs alone) — slow HA-facing sensors or recorder-exclude raw ADS channels; dashboard card on Stephen's word. Task closed verified.

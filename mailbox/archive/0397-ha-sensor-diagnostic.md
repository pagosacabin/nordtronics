---
task_id: "0397"
status: verified
iteration: 2
expect-reply-within: 6h
claimed_by: "cronrunner/c0be50a686c6"
claimed_at: "2026-12-10T10:46:49+00:00"
proof:
  - run: "none"
    why: >-
      Read-only host-side diagnosis: the deliverable is the entity -> layer table plus raw
      captures, and no repository source file changed (only evidence artifacts under
      mailbox/files/0397/). Enumerated so the "no run" is earned, not assumed: the repo's six
      workflows are android-build.yml (push.branches: [android-toolchain-setup]),
      android-companion-v0.yml (branch allow-list + android/companion-v0/** paths),
      backend.yml (paths: backend/**), detection-sim.yml (paths: python/detection-sim/**),
      platformio.yml (paths: firmware/{tank-monitor,node-v1,wildfire-node-v1}/**,
      python/detection-sim/**) and website-check.yml (push.branches: [main], no paths filter).
      None of them reads mailbox/**. The evidence commit on main therefore starts only
      Website Check, which validates site HTML/links and is not evidence for this table;
      the evidence is the committed raw captures plus the re-runnable probe.
  - files:
      - "mailbox/files/0397/probe_0397.py"
      - "mailbox/files/0397/README.md"
      - "mailbox/files/0397/run.json"
      - "mailbox/files/0397/states-unavailable.json"
      - "mailbox/files/0397/registry.json"
      - "mailbox/files/0397/repairs.json"
      - "mailbox/files/0397/system-log.json"
      - "mailbox/files/0397/statistics-last.json"
      - "mailbox/files/0397/history.json"
      - "mailbox/files/0397/lan.json"
    commit: "e2b53b6"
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
  Read-only, as scoped: no HA restart, no integration reload, no reflash, no entity edit, no
  MQTT publish. Actions taken were GETs on the HA REST API, read-only websocket commands
  (config/entity_registry/list, config/device_registry/list, config_entries/get,
  repairs/list_issues, system_log/list, recorder/statistics_during_period), a /24 ICMP sweep to
  populate the ARP cache, `ip neigh`, and an mDNS browse. Declared exception: one rejected
  websocket command of my own (recorder/list_statistic_ids with statistic_type=measurement,
  HA answered "expected 'sum' or 'mean'") — it changed nothing and it is visible in
  system-log.json rather than edited out.

  HEADLINE: this is not one outage. It is three unrelated failures at three layers with three
  different dates, plus a fourth class (the tanks) that HA reports as healthy while serving
  frozen data. HA Core is not involved: 2026.11.1, state RUNNING, and the LAN is healthy
  (14 hosts REACHABLE after the sweep, including HA at 192.168.1.132 and the propane rig at
  192.168.1.234).

  Cost fields are `unknown` because the harness does not expose per-call DeepSeek usage; per
  the protocol I am not estimating them.
---

# 0397 — HA cabin sensor outage: read-only layer diagnostic

**Status: diagnostic complete, answer in hand before Saturday.** Three independent faults, each
with a different next rung — and the single highest-value one is a 5-minute reauthentication that
restores the pump-house temperature reading (the reading the 2 °F Saturday forecast makes matter).
Nothing was restarted, reloaded, reflashed or edited.

## 1. The table

| Brief item | Entity | Device (integration) | Last good reading | Now in HA | LAN evidence | Layer |
|---|---|---|---|---|---|---|
| Pump house temp | `sensor.pump_house_temperature` | Pump House (**tuya** cloud) | **54.3 °F @ 2026-11-19 14:00 MST** | unavailable | n/a — cloud integration | **A: Tuya auth expired** |
| Pump house RH | `sensor.pump_house_humidity` | Pump House (tuya) | **45 % @ 2026-11-19 14:00 MST** | unavailable | n/a — cloud | **A** |
| Bathroom temp | `sensor.bathroom_temperature` | **"shed"** (tuya) | **40.1 °F @ 2026-11-19 14:00 MST** | unavailable | n/a — cloud | **A** |
| Bathroom RH | `sensor.bathroom_humidity` | "shed" (tuya) | **71 % @ 2026-11-19 14:00 MST** | unavailable | n/a — cloud | **A** |
| Presence | `binary_sensor.c4002_presence_presence` | C4002 Presence (**esphome**, esp32-c3) | no reading available — see 2(b) | unavailable | **MAC `9c:cc:01:d0:64:6c` absent from the LAN**, not advertised over mDNS | **B: node offline** |
| Battery SOC | `sensor.jk_bms_jk_bms_state_of_charge` | Jk--Bms (**esphome**, shed) | **59.6 % @ 2026-11-23 21:00 MST** (68.5 → 62.7 → 59.6 over the last three hours) | unavailable | **MAC `80:f1:b2:a7:bc:88` absent from the LAN**, not advertised over mDNS | **B: node offline** |
| Tanks 1–7 | `sensor.fill_level`, `_2` … `_7` (+ `sensor.pwm_fill_level`) | **no device — raw MQTT** entities | 18.3 / 18.3 / 89.0 / 89.0 / 89.0 / 97.4 / 56.4 % — **value unchanged across every restart**, last `last_updated` 2026-12-08 16:12 MST (a re-subscribe, not a publish) | **not unavailable — retained values served as if live** | broker up: MQTT entry `loaded`, 1883 open on 192.168.1.132 | **C: publisher silent** |

Two extra facts that are not in the brief but are the same families: **Bench Panel 4.3**
(esphome, 8 entities) is also offline — its last reconnect attempt is the only ESPHome address in
the log, `jc4827w543 @ 192.168.1.72`, and that address does not answer — and 13 household
entities (WLED, TV, living-room speaker, iPad) are unavailable for unrelated client-device
reasons. Total unavailable in HA: 159.

## 2. Evidence per layer

**(a) Tuya cloud authentication — pump house and the "shed" board terminate here, not at the sensor.**
- Config entry `nordlus@gmail.com`, id `01M3SQFKGK34E9F0HP4YS6Q738`, state **`setup_error`**,
  reason verbatim: *"Authentication failed. Please re-authenticate"* — and that entry is shared by
  **both** devices (pump house and the one named "shed"), so both fail together by construction.
- Repair issue `config_entry_reauth_tuya_01M3SQFKGK34E9F0HP4YS6Q738`, **created 2026-11-20 08:11 MST,
  still open, not ignored** — this is the date the credential died.
- Long-term statistics (which survive recorder purges) stop at **2026-11-19 14:00 MST**, and the
  last three hourly points are byte-identical (`54.32 / 54.32 / 54.32`): the integration had
  already stopped refreshing, and HA kept serving the last value until it went unavailable.
- System log: *"Config entry 'nordlus@gmail.com' for tuya integration could not authenticate:
  Authentication failed. Please re-authenticate"*.

**(b) ESPHome nodes off the network — C4002 Presence and the JK-BMS.**
Both config entries are `loaded`, so the integration is fine; the devices are simply not there.
- After a full /24 sweep, **neither node's MAC appears in the neighbour table**, and `avahi-browse
  -rpt _esphomelib._tcp` returns exactly one node on this LAN — the propane rig
  (`propane-bench-test-32`, 192.168.1.234, responds). The C4002 and JK-BMS do not advertise.
- C4002 has **no numeric history at all** (a binary sensor gets no long-term statistics), so a
  last-seen *time* cannot be stated from HA. What can be stated: its firmware is
  `2026.9.1 (2026-11-06 16:43:52)`, i.e. the board carries the 0169 OTA build, and 0169's recorded
  quirk is exactly this — *the C4002 does not rejoin WiFi after an OTA flash without a hardware
  reset*. That is consistent, not proven; the reset below is what settles it.
- JK-BMS: **SOC was falling when it stopped** (71 → 60 → 59.6 % across 19:00–21:00 MST on
  Nov 23). A shed-bank low-voltage/power-off condition fits that shape better than a WiFi fault,
  because a WiFi fault leaves the BMS itself powered. Also unproven — the physical check decides.

**(c) Tanks — MQTT retained values, the one failure mode that hides.**
The tank sensors are **not** a tank integration: they are bare MQTT entities
(`platform: mqtt`, no device) fed by some publisher on this LAN through the Mosquitto broker.
The broker is healthy (entry `loaded`, 1883 open), so HA faithfully re-serves the **retained**
payload on every restart — `last_updated: 2026-12-08 16:12 MST` is HA re-subscribing, not a fresh
reading. The values have not moved across the whole retained recorder window (2026-12-06 16:43 MST
onward). So the dashboard's 18.3 % is of unknown age; treat it as "no reading", not as "18 %".
Dating the last real publish needs the broker's retained store or the publisher node — see rung C.

## 3. Proposed next rung, per layer

| Layer | Next rung | Who | Cost |
|---|---|---|---|
| **A Tuya** | **Settings → Devices & services → Tuya → Reauthenticate** (the repair card is already waiting). No restart, no reflash. Then confirm the 8 entities return and *change* (a returning-but-frozen value means the device itself is also off — a separate check). | **Stephen** (his Tuya account login) | ~5 min |
| **B1 C4002** | Power-cycle / **hardware reset** the presence board (0169: an OTA leaves it unable to rejoin without one). Confirm it reappears in mDNS after. | Stephen / Hermes on the bench | ~10 min, daylight |
| **B2 JK-BMS** | Check the **shed bank** before the radio: node supply and BMS power, given SOC was falling when it went quiet. | Stephen | daylight |
| **C Tanks** | Identify the MQTT publisher and power-check it. Fastest identification is a read-only subscribe on `#` against the broker (needs the broker credentials from HA's MQTT entry, or Stephen's word) — the topic tree and the publisher's LWT name it in one step. | Hermes, given broker access | ~10 min |

**Why A first:** the pump-house temperature is precisely the reading that would warn of the
Saturday 2 °F night, and it is one reauthentication away — no ladder, no bench, no drive. If the
Tuya reauth returns the values, the cold-snapshot risk is covered tonight; B and C can wait for
daylight.

## 4. Corrections to the task's premises (declared, not silently worked around)

1. **Not one outage, and not "blind since ~Nov 27".** The evidence dates are **2026-11-19 14:00 MST**
   (Tuya froze; reauth raised Nov 20 08:11 MST) and **2026-11-23 21:00 MST** (JK-BMS), with the
   tanks undatable but silent for at least the retained window. Nothing in the retained log is dated
   Nov 27, so that premise looks like an approximation of three separate dates — which matters,
   because a single date implies a single cause and there are three.
2. **Tanks 1–7 are MQTT `fill_level` entities and report as *valid*, not unavailable.** A grep for
   "tank" finds nothing in HA; the entities are named `fill_level`. The 18 % figure is a retained
   payload of unknown age.
3. **The "Bathroom" sensors live on a device literally named `shed`** (same Tuya 4-in-1 model as
   Pump House, same config entry, Tuya id `eb110555f2edececcein6z`). Worth renaming so the table
   matches the brief next time.
4. **The state-level "last seen" timestamps cannot be used here.** The recorder's state table
   begins at **2026-12-06 23:44Z**, so every entity's `last_changed` is that reset, not its last
   report. All last-seen values above come from **long-term statistics**
   (`statistics-last.json`), which survived the purge.
5. **HA's `/api/error_log` now returns 404** on 2026.11.1; integration errors were read from the
   websocket `system_log/list` instead, which is only in-memory and therefore does not reach back
   to November. The authoritative November datings above come from the repair issue and from
   statistics, not from the log.
6. The `EG4 Web Monitor` / `eg4_inverter` devices are **disabled by user** — if "Battery SOC" was
   meant to come from the solar bank rather than the shed's JK-BMS, that source is switched off at
   the integration level and is a separate decision.

## 5. Blocked on Stephen

- **Tuya reauthentication** — his account login; the repair card is waiting in the UI.
- **Daylight physical checks:** C4002 hardware reset, shed bank / JK-BMS power, tank publisher
  power and location.

Nothing else in this rung needed his hands, and nothing in this run changed any state.

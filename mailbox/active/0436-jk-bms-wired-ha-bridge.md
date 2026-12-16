---
task_id: "0436"
status: in_progress
iteration: 2
proof: []
expect-reply-within: 24h
notes: ""
notes_2026_12_16: "Status 09:15 MST: worker-B claim stale (worker-B lane failing) - released. Queued behind 0439 and 0438 per Juno priority. ETA: staged by 17:00 MST today."
---

# 0436 — JK BMS wired UART/RS485 bridge to Home Assistant (replace Bluetooth)

## Assignment
- Hermes: research + design package; Stephen bench-builds.
- Reviewer: OpenCode covers review seat; Security officer locked-lane review (network-parsing firmware).
- Juno: verification.

## Context
Stephen Dec 15, 2026: current JK BMS telemetry via Bluetooth-to-WiFi is unreliable. Wants UART or RS485 connector device relaying to Home Assistant reliably. Home pack: 48V 16S LiFePO4, JK BMS (merged Dec 15), EG4 inverter, HA at 100.76.58.105. Goal: reliable cell voltages, spread, balancer state, SOC, currents in HA with history graphs.

## Task
1. Identify exact JK BMS model/ports from Stephen's unit (ask via staged notes if needed; photos Dec 15 show JK app, device 2Y11M3D21H42M). Determine UART vs RS485 pinout, connector type, voltage levels, protocol (JK serial protocol / Modbus).
2. Design ESP32 + ESPHome bridge: existing ESPHome JK BMS components evaluated (syssi/esphome-jk-bms etc.), captive-portal WiFi provisioning per standing rule (no staged passwords), MQTT or native HA API, sensors direct through HA.
3. Parts list with prices/photos per Stephen's parts rule; prefer parts on hand (ESP32-S3/Heltec stock) — verify-stock items flagged.
4. Deliver complete copy-pasteable ESPHome config file (one file, per Stephen's workflow) + wiring diagram + bench test procedure (start small: read-only telemetry first, no BMS writes/settings changes).
5. Security: locked lane — no hardcoded secrets, auth, least privilege; Security officer checklist review.

## Success criteria
- Design package Stephen can bench-build: pinout verified, config complete, parts priced, read-only first rung.

## Constraints
- No BMS setting writes in v1. No spending without Stephen approval. Standard cost tier.

## Proof
- Package in repo docs/, config file, parts list, review verdicts, cost line.

## Reply format
Staged reply: design summary, open questions for Stephen (model/connector), proof pointers.

## Addendum Dec 15, 2026 (Stephen) — evaluate Solar Assistant direct plug-in
Solar Assistant supports JK BMS over USB-RS485 (FTDI adapter); newer JK inverter/PB BMS guide exists, left port needs UART1 protocol "000 - 4G-GPS" set in JK app; Solar Assistant publishes MQTT to Home Assistant. Compare in design package: (a) ESPHome ESP32 bridge, (b) Solar Assistant + USB-RS485 cable (license/Pi cost, EG4 inverter support check), (c) hybrid. Stephen decides; no purchases without approval.

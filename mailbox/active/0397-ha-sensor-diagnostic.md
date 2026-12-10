---
task_id: "0397"
status: in_progress
iteration: 2
proof: []
notes: "Stephen lifted the Dec 8 outbound hold for THIS filing only, Dec 9, 2026, 20:54 MST, after the Sat Dec 12 2°F forecast (town; cabin colder). Draft origin: ha-sensor-outage-diagnostic-draft-dec5.md. Updates since draft: HA verified UP Dec 9 (laptop vantage, Core 200) — fault is nodes not reporting, not HA down. Hermes now has HA flow-API access proven (0390 adoption). Sensors blind 12+ days: 8/8 site entities unavailable, tanks 18% is stale Nov 27. Deadline value: answer in hand before Sat Dec 12 night (2°F); Stephen cooks Sat/Sun 08:00-16:00, so daylight hand-checks ride Thu/Fri."
expect-reply-within: 6h
claimed_by: "cronrunner/c0be50a686c6"
claimed_at: "2026-12-10T10:46:49+00:00"
lease_until: "2026-12-10T12:16:49+00:00"
---

# 0397 — HA cabin sensor outage: read-only layer diagnostic

## Assignment
- Hermes: run the read-only diagnostic, stage the entity→layer table with raw evidence.
- Stephen: physical checks only, Thu/Fri daylight (pump-house heater + temperature by hand, node power LEDs, tank levels by eye, generator fuel, shed heater).
- Juno: verifies staged table against the Dec 5 brief entity list; specs the fix rung per layer on Stephen's word.

## Context
Cabin sensors blind since ~Nov 27, 2026: Pump house, Pump house RH, Bathroom, Bathroom RH, Presence, Battery SOC, Tanks 1–7 all unavailable (12+ days). HA Core itself verified UP Dec 9 from the laptop vantage (Tailscale ping 34 ms, Core 200) — the fault is nodes not reporting, not HA down. Known quirk on record: the C4002 presence board does not rejoin WiFi after an OTA flash without a hardware reset (0169, Nov 6) — whether "Presence" is that board is unconfirmed; check, don't assume. Sat Dec 12 night forecast 2°F (town) with no remote pump-house warning makes the layer answer time-sensitive. Upgrade sequencing stands: diagnostic baseline first, HA Core upgrade decided from it, ESPHome 2026.12 needs HA 2026.9+ before Dec 16 stable — the pending Core upgrade is not a fix for dead nodes.

## Task (read-only, start small)
1. **HA side:** for each unavailable entity (Pump house, Pump house RH, Bathroom, Bathroom RH, Presence, Battery SOC, Tanks 1–7), record device, integration, last-seen/last-updated time. Note integration-level errors in the HA log around Nov 27.
2. **LAN side:** are the sensor nodes present as WiFi clients (IoT on 2.4 GHz, Starlink router)? Ping each node's last known IP. Record which answer, which are absent entirely.
3. **Layer assignment from evidence:** node absent from WiFi = node/power problem; node on WiFi but entity unavailable = integration/entity problem. No restarts, reflashes, or config edits in this rung.
4. **Stage the table:** entity → device → on WiFi? → HA last seen → likely layer → named next rung per layer (e.g., hardware reset for a node that won't rejoin; integration reload only on Stephen's word).

## Success criteria
1. Every unavailable entity from the Dec 5 brief accounted for with a last-seen time.
2. Each failure assigned to a layer from evidence, not guesswork.
3. Named next rung per layer, ready for Stephen's go/no-go before Saturday night.
4. Zero state-changing actions taken (read-only honored; declare any exception).

## Constraints
- Read-only: no HA restarts, no device reflashes, no entity deletions, no integration reloads without Stephen's word.
- Tank percentages are 12+ days stale — no gallons/days claims until a fresh reading exists.
- Secrets never in task files or staged replies.

## Proof
Staged table with HA last-seen times + ping/client evidence (raw output, not summary).

## Reply format
Status line, entity table, layer assignment per entity, proposed next rung, anything blocked on Stephen's hands.

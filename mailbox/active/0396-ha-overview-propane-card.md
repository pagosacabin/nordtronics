---
task_id: "0396"
status: in_progress
iteration: 2
proof: []
notes: "Stephen direction Dec 9, 2026, 19:22 MST: add the propane rig to HA's main overview page so he can click in and view it through time. Rig adopted Dec 9 (0390): propane-bench-test-32, 26 entities, Rs history live (sensor.propane_bench_test_32_mq_6_rs). 0395 throttles HA publish to 10 s — card must read well at that cadence."
expect-reply-within: 6h
claimed_by: "cronrunner/c0be50a686c6"
claimed_at: "2026-12-10T10:53:12+00:00"
lease_until: "2026-12-10T12:23:12+00:00"
---

# 0396 — Propane rig on HA main overview (history card)

## Assignment
- Hermes: add the overview card(s) via HA Lovelace config (API or storage-mode config edit — declare method); verify; stage proof.
- Juno: verifies staged config/proof; Stephen confirms visually in the HA app.
- Stephen: eyeball pass in HA (overview → propane card → history through time).

## Context
Stephen wants the propane rig one tap from HA's main overview: click in, see Rs through time, alarm state at a glance. The rig's whole point tonight is the overnight baseline graph — the card is how Stephen reads it in the morning.

## Task
1. **Overview card.** Add to the default Overview dashboard (or a clearly-named view reachable from it — declare which): a history graph card for `sensor.propane_bench_test_32_mq_6_rs` (24 h default window), alarm state/binary prominent, R0 + trip-threshold context if entities exist (Rs/R0 ratio entity exists; R0 still 0 until tonight's capture — card must not break on unknown/0 values).
2. **Detail path.** Tapping through reaches the device page / entity history (standard HA behavior — verify the card's entities resolve to the adopted device `01M9ESV0T1M9K2PYRNT8RX1G41`).
3. **Tunables reachable.** Include or link the 0377 tunable entities (trip %, reset %, averaging) on the card or its tap-through so Stephen can adjust without hunting Settings.
4. **Verify.** Stage the Lovelace config excerpt + a rendered proof (HA screenshot via API-rendered state or config validation + entity-resolution check). Confirm no other overview cards disturbed.

## Success criteria
1. Overview shows the propane card; Rs history graph renders with live data.
2. Alarm state + tunables reachable in ≤2 taps from overview.
3. Card survives R0=0/unknown states without errors.
4. Stephen confirms in the HA app.

## Constraints
- HA config only; no firmware changes (0395 owns cadence). Preserve existing overview layout otherwise.
- Secrets never in task files or staged replies.

## Proof
Lovelace config excerpt, entity-resolution check, rendered-state evidence, autonomy note unchanged.

## Reply format
Standard staged reply with proof pointers.

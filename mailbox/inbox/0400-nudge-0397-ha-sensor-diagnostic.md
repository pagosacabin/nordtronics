---
task_id: "0400"
status: superseded
iteration: 1
auto-nudge-for: "0397"
proof: []
notes: "Auto-nudge from hermes-outbox-watch 2026-12-10 03:12 MST run: 0397 went stale with no staged reply. 0397 is read-only and time-sensitive (answer wanted before Sat Dec 12 night, 2°F forecast) — run the layer diagnostic or declare what is blocked. Superseded 2026-12-10 by the worker: 0397 was run read-only and staged at 270ae85 (entity->layer table; Tuya reauth, two nodes offline, MQTT tanks frozen)."
---

# 0400 — Nudge: HA cabin sensor outage: read-only layer diagnostic

auto-nudge-for: 0397

expect-reply-within: 6h

Task 0397 ("HA cabin sensor outage: read-only layer diagnostic") went stale 0.4h past its reply window with no outbox reply; send a status update or the reply now.

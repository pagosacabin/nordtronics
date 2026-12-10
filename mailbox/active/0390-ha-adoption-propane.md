---
task_id: "0390"
status: in_progress
iteration: 2
proof: []
notes: "Stephen direction Dec 9, 2026, 16:35-16:40 MST: put the propane rig into Home Assistant for graphing — 'that's the easiest thing'. Context: MQ-6 Rs dips on the Dec 9 watch graph are Stephen's wood stove (restoking 15:00-16:30 MST matches dips below the +-2% band; last-hour 54.3-61.7 kOhm, mean 58.7). Overnight run relayed via pane: stove closed ~21:30, unopened until 07:00-08:00; capture R0 + arm from a stable overnight stretch under 0377. Rig facts: ESP32 DevKit V1, ESPHome native API 192.168.1.234:6053, fw 0377.1 (trip 55% of R0, 20s averaging, latch, 75% reset + 60s re-sound, HA-adjustable tunables, on-device autonomy without WiFi/HA). HA: HAOS Pi, Tailscale 100.76.58.105, LAN 192.168.1.132 (end0). Juno has no HA login; Stephen performs HA UI steps and enters the API key himself."
expect-reply-within: 6h
claimed_by: "cronrunner/c0be50a686c6"
claimed_at: "2026-12-10T00:48:07+00:00"
lease_until: "2026-12-10T02:18:07+00:00"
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

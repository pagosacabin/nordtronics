---
task_id: "0436"
status: staged
iteration: 2
proof:
  branch: hermes/0436-jk-bms-ha-bridge
  sha: 5d047abab86e7a1d410a9c11730871e669c395f6
  run: none
  run_reason: >-
    No CI run starts for this push. Enumerated: .github/workflows has six files
    and none covers docs/ — android-build.yml (push branches:
    [android-toolchain-setup]), android-companion-v0.yml (branch allow-list +
    paths android/companion-v0/**), backend.yml (paths backend/**),
    detection-sim.yml (paths python/detection-sim/**), platformio.yml (paths
    firmware/tank-monitor/**, firmware/node-v1/**, firmware/wildfire-node-v1/**,
    python/detection-sim/**), website-check.yml (push branches: [main,
    hermes/0068-site-email-refresh, hermes/0070-site-rewrite,
    hermes/0093-website-specs-refresh]). `gh run list --branch
    hermes/0436-jk-bms-ha-bridge -R pagosacabin/nordtronics` returned nothing.
    Evidence is the local esphome config + compile logs under mailbox/files/0436/.
  files:
    - docs/jk-bms-ha-bridge/README.md
    - docs/jk-bms-ha-bridge/jk-bms-bridge.yaml
    - docs/jk-bms-ha-bridge/secrets.yaml.example
    - docs/jk-bms-ha-bridge/wiring.md
    - docs/jk-bms-ha-bridge/wiring.svg
    - docs/jk-bms-ha-bridge/parts-list.md
    - docs/jk-bms-ha-bridge/bench-test.md
    - docs/jk-bms-ha-bridge/.gitignore
  evidence:
    - mailbox/files/0436/esphome-config.log
    - mailbox/files/0436/compile.log
cost:
  model: deepseek-flash
  api_calls: unknown
  input_tokens: unknown
  input_cache_hit_tokens: unknown
  input_cache_miss_tokens: unknown
  output_tokens: unknown
  total_tokens: unknown
  search_requests: unknown
  rate_window: off-peak
  rates_used: "$0.15/M input miss, $0.003/M input hit, $0.60/M output"
  cost_usd: unknown
expect-reply-within: 24h
claimed_by: "cronrunner/c0be50a686c6"
claimed_at: "2026-12-16T18:15:00+00:00"
notes: >-
  DESIGN PACKAGE (no hardware flashed, no bench build yet). Branch
  hermes/0436-jk-bms-ha-bridge @ 5d047ab (off main fc0cb3b); docs/jk-bms-ha-bridge/
  = README (model/port ID, protocol, options a/b/c, recommendation, security,
  open questions), jk-bms-bridge.yaml (complete ESPHome config, skeleton-derived),
  wiring.md + wiring.svg, parts-list.md, bench-test.md, secrets.yaml.example.
  WHAT IS VERIFIED on the worker host: esphome config jk-bms-bridge.yaml with
  ESPHome 2026.9.1 and github://syssi/esphome-jk-bms@3.1.0 -> "Configuration is
  valid!", 53 named entities, switch: [] (so the firmware is read-only by
  construction); esphome compile -> Successfully compiled program, RAM 30.4%
  (103883/341760 B), Flash 47.2% (865211/1835008 B); skeleton check-secrets.sh
  passes. Logs committed at mailbox/files/0436/. WHAT IS NOT VERIFIED: no BMS
  was connected, no board flashed — the bench rung is bench-test.md. OPEN
  QUESTIONS FOR STEPHEN: (1) BMS model/connector (label photo or app Device Info)
  — the original JK-B uses a 4-pin JST 1.25 mm GPS port that is 3.3 V UART-TTL,
  the JK-PB/inverter uses RJ45 RS485; the config is identical for both, only the
  connector changes (wiring.md A/B); the app's device name 2Y11M3D21H42M is a
  label, not a model; (2) UART1 Protocol No. must be 000 (4G-GPS V4.2) — DECLARED
  as the one manual BMS setting change, done by Stephen in the JK app, not by
  firmware (the component's frames are 4E 57, and Solar Assistant reports 001
  gives erratic readings); (3) which option: (a) ESPHome bridge recommended
  (~$15-25 isolation parts, ESP32-S3 on hand $0), (b) Solar Assistant ($59
  software / $179-229 device, + Seplos $29 cable or JK RS485 module ~$11 +
  FTDI USB-RS485), (c) both if EG4 inverter telemetry is wanted; (4) approval
  for the parts; (5) whether inverter telemetry is wanted. SAFETY: the GPS port
  GND is B- (full pack voltage to B+), so galvanic isolation is mandatory.
  DEVIATIONS: (i) the text of "Stephen's parts rule" is not anywhere in the repo
  (grep) so the task's own wording was applied literally (prices, prefer on-hand,
  flag verify-stock); marketplace prices are single-listing and flagged verify;
  vendor photos are linked rather than downloaded/committed; (ii) cost fields are
  unknown because this harness does not expose per-call usage. HOUSEKEEPING: a
  concurrent worker-B checkout switched the shared worktree branch mid-run; the
  commit briefly landed on hermes/0442-visual-overhaul, was moved to
  hermes/0436-jk-bms-ha-bridge, and that branch was reset to fc0cb3b unchanged.
  A stale local branch hermes/0436-jk-bms-wired-ha-bridge (c22d325, an unmerged
  0435-evidence commit from a dead worker-B tick) was left untouched; this reply
  uses the new branch name hermes/0436-jk-bms-ha-bridge.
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

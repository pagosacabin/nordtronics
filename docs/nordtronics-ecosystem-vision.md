# Nordtronics Ecosystem — Vision Draft

_Drafted Dec 15, 2026 from Stephen's direction that evening. Draft only — not filed, not in the repo, nothing here is a commitment until Stephen edits/approves it._

## The idea in one paragraph

Nordtronics stops being a pile of one-off sensors and becomes one system a client buys whole: battery monitoring, cistern level, propane detection, and wildfire early warning, all reporting into one local hub with the same provisioning, the same app/alerts, and the same install playbook. Stephen's own cabin is the proving ground — every module runs there first, in anger, through a winter, before it goes on a client's property. The battery module is the anchor: every off-grid client already wants to know what their pack is doing, and that want carries the hub sale that the other modules plug into.

## Modules — what exists, what's next

| Module | State today (Dec 15, 2026) | Next rung |
|---|---|---|
| **Battery monitoring (JK BMS bridge)** | JK BMS in Stephen's 48V pack, today read over an unreliable Bluetooth-to-Wi-Fi link. Task 0436 filed: design package comparing an ESP32 UART/RS485 → ESPHome bridge vs. a direct Solar Assistant plug-in (USB-RS485, MQTT into Home Assistant) vs. hybrid. Read-only telemetry is rung one. | 0436 design package, then bench build. Locked-lane security review (firmware that parses serial/network input). |
| **Cistern level** | Built and running: ESP32-S3 / ultrasonic sensor, Heltec LoRa 32 V4, LoRa → MQTT → Home Assistant. Connector swap to smaller inline pairs still pending a daylight slot. | Harden into a repeatable install: enclosure, connector standard, provisioning flow a client install can reuse. |
| **Propane detection** | MQ-6 rig proved on breadboard (0377 iteration 10); 0428 protoboard build package staged. Rig disarmed; clean-air baseline (S_air) and R0 unresolved, thresholds unverified. Doctrine: alert before explosive — warn ~10% LEL, alarm ~25% LEL. Stephen holds final arming. | Stephen's protoboard build → baseline at the tank → thresholds → arming call. No client version until his own unit is armed and trusted. |
| **Wildfire early warning** | LoRa property-line network in design/prototype: environmental telemetry only (no cameras/mics/location), consensus in the base station — one node rising = Watch, ≥2 = alert, never auto-escalate on a single node. Role probed at boot (sensors present = node, absent = base), captive-portal config. | Phase-1 prototype on Stephen's property line; PCB fab stays JLCPCB standard + batching (express ruled out Dec 15 on his actual $94.54 DHL / $64.66 FedEx checkouts). |

## The common platform — rules every module inherits

These are already Stephen's standing calls; the ecosystem just makes them explicit so every task spec builds toward the same system:

- **Local-first, open-source where possible.** The hub runs on the client's property; no module depends on a paid cloud to do its job.
- **One hub.** Home Assistant-style hub today (Stephen's runs HAOS on a Pi). Client hub hardware is an open decision — see below.
- **Same provisioning everywhere.** Captive-portal Wi-Fi setup, no staged password files; Stephen (or the client) enters credentials. MQTT broker is a firmware default, never a portal field.
- **Per-install API keys** for anything reaching the backend — QR or short code, individually revocable, no secret baked into an app or firmware image.
- **Designed for the broader market from the start** — easy and secure for a non-technical client, not just for Stephen. No baked-in-key shortcuts.
- **Start small, then go big.** Breadboard proves the circuit, protoboard makes it stable/mobile, field test, then client version. Each rung proven before the next.
- **Security lanes.** Anything parsing network/serial input (backend API, MQTT, captive portal, JK bridge) gets the locked-lane checklist review; display/play work gets generic review.
- **Alerts must actually reach a human.** Any surface that can ask the owner something must also alert them — a question sitting unseen is the failure mode (Stephen, Dec 14).

## Hub hardware — the open decision

Stephen asked Dec 15 whether HAOS can run on something cheaper than a Raspberry Pi (Pi prices are, his words, stupid):

- **HAOS officially supports Raspberry Pi and x86-64 mini PCs.** Orange Pi is not on the official HAOS list.
- **Home Assistant on Orange Pi** works via Docker/Armbian, but loses the managed add-on store — which matters, since Stephen's own setup leans on add-ons (SSH, herdr).
- **Used x86 mini PC** is often the cheapest real answer: official HAOS x86 image, more power than any Pi, frequently cheaper than a Pi 5 kit right now.
- A **Solar Assistant host** (if 0436 goes that way) needs far less — Pi 3B+ class is plenty — so hub choice and battery-bridge choice interact. Decide them together, after 0436 reports.

## What this changes about how we build

1. New module work gets spec'd against this document: same provisioning, same hub, same alert path — or an explicit reason it differs.
2. Stephen's cabin is the reference install. If a module isn't running there, it isn't a product yet.
3. Client packaging (what's bundled, what's an add-on, pricing) waits until at least battery + one sensor module are client-repeatable. No pricing invented here.

## Decisions owed (Stephen, one at a time)

1. Does this draft say what you meant? Edit freely — especially the module order and the anchor-module claim.
2. After 0436: ESPHome bridge vs. Solar Assistant vs. hybrid — that pick shapes the hub.
3. Client hub standard: used x86 mini PC vs. Pi vs. Orange Pi/Docker — after the bridge pick.
4. Where this lives once approved: repo `docs/` (per the standing docs-in-repo rule) via a Hermes task, or stays a working draft.

## One umbrella (Stephen, Dec 15, 2026)
One look, one feel: every captive portal, dashboard, and module interface looks the same, feels the same, operates the same. A client who learns one Nordtronics module has learned them all.

# Parts list — JK BMS wired bridge (task 0436)

Prices checked 2026-12-16. **Marketplace prices are single-listing quotes and are
flagged `verify` — check stock and price at purchase.** No purchase without
Stephen's approval; three items are on hand at $0.

## Option (a) — ESPHome bridge (recommended)

| # | Part | Qty | Price | Source / note | On hand? |
|---|---|---|---|---|---|
| 1 | ESP32-S3 devkit, N16R8 (`esp32-s3-devkitc-1`) | 1 | **$0** | on-hand stock (the n16r8 bench boards use exactly this board) | ✅ on hand |
| 2 | UART-TTL isolator module (ADuM1201-based, 2-channel: AI/AO + BI/BO) | 1 | ~$10–12 · *verify* | e.g. the "UART-TTL isolator" modules linked from YamBMS `Galvanic_isolation.md`; or an ADuM1201 breakout (electropeak $1.50, eBay $2.24) with your own level pins | ❌ buy |
| 3 | Isolated DC-DC 3V3→3V3 (B0303S / B0505S-1W-3V3) | 1 | ~$3–6 · *verify* | same YamBMS isolation note ("B0303S = 3V3-to-3V3") | ❌ buy |
| 4 | 4-pin JST 1.25 mm pigtail (GH1.25-4P) | 1 | ~$2 · *verify* | the BMS ships with a GPS harness — reuse it if Stephen has it | ⚠ maybe |
| 5 | USB-C 5 V supply + cable | 1 | $0–8 | likely on hand; any 5 V USB charger | ⚠ maybe |
| | **Total (a)** | | **~$15–25** | | |

Notes:
- The isolator + DC-DC can be bought as one "isolated UART" board, which is
  simpler than two modules. Any board that provides galvanic isolation on both
  data lines AND its own supply is acceptable.
- Alternative if Stephen prefers a ready-made bridge: an isolated RS485 board
  (M5Stack ISO485 ~£9 / €11.43 at retail) is only needed for variant B (JK-PB);
  for an original JK-B you still need the UART-TTL isolation.

## Option (b) — Solar Assistant

| # | Part | Qty | Price | Source |
|---|---|---|---|---|
| 1 | Solar Assistant **software only** (your own Raspberry Pi) | 1 | **$59** | solar-assistant.io/shop |
| 2 | Solar Assistant **device with software** (1.8 GHz) | 1 | **$179** | solar-assistant.io/shop |
| 2b | … faster device (2.4 GHz) | 1 | **$229** | solar-assistant.io/shop |
| 3 | Seplos battery USB cable (JK-PB via RS485) | 1 | **$29** | solar-assistant.io/shop |
| 4 | **Original JK-B:** JK BMS RS485 module | 1 | ~$11 | eBay listing (single-listing price, *verify*) |
| 5 | **Original JK-B:** USB-RS485 adapter, FTDI chip | 1 | ~$15–20 · *verify* | SA says "not TTL, FTDI recommended" |
| 6 | Raspberry Pi (if software-only) | 1 | ~$60–100 · *verify* | not sold by SA |

Stephen decides; Solar Assistant's own shop prices are list, the rest are
marketplace quotes.

## Option (c) — hybrid

(a) + (b): the $15–25 of (a) plus the SA cost. Only if inverter telemetry is wanted.

## What is NOT needed

- No Bluetooth dongle, no phone in the loop, no cloud account.
- No MQTT broker: the config uses the native HA API (optional later).
- No BMS-side hardware modification: the GPS socket is a plug-in connector.
- No `VBAT` connection (pin 4 is left open).

## Photos

Product photos live on the linked listings rather than in the repo: vendor
imagery was not downloaded or committed. Each row's source is the listing
to inspect for a picture and the exact variant. If Stephen wants photos on the
parts sheet, they can be pulled from those listing pages before ordering.

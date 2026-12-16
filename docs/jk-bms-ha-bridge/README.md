# JK BMS wired bridge to Home Assistant — design package

Task 0436. Design package only: nothing here has been flashed onto hardware yet.
Everything marked **(verified)** was checked on this host or against the cited
upstream source on 2026-12-16; everything else is design.

| File | What it is |
|---|---|
| `README.md` | this package: model/port identification, protocol, option comparison, recommendation, security, open questions |
| `jk-bms-bridge.yaml` | complete copy-pasteable ESPHome config (skeleton-derived, read-only) |
| `secrets.yaml.example` | placeholder only — the real `secrets.yaml` is local, mode 600, never committed |
| `wiring.md` / `wiring.svg` | the two wiring variants (original JK-B vs JK-PB/inverter), pin tables, isolation rule |
| `parts-list.md` | BOM with prices, what is on hand, what to buy, what to verify |
| `bench-test.md` | bench procedure, read-only first rung |

## 1. What this solves

The house pack (48 V 16S LiFePO4, JK BMS merged Dec 15) is read by the JK phone app
over Bluetooth-to-WiFi, and that link is unreliable. This replaces the radio hop
with a wire: the BMS's own serial port → a galvanically isolated UART-TTL stage →
an ESP32 running ESPHome → the native Home Assistant API. No Bluetooth, no phone,
no cloud.

## 2. Your BMS — what is known, and the one question

**Known:** from the Dec 15 photos — the JK app, device name `2Y11M3D21H42M`.
The JK app's device name is a generated label, **not** a model number. Nothing in
the task or the repo names the model, the hardware version, or the software version.

**What to send (one photo or three lines from the app):** the BMS label
(`JK-…` printed on the case) *or* the app's Device Info page showing **Model**,
**Hardware** and **Software** version. The model decides which wiring applies:

| | Original JK-B (`JK-BD…`, `JK-B1A…`, `JK-B2A…`, `JK-BD4A…`) | JK inverter BMS — "JK-PB" (`JK-PB2A16S20P`, …) |
|---|---|---|
| Serial port | 4-pin JST **1.25 mm** socket labelled `GPS` (also silkscreened `RS485` on some boards) — it is **UART1, 3.3 V TTL** | RJ45 sockets (`RS485-1`, `RS485-2`, `CAN`), plus DIP-switch address |
| Electrical | 3.3 V TTL only — **not RS485** despite the label | RS485 differential |
| Protocol setting | UART1 Protocol No. — set **000** (4G-GPS V4.2) | settable: **000** for single-UART-TTL use, **001** RS485 Modbus with an address for a bus |
| Wiring variant | `wiring.md` §A | `wiring.md` §B |

**Why this is the one blocker before a bench build:** the connector differs, so
the cable differs. Everything else in this package is written so it works for
either once the model is known — the config is identical for both (115200 8N1,
protocol 000, read-only), only the physical connector and one app setting change.

## 3. The port facts behind the wiring

- The `GPS` port (sometimes silkscreened `RS485`) on the original JK-B is
  **3.3 V UART-TTL at 115200 baud**, 4-pin JST 1.25 mm, pin order **GND, RX, TX, VBAT**
  (VBAT = full battery voltage, e.g. ~56 V on a 48 V pack). Source: YamBMS
  `documents/README/BMS_JK-B.md` (Sleeper85/esphome-yambms, fetched 2026-12-16).
- ⚠️ **The GPS port's `GND` is bonded to `B-` (battery negative) — the full pack
  voltage is present between that GND and `B+` even when the BMS is in protection.**
  Wiring the BMS GND straight to an ESP32 that shares ground with anything else
  (inverter ground, a shunt, a scope probe) bypasses `P-` and can be dangerous.
  **Therefore the link must be galvanically isolated** — a UART-TTL isolator plus
  an isolated DC-DC (both ~$5–15, see `parts-list.md`). This is not optional
  polish; it is the one hard wiring rule in this package. (Source: YamBMS
  `BMS_JK-B.md` caution block + `Galvanic_isolation.md`.)
- A second, cheap confirmation: the JK gauge app itself, when connected, shows
  the same values. If the wired read matches the app, the protocol is right.

## 4. Protocol: set UART1 Protocol No. = **000** (4G-GPS V4.2)

`syssi/esphome-jk-bms` (the component this config uses) talks the
**4G-GPS Remote module Common protocol V4.2** frame format (`4E 57 …` requests).
Newer firmware (v19) can ship with UART1 set to **001 — JK BMS RS485 Modbus V1.0**.
Solar Assistant's own troubleshooting page reports that 001 "still connects" but
"the readings are not reliable" and instructs users to set **000** — the same
instruction applies here.

In the JK app, on the phone:

> Settings → scroll down to **Data and Communication** → **UART1 Protocol No.** →
> select **000 – 4G-GPS Remote module protocol V4.2** → **OK** to save.

**Declared deviation from "no BMS writes":** this is a *BMS setting*, set by hand
in the JK app — not by our firmware. The firmware in this package cannot write
anything (it declares no `switch:` at all, verified: `switch: []` in the validated
config). Names the setting as the one manual step of the bench build.

If this is a **JK-PB inverter BMS** instead: the app also has `UART1 Protocol No.`
— set it to 000 for this single-bridge wiring, or use the RS485 path in `wiring.md` §B
and a Modbus address.

## 5. The three options Stephen asked to compare

Prices are the vendor's own list on 2026-12-16 (solar-assistant.io/shop); marketplace
figures are single-listing prices and are flagged "verify".

### (a) ESPHome ESP32 bridge — **recommended**

| | |
|---|---|
| Hardware | ESP32-S3 board **on hand $0** + isolated UART-TTL stage ~$10–20 + 4-pin JST1.25 cable ~$2 (or reuse the BMS's GPS harness) |
| Software | ESPHome 2026.9.1 (already installed, already the house standard), external component `syssi/esphome-jk-bms` 3.1.0 (MIT, pinned in the YAML) |
| Licence | none |
| Runs on | the ESP32 itself — no extra always-on computer |
| HA path | native ESPHome API (encrypted), local only |
| Entities | 53 (pack V/I/SOC, per-cell 1–16, min/max/delta cell, temperatures, balancing, charge/discharge state, error bits, device info) |
| History | HA recorder — same as any HA entity |
| Weakness | no inverter telemetry; single battery string per UART (fine — one pack); an old-BMS quirk: adding *every* sensor can overflow the stack (we included a subset; see `jk-bms-bridge.yaml` notes) |
| Effort | one `esphome run`, portal WiFi join, adopt in HA — the same path the propane board took |

### (b) Solar Assistant + USB-RS485

| | |
|---|---|
| Software | **$59** (software-only, runs on your own Raspberry Pi) or **$179 / $229** pre-built device (1.8 / 2.4 GHz) — *device with software* |
| Cable | Seplos battery USB cable **$29** (for JK-PB over RS485); for the original JK-B: **JK BMS RS485 module** (~$11 eBay listing) **+ USB-RS485 (FTDI) adapter** (~$15–20) |
| Runs on | a Raspberry Pi — **not included** in the $59 software-only option; an always-on Pi is another computer to own |
| HA path | publishes to Home Assistant (its own MQTT / official HA integration) |
| Bonus | SA can *also* read the **EG4 inverter** (EG4 is on SA's supported list; e.g. IV-XP-IN and FlexBOSS 21 connect as `luxpower`, the 6500EX as `voltronic`) and gives its own dashboard, automations and cloud/API access |
| Weakness | licence + another always-on device; JK quirks (the 001-vs-000 errata above); not under our firmware control; one more thing to update |
| Verdict | the right answer **only if** Stephen also wants inverter monitoring from the same dashboard |

### (c) Hybrid

**ESPHome bridge for the BMS + Solar Assistant for the inverter** — valid and has no
overlap: ESPHome owns the battery telemetry, SA owns the inverter. The cost is
option (b)'s $59 plus a Pi plus the cable. Only worth it if inverter data is wanted;
if it is wanted, SA is the only tool on this list that reads an EG4, so (c) becomes
"do (a) and (b) side by side".

### Recommendation

**Start with (a).** It is on-hand hardware + ~$15 of isolation parts, it needs no
licence and no always-on Pi, it is read-only by construction, and its config is
already written and validated (`esphome config` → *Configuration is valid!*,
ESPHome 2026.9.1, component 3.1.0, 53 entities). Add Solar Assistant later if the
inverter's own numbers are wanted — it does not conflict with (a).

## 6. Recommended architecture (option a)

```
   JK BMS serial port (UART1, 3.3 V TTL, 115200 8N1)
              │  GND  RX  TX     (VBAT unused)
              ▼
   ┌───────────────────────────┐
   │  UART-TTL isolator module │  ← galvanically isolated, V1 side
   │   + isolated DC-DC (3V3)  │
   └────────────┬──────────────┘  ← V2 side is ESP32 ground
                │ 3V3 GND TX RX
                ▼
        ESP32-S3 devkit (on hand)
          • ESPHome 2026.9.1 + syssi/esphome-jk-bms 3.1.0
          • wifi: AP + captive_portal → joins the house WiFi through its own page
          • api: encrypted native HA API  ──────►  Home Assistant  10.76.58.105
          • ota: esphome                      (history graphs from HA recorder)
```

Read-only: the YAML declares **no** `switch:` entries (`switch: []` in the validated
config), so there is no path for the firmware to write a BMS setting. v1 = telemetry.

Full config: `jk-bms-bridge.yaml`. It is the house skeleton
(`firmware/skeleton/esphome-base.yaml`, three layers: portal provisioning →
firmware defaults → per-device settings) with the JK BMS project section appended.

## 7. Verification done on this package

Run on the worker host, ESPHome **2026.9.1** with the external component fetched
from `github://syssi/esphome-jk-bms@3.1.0`:

```
$ esphome config jk-bms-bridge.yaml
INFO ESPHome 2026.9.1
INFO Updating https://github.com/syssi/esphome-jk-bms.git@3.1.0
...
switch: []
INFO Configuration is valid!

$ firmware/skeleton/check-secrets.sh secrets.yaml jk-bms-bridge.yaml
WARNING: setup_ap_password is the public bench default (provision-me).
Set a unique value per board before it leaves the bench.
OK: secrets.yaml carries a per-device key (32 bytes); safe to flash.
```

Compile (`esphome compile jk-bms-bridge.yaml`, ESPHome 2026.9.1, esp-idf):

```
RAM:   [===       ]  30.4% (used 103883 bytes from 341760 bytes)
Flash: [=====     ]  47.2% (used 865211 bytes from 1835008 bytes)
INFO Successfully compiled program.
```

That proves the YAML parses, the component pin resolves, the UART/modbus/JK BMS
chain is accepted by the component's schema, and the config is read-only. It does
**not** prove the BMS answers — that is the bench rung (`bench-test.md`).
The compile log is in the task's evidence directory (`mailbox/files/0436/`).

## 8. Open questions for Stephen (needed before a bench build)

1. **Model / connector** — please send a photo of the BMS label, or the app's
   Device Info page (Model / Hardware / Software). The connector (JST 1.25 mm GPS
   vs RJ45) decides which wiring variant (`wiring.md` A or B).
2. **UART1 Protocol No.** in the app — currently 000 or 001? (If 001, set 000 in
   the app, §4.)
3. **Option** — (a) ESPHome bridge (recommended), (b) Solar Assistant, (c) both.
4. **Approval for small parts** — the isolated UART-TTL stage (~$15–25, see
   `parts-list.md`). The ESP32-S3 board and ESPHome are on hand $0. No purchase
   without your word.
5. **Inverter telemetry** — do you also want the EG4's own numbers in HA? If yes,
   that is option (b)/(c) and it is the only way on this list.
6. **Location** — where will the ESP32 live? Needs a spare USB supply near the
   pack and the house WiFi at that spot.

## 9. Security (locked-lane scope for the Security officer)

| Item | State |
|---|---|
| WiFi credentials | **never committed or staged**: the board raises its own setup AP + captive portal; house passphrase is typed on the phone and stored in NVS on the board (skeleton layer 1) |
| API credential | per-device 32-byte key in a local, uncommitted `secrets.yaml` (mode 600); `check-secrets.sh` refuses a placeholder / wrong length / missing file |
| OTA | ESPHome OTA enabled (skeleton default). Residual: no OTA password. Hardening option: add `ota: password: !secret ota_password`. Flagged, not applied (skeleton convention) |
| Firmware writes | none: read-only, `switch: []`. No MQTT broker, no cloud path |
| Network parsing | the only external input is the BMS's serial frames; handled by the pinned MIT component `syssi/esphome-jk-bms` 3.1.0 |
| Electrical safety | galvanic isolation required (see §3) — this is a safety control, not just noise |
| Supply | ESP32 on a 5 V USB supply; the BMS VBAT pin on the GPS port is **not** used |

## 10. Sources (fetched 2026-12-16)

- `syssi/esphome-jk-bms` — README (supported devices, UART-TTL/BLE), `esp32-example.yaml`
  (UART config shape), `components/jk_bms/__init__.py`, `components/jk_modbus/__init__.py`
  (schema, `jk_modbus_id` required, ESPHome ≥ 2026.1.0), `docs/protocol-design-uart-ttl-gps-port.md`
  (`4E 57` frames). Latest release 3.1.0 (2026-11-20), MIT.
- `Sleeper85/esphome-yambms` — `documents/README/BMS_JK-B.md` (GPS port pinout,
  "not an RS485 port but 3V3 UART-TTL", B- GND caution), `BMS_JK-PB.md`,
  `Galvanic_isolation.md` (isolator + B0303S DC-DC).
- `solar-assistant.io/help/battery/jk-bms` and `…/jk-inverter-bms` (requires JK BMS
  RS485 module + USB-RS485 FTDI for the original; Seplos RS485 cable for JK-PB;
  001-vs-000 errata; 000 – 4G-GPS protocol instruction), `solar-assistant.io/shop`
  (prices: device with software $179/$229, software only $59, Seplos cable $29,
  RS485 self-crimp USB $29), `solar-assistant.io/help/inverters/eg4/*` (EG4 support).
- Marketplace single-listing prices for the JK RS485 module and isolator modules
  are quoted in `parts-list.md` and flagged **verify**.

# Bench test procedure — JK BMS wired bridge (task 0436)

**First rung is read-only telemetry.** Nothing in this procedure writes a BMS
setting. The one manual setting in the whole job — `UART1 Protocol No. = 000` —
is set by hand in the JK app by Stephen (§2), not by the firmware.

Order matters: isolation → protocol → config → flash → compare with the app →
leave on the bench.

## 0. Bench prerequisites (on the workbench, not on the pack)

- [ ] Confirm the BMS **model** (label or app Device Info) → chooses `wiring.md` A or B.
- [ ] Isolator + isolated DC-DC on hand; buzzer/ohmmeter confirms V1-GND to
      V2-GND is open (no continuity).
- [ ] ESP32 board flashed with this config *before* it is wired to the BMS:
      `esphome config jk-bms-bridge.yaml` → `INFO Configuration is valid!`,
      then `esphome compile` (already proven here: 865,211 B, RAM 30.4 %,
      Flash 47.2 %, `Successfully compiled program.`), then `esphome run` with the
      board on USB only.
- [ ] `firmware/skeleton/check-secrets.sh secrets.yaml jk-bms-bridge.yaml` exits 0.
- [ ] Board provisioned through its own portal: join `jk-bms-bridge setup` AP
      (password `provision-me` for the bench), pick the house WiFi, type the
      passphrase on the phone. Adopt in HA (enter the API encryption key once).

## 1. Isolator bench check (no BMS)

With a 3.3 V level on the GPIO17 (TX) pin, confirm the isolator's output toggles
on the V1 side and the V1 GND stays unconnected to the ESP32 GND. Simple way:
`esphome logs` should show the UART transmitting (`jk_modbus` debug at DEBUG
level). Optional: put an LED/scope on the V1 TX.

## 2. Set the protocol (Stephen, in the JK app)

JK app → Settings → **Data and Communication** → **UART1 Protocol No.** → select
**000 – 4G-GPS Remote module protocol V4.2** → **OK** to save.

- If it is already `000`, nothing to change.
- If it is `001 – JK BMS RS485 Modbus V1.0` (newer firmware v19 ships that),
  the `4E 57` frames this component sends will not be answered correctly —
  Solar Assistant's own guide says readings are unreliable with 001 and to set 000.
- **This is the only BMS setting change in the whole job.**

## 3. Wire up (power off first)

Follow `wiring.md` variant A or B. Double-check:

- [ ] BMS GND goes **only** to the isolator V1 GND — never to the ESP32 GND.
- [ ] ESP32 3V3 → isolated DC-DC → isolator V1; ESP32 3V3/GND to the isolator V2.
- [ ] GPS pin 4 (VBAT) left open.
- [ ] TX/RX cross: BMS TX → isolator AI, isolator AO → BMS RX; ESP32 RX ← BO,
      ESP32 TX → BI.

## 4. Flash + first read (read-only)

```bash
cd docs/jk-bms-ha-bridge
esphome config  jk-bms-bridge.yaml     # expect: INFO Configuration is valid!
esphome logs    jk-bms-bridge.yaml     # watch the UART frames / sensor values
```

Expected within one poll (5 s): `pack voltage` near the app's total voltage
(≈ 52–56 V for a 16S LiFePO4 pack), `state of charge`, `cell voltage 1..16`,
`min/max cell voltage`, `cell voltage delta`, temperatures, `BMS Online` = on.

**If nothing comes back, do these in order (read-only, nothing writes):**
1. Raise the logger to DEBUG and add the `uart: debug: {direction: BOTH}` block
   from the component's README to see raw traffic. No bytes at all = wiring/baud.
2. Swap GPIO17/GPIO18 (TX/RX is the most common first error).
3. Re-check `UART1 Protocol No.` is 000.
4. Confirm the BMS is awake: the JK app shows live values.

## 5. Compare with the JK app (the acceptance test)

Open the JK app on the phone and read the same numbers: total voltage, current,
SOC, each cell voltage, temperatures, balancing state. The HA/ESPHome values must
match within a cell (~mV) and current (~0.1 A). That comparison is the proof the
wired read is real, not a stale/default value.

## 6. Leave it running (bench first)

- [ ] Leave on the bench for 10–15 min: values track load; no dropouts; the
      `errors` text sensor stays empty (or shows the same state the app shows).
- [ ] Re-run DMM check: no continuity between BMS GND and ESP32 GND.
- [ ] Only after that: move to the pack location with a USB supply and the house
      WiFi, and confirm HA history graphs populate.
- [ ] Record both checks in the task's evidence dir.

## 7. What would make this fail (and the tell)

| Symptom | Most likely cause |
|---|---|
| No frames, UART RX stays silent | protocol not 000; TX/RX swapped; baud 115200 wrong; wrong port (GPS vs RS485) |
| Frames but all values nonsense | 001 vs 000 mismatch (v19 firmware) |
| One or two fields off, rest fine | calibration — compare against the app; do not "fix" by writing anything |
| ESP32 boot-loops when sensors are added | known ``esphome-jk-bms`` stack issue with all sensors — cut `cell_voltage_*` rows in the YAML; this config already uses a subset |
| Reads stop when the inverter is under load | interference on the TTL wire — shorter/twisted pair; confirmation the pack GND isolation is correct |

**No BMS writes, no calibration changes, no settings edits on this rung.** If
anything needs a write, stop and report it as an open question for Stephen.

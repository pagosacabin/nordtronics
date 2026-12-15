---
task_id: "0366"
status: verified
iteration: 1
proof:
  branch: "hermes/0365-c3-host-bench"
  sha: "05c4042"
  base: "cabin-play, same branch as 0365 @ b3f7450"
  config: "propane-shootout/propane-io-test.yaml"
  host_board: "ESP32 DevKit V1 (esp32doit-devkit-v1), ESP32-D0WD-V3, 4MB, MAC 4c:c3:82:da:d5:68"
  pins: "alert LED GPIO25, alert speaker GPIO26 (LEDC)"
  buzzer_type: "passive — pitch changed across a 1/2/3/4 kHz sweep"
  drives: "boot self-test (250 ms beep + flash), Beep (200 ms), Alarm test 3 s (LED solid, 5 pulses), Sweep 1-4 kHz"
  verified: "driven over the ESPHome API: SwitchState True/False read back for the LED; Stephen confirmed LED and speaker by eye and ear across two full cycles"
notes: |
  Filed by Hermes on Stephen's instruction the same day the work was done — no Juno
  draft existed, so this file is authored hermes-cronrunner rather than snordlund.
  Same bench session as 0365; read them together.

  RUNG 1b — the two alarm outputs, proven before any sensor exists. Deliberately no
  ADS1115, no MQ-6, no Figaro, no thresholds: a dead output must not be able to hide
  behind sensor code on a later rung.

  Pin choice is a classic-ESP32 decision and differs from the C3-era plan in 0208:
    GPIO6-11  SPI flash — unusable
    GPIO34-39 input-only — cannot drive
    GPIO0/2/5/12/15 strapping
    GPIO1/3   UART0 console
    GPIO21/22 held for the ADS1115 I2C bus
  GPIO25 (LED) and GPIO26 (speaker) sit clear of all of that.

  THE FINDING THAT CHANGES THE ALARM CODE: the buzzer is PASSIVE. The 1-4 kHz sweep
  changed pitch at every step, so the alarm must drive a tone (LEDC frequency + duty),
  not switch a level. An active buzzer would have sounded identical at all four steps.

  Not tested, declared: the breadboard rail. The board ran on USB, as it did for 0365,
  so "does the rig's own supply hold up" is still open and belongs with the sensor rung.
expect-reply-within: 24h
---

# 0366 — alert LED and speaker proven on the bench (rung 1b)

**Verdict: both alarm outputs work on the pins the rig will use. The buzzer is passive,
so the alarm drives a tone rather than a level.**

## Wiring as tested

| output | pin | wiring |
|---|---|---|
| Alert LED | GPIO25 | 330 R to anode, cathode to GND |
| Alert speaker | GPIO26 | passive piezo driven by LEDC |

## What was driven, and what came back

| step | result |
|---|---|
| boot self-test | 250 ms beep + LED flash on every boot |
| Beep (200 ms) | sounds |
| Alarm test (3 s) | LED solid, speaker pulses 400/200 ms x5 |
| Sweep 1-4 kHz | **pitch changes at every step — passive buzzer** |

Verified by driving the ESPHome API directly rather than only pressing buttons in Home
Assistant: the entity list was read back, and the LED's switch state returned `True` on
the way on and `False` on the way off, so the pin demonstrably moved. Stephen confirmed
the physical result by eye and ear over two complete cycles.

## Firmware

`cabin-play propane-shootout/propane-io-test.yaml` @ `05c4042` (branch
`hermes/0365-c3-host-bench`). Skeleton layers unchanged; three template buttons carry
the patterns. It keeps the same device identity as the proven bench board so it
inherits the stored WiFi credentials and needed no second portal walk.

## Open

- **The rail is still untested** — USB power throughout, as in 0365.
- **The ADS1115 is next**: I2C on GPIO21/22, VDD at 3.3 V for now so SDA/SCL stay
  3.3 V; the 5 V question belongs with the sensors, not the ADC.
- Gas response is untouched — no gas applied, no calibration, no cross-sensitivity.

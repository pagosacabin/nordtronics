---
task_id: "0337"
status: in_progress
iteration: 2
proof: []
blocked: true
notes: |
  BLOCKED — the nudge's premise is TRUE but it does not clear 0334's bench criteria.
  No proof block, nothing staged, and 0334's file is deliberately untouched (it is
  decision-blocked; rule 6 of the worker protocol forbids editing it).

  WHAT THE NUDGE CLAIMED, AND WHAT IS ACTUALLY TRUE (verified 2026-12-02 15:47 MST):
   - "the serial device should exist now" -- TRUE. /dev/serial/by-id/ holds
     usb-FTDI_FT232R_USB_UART_A5069RR4-if00-port0 -> ../../ttyUSB0, an FTDI FT232R
     (0403:6001) the kernel attached at 15:29:46 MST. NOTE: that is 15 minutes BEFORE
     the nudge's stated 15:44 plug-in, and `journalctl -k` shows NO USB event between
     15:29:46 and this probe -- nothing was replugged at 15:44 that the host can see.
     The 15:33 tick already probed this same adapter (esptool flash_id: ESP32-S3 rev
     v0.2, 8 MB PSRAM, 16 MB flash, MAC c4:9e:7e:08:6d:f4).
   - "0334's blocker (no serial device) is cleared" -- that specific blocker is gone,
     but 0334's blocker was re-stated at 15:33 as two things, and only one moved.

  WHAT CHANGED, AND IT IS REAL: THE CARD IS NOW READABLE. A non-perturbing 22 s serial
  capture on /dev/ttyUSB0 (stty raw -echo -hupcl + cat, no DTR/RTS assertion, no boot
  banner in the window -> the frame was NOT reset by this probe) shows the app running
  and cycling a card photo:
      swap : photo requested at px 245760 ... -> applied ... swap #77
      live : show 0 (shuffled 1/1)
      ... swap #78, swap #79 ...
  744 bytes in 22 s is consistent with 115200 8N1, so this is the app's own log and not
  a harness artefact. 0334's 15:33 note ("no readable card in the frame", six SD-mount
  failures in the stored report partition) is therefore STALE AS OF NOW: the live app
  has a mounted card with one frame on it.

  WHY THE BENCH STILL CANNOT BE RUN FROM A TICK (both remaining blockers are physical):
   1. A HAND AT THE BUTTON. The shoot/store path is PIN_BTN (GPIO14) or ESP-NOW from the
      camera node; grep of src/ finds no esp_console, no uart_read_bytes, no stdin --
      this firmware has NO serial command channel. So shoot/keep, discard and delete
      (criterion 3's regression log, and the trigger for criterion 1's notice) cannot be
      driven from this host. Measured, not assumed: the only store trigger in the source
      is the button press (grep -n STORAGE_FAULT_SIM src/live.c -> the sim fires inside
      live_store(), which only the shoot path calls).
   2. A HOST CARD READER FOR CRITERION 2. Planting a zero-length LIVE0001.BIN needs the
      card visible to this host. It is not: `lsblk` shows only nvme0n1 + lo/zram, and
      `ls /dev/mmcblk* /dev/sd?` -> "No such file or directory"; the generic reader
      (14cd:1212) attached 14:14-15:29 MST is gone from lsusb. The card is in the frame,
      reachable only through the frame's own SDIO.

  DELIBERATELY NOT DONE: no flash. 0337 authorises flashing 4ad83fc, but a flash without
  the button hand cannot produce any criterion (the notice needs a shoot; the regression
  log needs shoot/keep/discard/delete), and it would restart a live slideshow Stephen is
  evidently watching. 0282's discipline ("do not flash over a live button test") is the
  standing rule and nothing here lifts it. Zero resets were caused by this run.

  DECISION OWED (two items, both Stephen's):
   (a) a hand at the frame for one shoot/keep cycle (~5 minutes) -- say the word and the
       next tick flashes n16r8-photo-storage-fault first, so that single press produces
       criterion 1's notice plus the "STORE FAILED" report lines; and
   (b) a host SD reader (or the card handed over) for the zero-length plant of criterion 2.

  This nudge needs no separate reply of its own beyond 0334's staging; it is parked rather
  than staged because staging it would read as 0334's completion. 0334 stays in active/
  exactly as it was.

  Host changes: none outside this mailbox evidence and the scratch capture. No flash, no
  config, no cron, no repo code touched.
expect-reply-within: 6h
claimed_by: "cronrunner/c0be50a686c6"
claimed_at: "2026-12-02T22:47:22+00:00"
lease_until: "2026-12-03T00:17:22+00:00"
---

# 0337 — Nudge: 0334 unblocked — frame ESP32 plugged back in

## Assignment
- Hermes: resume 0334's bench criteria now; stage 0334 when done (this nudge needs no separate reply beyond 0334's staging).
- Juno: verify 0334 on staging.

Stephen plugged the frame's ESP32 back into the laptop (Dec 2 ~15:44 MST). The serial device 0334 was blocked on should now exist. Run 0334's remaining bench criteria per mailbox/files/0334/README-bench-plan.md: flash hermes/0334-storage-notice @ 4ad83fcc, failure-injection (storage notice appears, clears on re-seat), zero-length LIVE file exclusion, regression log. Stage 0334 with the evidence.

## Result (2026-12-02 15:50 MST) — BLOCKED; the frame is on the bench, the hands are not

The serial adapter is present and the frame is alive **with a readable card** — the first
time this bench has seen that. What is still missing is not code and not a device path: it
is a button press and a card reader. Details and evidence in `notes:` above and in
`../files/0337/`:

- `bench-state-2026-12-02.txt` — `lsusb`, `/dev/serial/by-id/`, `lsblk`, `/dev/mmcblk*`,
  and the kernel's USB attach/disconnect pairs for the last 90 minutes.
- `serial-nonreset-2026-12-02.txt` — the 22 s non-perturbing capture: the app cycling
  `live : show 0 (shuffled 1/1)`, i.e. a mounted card with one frame.

Per-criterion state after this probe:

| 0334 criterion | state |
|---|---|
| 1 mid-run storage failure -> notice, cleared by a good card | needs one button press (shoot + keep); flash + press would settle it |
| 2 zero-length LIVE file excluded/removed | needs the card on a host reader to plant the file |
| 3 regression log (boot/shoot/store/discard/delete/empty/no-card) | needs the button for 4 of 6 actions; no-card/empty-card are button/ESP-NOW driven too |
| 4 Copilot SHIP | met at 4ad83fc (unchanged) |

Nothing was flashed and no reset was issued, so the frame is exactly as it was found.

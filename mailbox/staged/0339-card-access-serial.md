---
task_id: "0339"
status: staged
iteration: 2
checkpoint: true
proof:
  branch: hermes/0339-card-serial
  sha: 0d5744b143ce20b14b14a63b2f1421964022a545
  run: none
  files:
    - living-frame/firmware/n16r8-live/platformio.ini
    - living-frame/firmware/n16r8-live/src/live.c
    - living-frame/firmware/n16r8-live/src/main.c
    - living-frame/firmware/n16r8-live/README.md
    - living-frame/firmware/n16r8-live/sdkconfig.n16r8-photo-cardctl
    - living-frame/firmware/n16r8-live/sdkconfig.n16r8-photo-bench
    - mailbox/files/0339/ (session logs, build logs, firmware hashes, this session's driver)
  ci_note: >-
    No workflow exists in this repo tree (`ls .github/workflows` -> no such file), so no run
    is expected for this branch. Verified by enumeration, not assumed.
cost:
  model: deepseek-flash
  api_calls: unknown
  input_tokens: unknown
  input_cache_hit_tokens: unknown
  input_cache_miss_tokens: unknown
  output_tokens: unknown
  total_tokens: unknown
  search_requests: 0
  rate_window: off-peak
  rates_used: "unknown -- the harness does not expose per-call usage to this run"
  cost_usd: unknown
notes: |
  CHECKPOINT, NOT A COMPLETION. 0334 is still open (it stays in active/, untouched).

  Stephen's action now: press the frame's button once. The frame is running the
  combined bench build (n16r8-photo-bench = -DSTORAGE_FAULT_SIM -DCARDCTL), so that
  single press produces 0334's criterion-1 evidence (store fails -> Storage failure
  notice -> cleared by the next successful slideshow load, same boot, no power cycle)
  and the next tick reads it back over serial with `rep`.

  What this run proved:
   - Serial card access is built and demonstrated (list / plant / del / free / rep /
     reboot), so no card handling and no card reader is needed on the host again.
   - 0334 criterion 2's boot half: LIVE0007.BIN planted at 0 bytes over serial, app
     restarted, boot scan logged "LIVE0007.BIN is not a frame (0 B, want 307200) ->
     removed", the library stayed at 2 frames and the next index stayed 2 (the hole did
     not become the next index), and `rep` read the same lines back out of the report
     partition (4 records).
   - Shipped env untouched: n16r8-photo builds clean with 0 `cardctl` and 0
     `STORAGE_FAULT_SIM` strings in its image.

  Still owed after the press (next tick): criterion 1's report lines, criterion 3's
  regression run (needs more presses), and the shipped env's "next store writes
  LIVE0002.BIN" (needs one further press on the shipped build after the fault pass).

  Declared deviations: planted LIVE0007.BIN rather than LIVE0001.BIN, because the card
  already holds LIVE0000.BIN and LIVE0001.BIN as real frames and planting over a real
  photo would have deleted one; the higher index is a stronger test of "the hole cannot
  become the next index". This run's serial port opens reset the frame several times
  (POWERON boots visible in every session log) -- declared, and none of them happened
  while a press or a store was in flight.
claimed_by: "cronrunner/c0be50a686c6"
claimed_at: "2026-12-02T23:45:23+00:00"
expect-reply-within: 6h
---

# 0339 — card access over serial: CHECKPOINT (fault env flashed, awaiting Stephen's press)

## What is done

**Host card access: confirmed absent, so it was engineered instead.** `lsblk` shows only
`nvme0n1` + loops + zram; there is no `/dev/sd*`, no `/dev/mmcblk*`, and `lsusb` has no card
reader (the FTDI `0403:6001` at `/dev/ttyUSB0` is the frame's UART). Stephen's "I can see the
SD card now" does not reach this host.

**A bench-only serial card channel** on the console UART (which the FTDI link already carries):

| command | what it does |
|---|---|
| `list` | every file in `/sdcard/LIVE` with its size (`[not a frame]` when not exactly `FB_BYTES`), then free space and mount state |
| `plant <LIVE0001.BIN> [bytes]` | creates that name, default 0 bytes; refuses any name that is not `LIVE<digits>.BIN`, refuses an existing name |
| `del <name> [force]` | removes that name; a file of exactly `FB_BYTES` is a real photo and is refused without `force` |
| `free` | FAT totals |
| `rep` | prints every record still on the 64 KiB `report` partition (read-only) |
| `reboot` | `esp_restart()` so the boot scan sees a planted file without touching DTR/RTS |

Envs: `n16r8-photo-cardctl` (`-DCARDCTL`), `n16r8-photo-bench` (`-DSTORAGE_FAULT_SIM
-DCARDCTL`). Both are bench-only; `n16r8-photo` is untouched and builds with none of the code.

## What the bench actually showed

Session logs in `mailbox/files/0339/` (`s1`..`s5`), driver `cardctl_session.py` beside them.

```
cardctl    : SD mounted, SD32G psn=0xc6bd0f92, 30436 MB
cardctl    : > plant LIVE0007.BIN
cardctl    : planted LIVE0007.BIN (0 B) -> ok
cardctl    : LIVE0007.BIN         0 B   [not a frame]
cardctl    : 3 file(s), 614400 B in them; 30412 MB free of 30432 MB, FB_BYTES 307200, mounted 1
--- reboot (esp_restart) ---
live       : LIVE0007.BIN is not a frame (0 B, want 307200) -> removed
live       : SD library holds 2 frames, next index 2 in /sdcard/LIVE
cardctl    : 2 file(s), 614400 B in them; ...
rep        : 4 record(s) on the partition
```

That is 0334 criterion 2's exclusion + removal + count + next-index half, produced with no
card handling by Stephen and no card reader on the host. `del` roundtrip and its
real-photo refusal:

```
cardctl    : > del LIVE0008.BIN
cardctl    : del LIVE0008.BIN (0 B) -> removed
cardctl    : > del LIVE0000.BIN
cardctl    : refusing to delete LIVE0000.BIN -- it is a real frame (307200 B); add 'force' to mean it
```

## What Stephen's press buys

The frame is now running `n16r8-photo-bench`. One press:
shoot -> keep -> store refused by the sim -> `Storage failure / Check the SD card` on the
panel -> the next slideshow load clears it (3 s retry, no power cycle). All of it lands in
the report partition, and the next tick reads it with `rep` — no reset, because a reset
erases the report.

Then, still owed: criterion 3's regression pass (shoot/keep/discard/delete — several
presses) and the shipped-env store writing `LIVE0002.BIN` (one press after reflashing the
shipped build).

## And then

0334 gets staged with its three criteria evidenced. 0334's own file was not touched by this
run.

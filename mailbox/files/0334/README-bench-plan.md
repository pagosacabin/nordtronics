# 0334 — what this run did, what the bench still owes

## Branch

- `hermes/0334-storage-notice` @ `4ad83fc` on origin, based on
  `7f79ad6` = `hermes/0282-empty-card-no-photos` tip (the shipped frame lineage).
- 4 commits: the change, then three Copilot review passes (`ba7aa34`, `84e9083`,
  `997e854`, `4ad83fc`).  Copilot **SHIP** on `4ad83fc` (open lane, pane t17).
- Both envs build clean on this host: `n16r8-photo` (shipped) and
  `n16r8-photo-storage-fault` (new bench instrument).  Logs beside this file.

## What the code does

| state | before 0334 | after 0334 |
|---|---|---|
| card mounted, write fails mid-run | last photo stays, nothing said | `Storage failure / Check the SD card` held; retried every 3 s; cleared by the first successful store or load |
| card mounted, read fails / open fails / short read | slideshow skips, silent | same notice; the cycle is marked dead so the notice is shown rather than retried invisibly |
| `LIVE<nnnn>.BIN` not exactly `FB_BYTES` | counted, ordered, attempted | excluded from count and order, unlinked when the card allows; next index stays max+1 over real frames |
| card mounted, `LIVE_DIR` will not open | "No photos on card" (a lie) | `Storage failure` |
| full card / full library on store | unchanged (no notice) | unchanged (no notice) |

The scan/order rule is one helper (`live_file_is_frame`): 1 = a frame, 0 = wrong size
(unlink attempted), -1 = stat failed (never delete; treat as a fault).

## Bench plan (the only part not done)

No serial device was present on this host during the run (`/dev/serial/by-id/` does not
exist; no `/dev/ttyUSB*`, no `/dev/ttyACM*`), so nothing could be flashed or observed.
When the frame is on the bench:

1. Flash the **shipped** env and confirm the regressions 0277/0282 still hold:
   `pio run -e n16r8-photo -t upload`, then normal boot, shoot/keep/store, discard,
   delete, no-card, empty-card — read the `report` partition as usual.
2. Zero-length criterion: with the frame powered down, plant `LIVE0001.BIN` (0 bytes) on
   the card next to real frames.  Boot: the report must show
   `LIVE0001.BIN is not a frame (0 B, want ...) -> removed`, the library count must not
   include it, the slideshow must never attempt it, and the next store must write
   `LIVE<max+1>` over the real max, not over the cleaned hole.
3. Fault-injection criterion: flash `n16r8-photo-storage-fault` (every store fails on the
   short-write path, writes nothing).  Shoot and keep: the panel must show
   `Storage failure / Check the SD card` and the report must show
   `bench : STORAGE_FAULT_SIM: refusing to write ...`, `STORE FAILED`, and the notice line.
   Then reflash the shipped env (or reseat a good card — with the sim removed the store
   succeeds) and confirm the notice clears and the slideshow resumes **without a power
   cycle**: report lines `storage : storage notice cleared -- the card answered again`.
4. Physical variant if a card is expendable: pull the card during a shoot's store on the
   shipped env — same notice expected, and re-seating it must clear it.

The flash itself is the one thing a worker must not do to Stephen's frame without the
bench being set up (0277/0282's discipline), which is why this task is parked rather than
staged.

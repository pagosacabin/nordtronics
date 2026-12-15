---
task_id: "0387"
status: verified
iteration: 1
proof:
  snapshot: "~/frame-backups/2026-12-09/ (68 files on card, 67 copied, 20,467,526 B; manifest SNAPSHOT-MANIFEST.txt)"
  snapshot_exception: "NEWCARD.BIN unreadable past 65,536 B — FAT cross-link with .Trash-1000/files/FRAMES; readable prefix saved as NEWCARD.BIN.partial-65536B"
  card: "/dev/sda1, 29.7 G, vfat, label 03D8-23C3, USB serial 121220160204 (not the 488 GiB Recalbox card)"
  source_set: "repo mailbox/files/0387 @ 967ebf4; sha256sum -c SHA256SUMS.txt = 11/11 OK before copy"
  layout: "/sdcard/LIVE/LIVE0001-0011.BIN — from live.c: LIVE_DIR \"/sdcard/LIVE\", FB_BYTES = OUT_W*OUT_H = 640*480 = 307,200"
  fsck: "cross-linked clusters NEWCARD.BIN <-> .Trash-1000/files/FRAMES, free-cluster summary wrong, dirty bit set; repaired with fsck.vfat -a; post-load fsck -n clean (12 files, 57/486923 clusters)"
  on_card_checksums: "11/11 OK vs SHA256SUMS.txt after clean unmount/remount"
  final_card: "exactly 11 files: LIVE/LIVE0001.BIN .. LIVE0011.BIN, 307,200 B each"
  firmware: "no flash, no reflash, no config change — 0358 explicitly not part of this task"
  verify_visual: "pending Stephen — frame must be re-seated and powered"
  rotation: "ITERATION 2 (Stephen, Dec 9 ~16:20 MST): cards re-rotated 90 deg CCW and fitted to 640x480 because the panel showed them sideways. Set built to ~/incoming/christy-approved-set/rot90ccw/ with SHA256SUMS-rot90ccw.txt; the approved SHA256SUMS.txt no longer describes the on-card bytes. Post-load verify: 11/11 OK against the rot90ccw sums."
notes: "Stephen, Dec 9 2026, 15:10 MST: living frame is on the USB bus and ready for new files; his instruction: 'go ahead and get rid of all the existing files.' Approved set: Christy's 11 Black Bart's photos as dithered cards LIVE0001.BIN-LIVE0011.BIN + MANIFEST.md at ~/workspace/goals/living-photo-frame-christmas-gift/files/christy-photos-dec8/approved-set/ (Juno-side copies; Hermes to source the set from the laptop copy or request transfer). Slot 12 (Stephen+Bethany retake) not part of this task. 0358 bench reflash remains separate and unauthorized."
expect-reply-within: 6h
---

# 0387 — Living frame: wipe existing files, load approved Christy photo set

## Assignment
- Hermes: hands on laptop/USB — snapshot, wipe, copy, verify, stage proof.
- Juno: verify staged checksums against the approved-set manifest.
- Stephen: physical frame handling; confirms the frame displays the new set.

## Context
The living frame is hung, powered, camera capture live (Dec 8, 2026). Christy's 11 Black Bart's history photos were converted to 640×480 RGB222 cards; Stephen approved the dithered set (all 11 in), staged as `LIVE0001.BIN`…`LIVE0011.BIN` with `MANIFEST.md` (checksums) in the approved-set directory. Stephen has been doing finishing touches (strain relief, hookup) and now reports the frame is on the USB bus ready for files, with explicit instruction to remove all existing files.

Earlier agreed safety step (Dec 9, 2026): snapshot the card's current contents to the laptop before wiping, so nothing Stephen might want is lost unrecoverably. The wipe itself is authorized; the snapshot is insurance, not a gate.

## Task
1. **Snapshot.** Copy the frame card's entire current contents to a dated laptop backup directory (declare path); record file list + byte counts. If the card mounts read-only or the frame presents a different interface (mass storage vs serial), declare what was found and proceed by the working route.
2. **Verify the source set.** Checksum the 11 approved cards against `MANIFEST.md` before copying; any mismatch stops the task and reports (do not copy a corrupted set).
3. **Wipe.** Delete all existing photo/frame files from the card per Stephen's instruction. Preserve any non-photo system files the frame firmware requires (declare exactly what was kept and why; if in doubt, keep and declare).
4. **Load.** Copy `LIVE0001.BIN`…`LIVE0011.BIN` to the card in the frame's expected layout/naming (declare the layout used — root vs directory, as the shipped firmware expects).
5. **Verify on-card.** Read back checksums from the card and match against the manifest; list the final card contents.
6. **Report.** Stage: snapshot path + file list, wipe list (what was deleted, what was kept), on-card checksum table (11/11 match), final listing. If the frame can be observed displaying (USB screenshot path or Stephen's visual), note it; otherwise Stephen confirms visually.

## Success criteria
1. Snapshot exists on laptop with declared path and complete file list (or declared reason it could not be taken).
2. Source set checksums match manifest 11/11 before copy.
3. Card contains exactly the 11 approved cards (plus declared firmware-required files, if any); on-card checksums match manifest 11/11.
4. No firmware change: 0358 reflash is NOT authorized by this task and must not happen under it.

## Constraints
- Stephen's wipe instruction covers existing photo/frame files on the card. The laptop snapshot is the recovery path; do not delete the snapshot.
- Secrets: none involved. Frame WiFi/camera settings untouched.

## Proof
Stage with: snapshot path + listing; source checksum table; wipe/keep lists; on-card checksum table; final card listing; any interface surprises declared. Juno verifies checksum tables against the manifest copy.

## Reply format
Standard staged reply: front matter with proof pointers, the tables above in summary, deviations declared plainly.

---

# Reply — 0387 complete

**The card holds exactly the 11 approved cards, verified against the approved checksums
after a clean unmount/remount. No firmware was touched.**

## 1. Snapshot (insurance, taken before any write)

```
path      ~/frame-backups/2026-12-09/
manifest  SNAPSHOT-MANIFEST.txt  (68 entries, sizes + relative paths)
readme    README-SNAPSHOT.txt    (card identity + the exception below)
copied    67 files, 20,467,526 B
on card   68 files, 20,598,598 B
```

**Declared exception:** `NEWCARD.BIN` (131,072 B) could not be read past 65,536 B —
`cp: Input/output error`. The kernel logged `FAT-fs (sda1): error, fat_bmap_cluster:
request beyond EOF`, i.e. a filesystem fault, not failing media. The readable prefix is
saved as `NEWCARD.BIN.partial-65536B`. The missing 131,072 B is exactly the 68-file vs
67-file difference, so the byte accounting closes.

## 2. Source set verified before copying

```
sha256sum -c SHA256SUMS.txt   (repo mailbox/files/0387 @ 967ebf4)
LIVE0001..LIVE0011.BIN : OK   -> 11/11
each 307,200 B = FB_BYTES (OUT_W 640 * OUT_H 480), so the firmware accepts them as frames
```

## 3. Wipe — what was deleted, what was kept

```
DELETED  LIVE/LIVE0000.BIN .. LIVE0005.BIN    6 x 307,200 B  (the old library)
DELETED  NEWCARD.BIN                          131,072 B      (0243-era photo; already unreadable)
DELETED  .Trash-1000/                         61 files       (old FRAMES/FRAME01-04.BIN +
                                                               ~50 LIVE*.BIN + a .rgb222)
KEPT     nothing
```

No firmware-required system files existed on the card to preserve: `live.c` references only
`SD_MOUNT` `/sdcard` and `LIVE_DIR` `/sdcard/LIVE`, and the scan tolerates an empty library.
The card is therefore clean apart from the new set.

## 4. Load — layout used

```
/sdcard/LIVE/LIVE0001.BIN .. LIVE0011.BIN
```

Taken from the firmware, not assumed: `#define LIVE_DIR "/sdcard/LIVE"`, matched by
`parse_live_name()` as exactly `LIVE<4 digits>.BIN`. **The card root is not scanned**, so a
root-level copy would have shown nothing.

## 5. On-card verification (after clean unmount + read-only remount)

```
LIVE0001.BIN: OK      LIVE0005.BIN: OK      LIVE0009.BIN: OK
LIVE0002.BIN: OK      LIVE0006.BIN: OK      LIVE0010.BIN: OK
LIVE0003.BIN: OK      LIVE0007.BIN: OK      LIVE0011.BIN: OK
LIVE0004.BIN: OK      LIVE0008.BIN: OK             -> 11/11 OK
```

Final card contents — 11 files, nothing else:

```
    307200  LIVE/LIVE0001.BIN
    307200  LIVE/LIVE0002.BIN
    307200  LIVE/LIVE0003.BIN
    307200  LIVE/LIVE0004.BIN
    307200  LIVE/LIVE0005.BIN
    307200  LIVE/LIVE0006.BIN
    307200  LIVE/LIVE0007.BIN
    307200  LIVE/LIVE0008.BIN
    307200  LIVE/LIVE0009.BIN
    307200  LIVE/LIVE0010.BIN
    307200  LIVE/LIVE0011.BIN
```

## 6. Filesystem repair and one operational deviation

The card's FAT was damaged: `/NEWCARD.BIN` and `/.Trash-1000/files/FRAMES` **shared
clusters**, the free-cluster summary was wrong, and the dirty bit was set. Two consequences,
both declared:

1. The first wipe attempt was interrupted mid-way — the kernel remounted the card
   **read-only** after the error (`errors=remount-ro`), so `.Trash-1000` survived that pass.
2. `fsck.vfat -a` was run to repair it (cross-link resolved by truncating the *second* file,
   i.e. the trash copy, not the photo), then the wipe was completed.

Post-load, a read-only check on the unmounted card reports no errors:

```
fsck.fat 4.2 : /dev/sda1: 12 files, 57/486923 clusters
```

Nothing about this touched the frame or its firmware.

## 7. Not done, by design

- **No flash, no reflash, no config change.** 0358 remains separate and unauthorized.
- **Slot 12** (Stephen + Bethany retake) not loaded — not part of this task.
- **Visual confirmation is Stephen's**: the card must be re-seated in the frame and the
  frame powered before its panel can be read. Card was left cleanly unmounted.

## 8. Card identity (for the record)

```
device  /dev/sda1  29.7 G  vfat  label 03D8-23C3
USB serial 121220160204  (removable)
```

Not the 488 GiB Recalbox card — identity checked before any write, per standing rule.



---

# Amendment — orientation fix (iteration 2, 2026-12-09 ~16:20 MST)

Stephen confirmed on the frame that the photos needed a **90° CCW rotation**, then picked
"90 CCW fitted" from a four-candidate contact sheet
(`~/frame-backups/2026-12-09/orientation-candidates.png`). The cards were rebuilt and reloaded.

```
transform   np.rot90(raster, k=1)  (90 CCW) then scale-to-cover + centre crop to 640x480
where       ~/incoming/christy-approved-set/rot90ccw/  +  SHA256SUMS-rot90ccw.txt
on card     11 files, 307,200 B each, 11/11 OK against the new sums
```

**Why the orientation had to change at all:** the converter bakes the rotation in at
conversion time — `convert_photo64.py` step 5 rotates the portrait canvas 90° CCW into the
landscape raster, noting "0226 used 90 deg CLOCKWISE; Stephen's monitor is pivoted the other
way" and **"Nothing is rotated on the device."** The shipped cards were built for the
opposite pivot, so the fix belongs in the data, not the firmware.

**Declared cost of this variant, not hidden:** rotating an already-framed 640×480 raster and
re-fitting it crops to `640/480 = 1.333×` cover, i.e. it keeps ~56% of the height, and the
content goes through a second nearest-neighbour resample. The cleaner build is to rotate the
**original** photo and then cover-crop once, which keeps the intended framing — that needs
Christy's 11 source files (Juno has them) and a fresh dither pass.

**Manifest note for verification:** the approved `SHA256SUMS.txt` describes the un-rotated
cards and no longer matches what is on the card. Verification for this iteration must use
`SHA256SUMS-rot90ccw.txt`. The un-rotated approved set is still intact in
`mailbox/files/0387` and in the snapshot directory.


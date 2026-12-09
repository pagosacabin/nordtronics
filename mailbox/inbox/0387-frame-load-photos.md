---
task_id: "0387"
status: inbox
iteration: 1
proof: []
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

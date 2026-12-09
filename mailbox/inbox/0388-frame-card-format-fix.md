---
task_id: "0388"
status: inbox
iteration: 4
proof: []
notes: "Stephen playtest of the frame Dec 9 2026 (15:51-15:52 MST, two photos): Christy set displays WRONG — images sideways/rotated and colors blue-shifted (orange window frames render blue, white skeleton costume renders cyan). Juno diagnosis: (1) orientation — cards were built as 640x480 landscape rasters from portrait originals; the frame scans portrait, and the 90-degree rotation applied at load produces sideways/stretched images; (2) color — R/B channel order reversed vs firmware expectation (converter packing r4g2b0 was never verified byte-for-byte against a known card file, per its own docstring). Juno staged two portrait-native test cards (480x640 raster, top-anchored 3:4 crop, dithered): mailbox/files/0388/TEST1-r4g2b0.BIN and TEST1-b4g2r0.BIN (LIVE0001 skeleton photo). Ground truth available: the 0387 card snapshot contains the frame's own camera captures, which displayed correctly."
expect-reply-within: 6h
---

# 0388 — Frame cards fix: orientation + channel order, proven on one card first

## Assignment
- Hermes: ground-truth decode from the 0387 snapshot, test-card load, batch regeneration + reload after Stephen's visual pass.
- Juno: staged test cards; verifies regenerated set checksums and decode-backs.
- Stephen: visual verdict on the test card(s) — his eyes gate the batch.

## Context
0387 loaded Christy's 11 cards; Stephen's photos of the frame (Dec 9, 2026, 15:51–15:52 MST) show two defects: images rotated/sideways, and a strong blue/cyan color shift (orange → blue, white → cyan). The approved BINs decode correctly as 640×480 r4g2b0 on Juno's side (verified visually Dec 9), so the defect is in the card-format assumptions vs the frame's actual scanout:

- **Raster/orientation:** frame is mounted and scanning portrait. 480×640 and 640×480 are both 307,200 bytes — the byte count never distinguished them. Rotating landscape content at load is the wrong fix; cards must be portrait-native (480 wide × 640 tall, row-major as the firmware scans — confirm scan order from ground truth).
- **Packing:** converter used `r4g2b0` ((R<<4)|(G<<2)|B); its docstring states this was "to be verified byte-for-byte against a known card file" — that verification never happened. The blue shift is the signature of R/B reversal.

Ground truth: the 0387 snapshot of the old card holds the frame's own camera captures, which displayed correctly on this frame (Dec 8, 2026 capture flow proven). Those bytes define the true raster order and packing.

## Task
1. **Ground-truth decode.** Take one snapshot BIN whose displayed content is known (a camera capture). Decode it four ways — {640×480, 480×640} × {r4g2b0, b4g2r0} — and identify which combination reproduces a correctly-oriented, correctly-colored image. Stage the four decode PNGs (or the decisive pair) as proof. If the snapshot holds no usable known-content BIN, say so and fall back to step 2's empirical test.
2. **Test cards on the frame.** Juno staged four test cards (LIVE0001 skeleton photo, dithered) under `mailbox/files/0388/`: portrait-native 480×640 (`TEST1-r4g2b0.BIN`, `TEST1-b4g2r0.BIN`) and portrait content rotated 90° **counterclockwise** into a 640×480 raster (`TEST1-ccw-r4g2b0.BIN`, `TEST1-ccw-b4g2r0.BIN`). **Stephen's direction (Dec 9, 2026, 15:52 MST): the loaded set was rotated the wrong way — correct rotation is 90° counterclockwise; the photos are portrait, not landscape.** Load ONE test card first: `TEST1-ccw-b4g2r0.BIN` (CCW per Stephen + channel swap per the blue-shift diagnosis), as a temporary single-card set or added alongside per the frame's file conventions. Stephen views it: upright + natural color = pass. If orientation is right but color is still shifted, try `TEST1-ccw-r4g2b0.BIN`; if sideways, try the portrait-native pair. Ground-truth decode (step 1) should predict the winner — reconcile any disagreement in the reply. Do not batch-regenerate until Stephen passes a test card.
3. **Batch (pre-generated, load gated on the test pass).** Juno has already regenerated all 13 cards in ccw+b4g2r0 form — Christy LIVE0001–0011 (same crops as the approved set, LIVE0001 top-anchored) plus LIVE0013/LIVE0014 — staged under `mailbox/files/0388/`. On Stephen's test-card pass, load all 13 directly (no regeneration wait); verify on-card checksums against the staged files after load. If the test proves a different winner, Juno regenerates from sources before load — do not load the ccw+b4g2r0 batch on a failed test. Stage decode-backs for Juno's visual check.
4. **Reload + verify.** Replace the card set with the corrected 13 (slot 12 left empty — Stephen + Bethany photo to be taken unveiling night, Stephen's plan Dec 9, 2026); on-card checksums vs the staged files; Stephen's visual pass on the cycling set gates close.

## Success criteria
1. Ground-truth decode staged: the winning {raster, packing} combination named, with decode PNGs showing why the others fail (sideways and/or blue-shifted).
2. Test card passes Stephen's eyes: upright, natural colors (skeleton costume white/black, skin natural, window frames orange).
3. Corrected 11-card set: decode-backs visually match originals (Juno checks), on-card checksums 11/11, Stephen confirms the frame cycles correctly.
4. The Facebook pair rides this task's proven pipeline and loads with the corrected set: `LIVE0013.BIN` (Halloween crew, from the page download 2048×1653) and `LIVE0014.BIN` (Tristan & Bart, from Stephen's Nano Banana-cleaned copy — his explicit pick Dec 9, 2026, 16:01 MST over the page original). Both are staged under `mailbox/files/0388/` in ccw+b4g2r0 form; if the test card proves a different winner, regenerate both from their sources (Juno holds sources + crops) before loading. Final set = 13 cards (Christy 11 + FB 2). (Slot-12 "retake" was Juno's Dec 8 inference, never Stephen's decision — Stephen corrected Dec 9, 2026; no retake is planned.)

## Constraints
- No firmware change. 0358 remains separate/unauthorized.
- The 0387 snapshot stays untouched (it is both backup and ground truth).

## Proof
Stage with: ground-truth decode PNGs + verdict; test-card load record + Stephen's verdict; regenerated set location + SHA256SUMS; decode-back contact sheet; on-card checksum table. Juno verifies checksums and decode-backs independently.

## Reply format
Standard staged reply: front matter with proof pointers, ground-truth verdict in plain words, test outcome, batch tables, deviations declared plainly.

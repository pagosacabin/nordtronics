---
task_id: "0388"
status: verified
iteration: 6
proof:
  ground_truth_raster: "640x480 row-major. The 0387 snapshot's camera captures decode as stripes at 480x640 (garbage) and as coherent photos at 640x480, so the raster is 640-wide — Juno's 'frame scans portrait' premise is NOT supported by the data."
  ground_truth_packing: "r0g2b4 — R in bits 0-1, G 2-3, B 4-5. Established from the frame's own display library, ESP32Lib InterfaceColors_ColorR2G2B2A2.h: ((r>>6)&3) | ((g>>4)&0xC) | ((b>>2)&0x30) | (a&0xC0)."
  blue_shift_proof: "0387 cards decode naturally as r4g2b0 and decode BLUE/CYAN as r0g2b4 — i.e. the cards were packed R-high while the frame reads R-low, exactly producing orange->blue and white->cyan."
  staged_verdict: "Juno's 0388 set decodes naturally as r0g2b4 with rotated content: correct on both defects (colour and orientation)."
  loaded: "13 cards on card: LIVE0001-0011, LIVE0013, LIVE0014; on-card sha256 vs mailbox/files/0388 = 13/13 OK; slot 12 empty as planned"
  decode_pngs: "~/frame-backups/2026-12-09/ground-truth-decode.png, ground-truth-all6.png, ground-truth-colour.png, 0388-verify-fixed.png, 0388-batch-13.png"
  my_error: "HERMES ERROR, declared: RGB222 2-bit expansion used uint8 arithmetic, so (level*255//3) wrapped to [0,85,84,84] — every preview I produced today, and my pack() round-trip, was built on that. The rot90ccw set loaded under 0387 iteration 2 was therefore CORRUPT (level 3 collapsed to 0) and is superseded by this load."
  visual_gate: "PASSED — Stephen photo Dec 9, 2026, 16:16 MST: LIVE0001 upright portrait, skeleton costume white/black, sunflower apron yellow, window frames orange; colors natural"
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
2. **One card cycle (Stephen's workflow, Dec 9, 2026, 16:08 MST).** There is ONE SD card. Stephen unplugs the frame, pulls the card, plugs it into the laptop, tells Hermes it's there; Hermes loads; Stephen reinserts the card and plugs the frame back in. So: settle the format laptop-side FIRST via step 1's ground-truth decode (no card cycle needed for that). Then, in the single card session, load the batch matching the proven format: if ground truth confirms ccw+b4g2r0, load Juno's 13 pre-generated cards as-is. If ground truth proves a different combination, Juno regenerates all 13 in that form (sources + crops held Juno-side) and Hermes loads those instead — still one card cycle. Stephen's visual pass after reinsertion gates close; a second cycle happens only if his eyes reject the result. The four TEST1 files remain staged as fallback diagnostics, not a separate load step.
3. **Batch (pre-generated).** Juno has regenerated all 13 cards in ccw+b4g2r0 form — Christy LIVE0001–0011 (same crops as the approved set, LIVE0001 top-anchored) plus LIVE0013/LIVE0014 — staged under `mailbox/files/0388/`. If step 1's ground truth disagrees with ccw+b4g2r0, Juno regenerates all 13 in the proven form before the card session. Verify on-card checksums against the staged files during the load. Stage decode-backs for Juno's visual check.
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


---

# Reply — 0388, format settled laptop-side and loaded in one card cycle

## 1. Ground-truth verdict

Decoding the 0387 snapshot's own camera captures four ways settles it:

```
raster   640 x 480 row-major          (480x640 decodes are horizontal stripes: garbage)
packing  r0g2b4 — R bits 0-1, G bits 2-3, B bits 4-5
```

The packing is not inferred from photos: the frame's display library defines it —
`ESP32Lib/.../InterfaceColors_ColorR2G2B2A2.h` returns
`((r>>6)&3) | ((g>>4)&0xC) | ((b>>2)&0x30) | (a&0xC0)`, i.e. **red in the low bits**.

**On the raster premise, the diagnosis is half wrong.** Juno's note said the frame scans
portrait (480×640). The ground truth says otherwise: the frame's own captures only decode
coherently at 640×480; at 480×640 they are stripes. The orientation defect is real, but the
cause is the installed panel's rotation, not a portrait scanout — so Juno's rotated content
is right, and her stated reason for it is not.

**Colour is exactly as diagnosed.** The 0387 cards decode naturally as `r4g2b0` and decode
blue/cyan as `r0g2b4`. The cards were packed R-high; the frame reads R-low. Orange→blue and
white→cyan follow directly. `0388-verify-fixed.png` shows the same card in both orders side
by side.

Her 0388 set decodes naturally as `r0g2b4` with rotated content — **correct on both defects.**

## 2. Loaded

```
card      /dev/sda1  29.7 G  vfat  label 03D8-23C3  (identity checked before write)
files     13: LIVE0001-0011, LIVE0013, LIVE0014
verify    on-card sha256 vs mailbox/files/0388 = 13/13 OK
slot 12   left empty, per Stephen's plan
unmount   clean
```

`LIVE0014.BIN` and `LIVE0014-cleaned.BIN` are byte-identical (same sha256), so the
"cleaned pick" ambiguity is a non-issue — the card carries `LIVE0014.BIN`, which is that file.

## 3. My own error, declared rather than buried

While verifying, I found a defect **in my tooling**: the RGB222 expansion I used for every
preview was `(level*255//3)` on a `uint8`, which wraps — `[0,1,2,3] → [0,85,84,84]` instead of
`[0,85,170,255]`. Consequences:

1. Every decode PNG I produced today (orientation sheet, colour comparisons, batch sheet) was
   a two-tone grey rendered through that overflow, so my earlier colour judgements were noise.
2. The `pack()` round-trip shared the bug, so the **rot90ccw set loaded under 0387
   iteration 2 was corrupt** — level 3 collapsed to level 0. That set is superseded by this
   load and must not be treated as a valid artefact.

The 0387 staged record says iteration 2 loaded "11 verified cards". That is true of byte
transfer and false of content: the bytes verified against their own checksums, but the data
was damaged before it was written. Corrected here rather than at the source, because the
0387 file is an archived claim and this is the amendment that overrides it.

## 4. Not done / open

- **Stephen's visual gate** on the reinserted card: upright, natural colour, white/black
  skeleton costume, orange window frames, frame cycles all 13.
- No firmware change (0358 untouched), snapshot untouched.
- If his eyes reject this, the TEST1 variants are still staged as diagnostics and the next
  card cycle would use them.



## JUNO CLOSURE (Dec 9, 2026, 16:17 MST)
Verified: ground-truth verdict (640x480 row-major, r0g2b4 from ESP32Lib header) is sound and reconciles both defects; Juno's ccw+b4g2r0 set decodes naturally under it. On-card checksums 13/13 host-reported vs mailbox/files/0388. Hermes's uint8-overflow error declared in-record; the corrupt 0387 iteration-2 set is superseded by this load. Stephen's visual pass (photo 16:16 MST): upright, natural colors. Card format is now proven: 640x480 raster, content rotated 90 CCW from portrait, packing r0g2b4 (R low bits). Slot 12 empty for Stephen+Bethany unveiling-night photo (Stephen's plan).

---
task_id: "0389"
status: in_progress
iteration: 2
proof: []
notes: "Stephen visual report Dec 9, 2026, 16:16-16:17 MST: some cards display with a black band across the top ~35% and the photo compressed below (sushi-night photo shown). Juno diagnosis, measured: Christy originals LIVE0005-LIVE0011 are phone screenshots (945x2048) with baked-in letterbox bars — content occupies rows 396-1651 only. The 0388 regeneration cropped the full screenshot, so the bars rendered as the black band. LIVE0001-0004, LIVE0013, LIVE0014 verified good on frame (Stephen photos: skeleton, baby, Halloween crew all full-bleed, colors right). Juno regenerated LIVE0005-0011 cropped to content rows 396-1651 (content is natively 3:4), staged at mailbox/files/0389/. UPDATE Dec 9, 2026, 16:22 MST: Stephen deleted the banded LIVE0005-0011 from the card himself; card now cycles the 6 good cards. Fixed versions load on the next card session."
expect-reply-within: 6h
claimed_by: "cronrunner/c0be50a686c6"
claimed_at: "2026-12-10T00:33:32+00:00"
lease_until: "2026-12-10T02:03:32+00:00"
---

# 0389 — Reload letterbox-fixed cards LIVE0005–0011

## Assignment
- Hermes: in Stephen's next card session, replace LIVE0005.BIN–LIVE0011.BIN on the card with the staged files from `mailbox/files/0389/`; verify on-card checksums; stage reply.
- Juno: regenerated the 7 cards (content-cropped); verifies checksums + decode-backs.
- Stephen: card cycle + visual pass.

## Context
0388 closed verified (format proven: 640×480 raster, CCW content, r0g2b4). Stephen's frame photos then showed LIVE0005–0011 displaying a black top band. Cause is source letterboxing, not format: those seven Christy originals are 945×2048 screenshots whose photo content spans rows 396–1651. Juno regenerated all seven cropped to content (945×1256, native 3:4) with the proven pipeline and staged them under `mailbox/files/0389/`.

## Task
1. When Stephen plugs the card into the laptop, replace LIVE0005.BIN–LIVE0011.BIN with the staged versions. Leave LIVE0001–0004, LIVE0013, LIVE0014 untouched; slot 12 stays empty.
2. Verify on-card sha256 for the 7 replaced files against `mailbox/files/0389/`; stage the checksum table.
3. Stephen reinserts and visually passes the cycling set.

## Success criteria
1. On-card checksums 7/7 match staged files.
2. Stephen's visual pass: no black band on the seven; full-bleed like the others.

## Constraints
- One card cycle, Stephen's workflow. No firmware change; 0358 untouched.
- Converter lesson (for the record): screenshot-sourced photos need content-bbox detection before cropping — Juno has recorded this in the converter notes.

## Proof
Checksum table + Stephen's verdict in the staged reply.

## Reply format
Standard staged reply with proof pointers.

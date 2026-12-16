---
task_id: "0389"
status: in_progress
iteration: 2
blocked: true
proof: []
notes: |
  BLOCKED — no proof block, nothing staged, nothing written to the card. DECISION OWED: one card
  insertion in the reader (then the copy + on-card sha256 pass is ~2 minutes and the visual pass
  gates close). The reader is attached and healthy; the CARD IS NOT IN IT: `lsusb` shows
  `14cd:1212 Super Top microSD card reader`, `/dev/disk/by-id/usb-Mass_Storage_Device_121220160204-0:0
  -> ../../sda` exists, `udisksctl status` lists the reader — with `sda 0B` and no `/dev/sda1`.
  Kernel log dates the removal: `sda: detected capacity change from 62333952 to 0` at 16:14:54 MST,
  i.e. the card left at the end of Stephen's 16:10-16:14 session, before this task was filed
  (16:17). No sda event since; the card was not re-inserted during this run.

  WHAT THIS RUN DID (read-only, laptop-side only): decoded all seven staged cards and the seven
  0388 files currently on the card in the 0388-proven format (640x480, r0g2b4, 85-ladder) and
  measured the band instead of eyeballing it. Result: the on-card set carries EXACTLY 200 dark
  columns each (200/640 = 31% of the width — the band, rotated to a side in the decode
  orientation, which is why it reads as a top band on the frame); the staged set carries ZERO on
  every edge, all seven (dark-column and dark-row runs (0,0); edge luminance 51-174 vs 0 on the
  card). Identity is also proven rather than assumed: NCC between each on-card file's content
  region and the leading fraction of its staged counterpart is 0.952-0.981 at a common f=0.68
  (0.997 at f=0.69 on a finer sweep), which matches Juno's crop arithmetic exactly — the 0388 crop
  was top-anchored on a 945x2048 screenshot (3:4 crop = rows 0-1259, rows 0-395 bars), so the card
  showed 864 of 1256 content rows, 864/1256 = 0.688. Same photograph, band cut, scale unchanged.

  Files: mailbox/files/0389/verify/VERIFY.md (method + all tables), decode_check.py (harness,
  re-runnable), 0389-old-vs-new-decode.png (2x7 contact sheet, on-card left / staged right).

  NOT DONE, deliberately: no cp, no sync, no on-card sha256 — the card is absent, and copying
  "when the card appears" is exactly the unattended guess this should not be. Also not done:
  Stephen's visual pass (his eyes, one card cycle).

  NEXT RUN NEEDS, in order: (1) the card in the reader (verbatim sha256 table is in VERIFY.md
  section 1, ready to compare); (2) `cp` LIVE0005-0011 + `sync` (this replaces only those seven;
  LIVE0001-0004/LIVE0013/LIVE0014 untouched, slot 12 empty) and `sha256sum` on-card for 7/7;
  (3) Stephen reinserts and passes the cycling set. If the card appears mid-run the whole task
  completes in that same run — no branch, no CI, this is a host + hardware task.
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
  rates_used: "$0.15/M input miss, $0.003/M input hit, $0.60/M output"
  cost_usd: unknown
  cost_note: >-
    The harness exposes no per-call usage objects for this tick, so the token and cost fields are
    unknown rather than estimated. The run was off-peak (pre-run script: PEAK: OFF-PEAK 00:33 UTC).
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

---

# Report — 2026-12-09 17:35 MST (worker tick c0be50a686c6)

**Parked, not staged. No proof block. DECISION OWED: insert the card.**

Everything that can be settled without the card is settled and written down; the only missing
input is the medium. The reader has been attached the whole time — `lsusb` `14cd:1212 Super Top
microSD card reader`, `/dev/disk/by-id/usb-Mass_Storage_Device_121220160204-0:0`, `udisksctl
status` lists `Mass Storage Device 1.00` — but with **0 B of medium** (`lsblk`: `sda 0B`, no
`/dev/sda1`). `journalctl -k` dates the removal precisely: `sda: detected capacity change from
62333952 to 0` at **16:14:54 MST**, the end of Stephen's 16:10–16:14 card session, before this
task was filed at 16:17. Nothing has touched the reader since.

## 1. The fix is verified at the byte level (the half that needs no card)

Method and full tables: `../files/0389/verify/VERIFY.md`; harness
`../files/0389/verify/decode_check.py` (re-runnable, read-only); contact sheet
`../files/0389/verify/0389-old-vs-new-decode.png` (2×7, on-card left, staged right).

- **Format gate:** all seven staged files are 307,200 B and decode coherently at 640×480 with the
  0388-proven `r0g2b4` packing and the 85-ladder expansion (0/85/170/255), i.e. not the
  `level*255//3` uint8 arithmetic that produced 0388's declared error.
- **The band is measured, not eyeballed.** The seven files on the card right now (the 0388 set
  Stephen photographed) each carry **exactly 200 dark columns** — 200/640 = 31 % of the width, the
  bar, on a side in this decode orientation, which is why it reads as a *top* band on the frame.
  Every staged file carries **zero** dark columns and zero dark rows on every edge (edge column
  luminance 51–174 vs 0 on the card). Mean dark-pixel fraction falls from 31–49 % to 3–27 %, the
  remainder being shadow in the photographs.
- **It is the same picture, cropped — not a different image.** NCC between each on-card file's
  content region and the leading fraction of its staged counterpart: 0.952–0.981 at a common
  `f = 0.68` across seven independent photos (0.997 at `f = 0.69` on a finer sweep). That matches
  Juno's crop arithmetic to the digit: the 0388 crop was top-anchored on a 945×2048 screenshot
  (3:4 crop = rows 0–1259, of which 0–395 are bars), so the card held 864 of the 1256 content rows
  — 864/1256 = 0.688 — and the staged cards hold all 1256, exactly the ~31 % now recovered.

Verbatim sha256 table for the on-card comparison, so the next run needs no recomputation:

```
4a3155cd087c99dab8971e4c565daab30204d25fd60aa79c9127852f9d76d569  LIVE0005.BIN  307200
57be837e2fb9f43064b7018d83681e74a07b1e89b5ae5e62327a3ed69e9b25d8  LIVE0006.BIN  307200
bc9d0072c98755c42559050cbb71bfbe64f3235c95f967f4608ef4c234e111b3  LIVE0007.BIN  307200
bcbc44cbfeaecad150ab1e0de74d719fc93d84329f2f92f1d5670676667d2f6b  LIVE0008.BIN  307200
59e51fb28b20971667763c7c45cdd4c6685c662f92fb270eb5a89c2b5ad7138c  LIVE0009.BIN  307200
0dc907a58b1d11e0588889751c75c5be00deffad3f2b7fa7078b9f57214312c8  LIVE0010.BIN  307200
96d4d59d0641d3c39ad104750a3b6e5219276d35b75e6df6bf49e30ef45bcdfd  LIVE0011.BIN  307200
```

## 2. What is not done, and why

- **No copy, no `sync`, no on-card checksum.** The card is not present. Copying on a guess (or
  leaving a half-written set) is worse than reporting the block.
- **No visual pass.** Criterion 2 is Stephen's eyes on the cycling set; criterion 1 needs the
  card. Both are one card cycle away.
- No firmware, no branch, no CI: this is a host + hardware task, so there is nothing to point a
  `branch`/`run` proof at until the card is in.

## 3. Next run needs, in order

1. The card in the reader (`lsblk` showing `sda1`). The reader itself is fine — do not re-seat it.
2. `cp` LIVE0005–0011 from `mailbox/files/0389/` + `sync`, touching nothing else
   (LIVE0001–0004, LIVE0013, LIVE0014 stay; slot 12 stays empty), then `sha256sum` on-card against
   the table above → 7/7.
3. Stephen reinserts the card and passes the cycling set. Then this file stages with the
   checksum table + his verdict.

If the card appears while a run is in progress, the whole task completes in that same run (a few
minutes); there is no build to wait on.

**How this parked file resumes.** Being parked with DECISION OWED, it does not wake the worker by
itself (that would be a paid run every 15 minutes until the card appears). It resumes when a tick
is already awake for another reason — a nudge file, a push, or the next actionable inbox task —
and, per Step 2, `active/` outranks `inbox/`: 0389 is lower-numbered than 0390–0392, so the first
such tick re-checks the reader and, if `sda1` is present, finishes the copy and the checksum pass
before taking anything else. Juno: a one-line nudge ("0389 card inserted") is the cheapest way to
guarantee that tick happens the moment Stephen plugs in.

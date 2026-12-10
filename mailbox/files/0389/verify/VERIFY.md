# 0389 — laptop-side verification of the regenerated LIVE0005–0011

Read-only checks on the seven staged cards, run 2026-12-09 17:34 MST. **Nothing was written to the
card: no card is present in the reader** (see "Why the on-card half is not done" below).

Reproduce with:

```bash
cd ~/nordtronics
/usr/bin/python3 mailbox/files/0389/verify/decode_check.py mailbox/files/0388 mailbox/files/0389
```

`decode_check.py` is the harness; the numbers below are its output verbatim. Format is the one
0388 proved and loaded: 640×480 row-major raster, `r0g2b4` (R bits 0-1, G 2-3, B 4-5), 85-ladder
expansion (0/85/170/255 — not the `level*255//3` uint8 arithmetic that produced 0388's declared
error).

## 1. Files and checksums (the table to compare against the card)

| card | bytes | sha256 |
|---|---|---|
| LIVE0005.BIN | 307200 | `4a3155cd087c99dab8971e4c565daab30204d25fd60aa79c9127852f9d76d569` |
| LIVE0006.BIN | 307200 | `57be837e2fb9f43064b7018d83681e74a07b1e89b5ae5e62327a3ed69e9b25d8` |
| LIVE0007.BIN | 307200 | `bc9d0072c98755c42559050cbb71bfbe64f3235c95f967f4608ef4c234e111b3` |
| LIVE0008.BIN | 307200 | `bcbc44cbfeaecad150ab1e0de74d719fc93d84329f2f92f1d5670676667d2f6b` |
| LIVE0009.BIN | 307200 | `59e51fb28b20971667763c7c45cdd4c6685c662f92fb270eb5a89c2b5ad7138c` |
| LIVE0010.BIN | 307200 | `0dc907a58b1d11e0588889751c75c5be00deffad3f2b7fa7078b9f57214312c8` |
| LIVE0011.BIN | 307200 | `96d4d59d0641d3c39ad104750a3b6e5219276d35b75e6df6bf49e30ef45bcdfd` |

## 2. The black band is gone — measured, against the card's own current files

The band is not judged by eye. Each card is decoded and scanned for leading/trailing runs of
columns (or rows) whose mean luminance is below 35/255. The **0388 files that are on the card
now** — the ones Stephen photographed with the band — carry exactly **200 dark columns** each
(200/640 = 31 % of the width; the band rotated to a side in this decode orientation, which is why
it reads as a top band on the frame). Every staged 0389 file carries **zero**:

| card | on-card (0388) dark cols | staged (0389) dark cols | on-card edge lum L/R | staged edge lum L/R |
|---|---|---|---|---|
| LIVE0005 | 200 | 0 | 0 / 77 | 72 / 83 |
| LIVE0006 | 200 | 0 | 0 / 69 | 51 / 63 |
| LIVE0007 | 200 | 0 | 0 / 105 | 109 / 77 |
| LIVE0008 | 200 | 0 | 0 / 69 | 53 / 74 |
| LIVE0009 | 200 | 0 | 0 / 101 | 116 / 86 |
| LIVE0010 | 200 | 0 | 0 / 73 | 116 / 53 |
| LIVE0011 | 200 | 0 | 0 / 111 | 174 / 75 |

No row runs either (dark_rows `(0,0)` on all seven; the on-card LIVE0006 also had 28 dark bottom
rows, also absent now). Mean "dark pixel" fraction drops from 31–49 % to 3–27 %, the residual being
shadow in the photos themselves.

## 3. The staged cards are the same photographs, cropped — not different images

Identity is checked geometrically, not by histogram: the on-card file's content region (columns
200–639) is compared with the leading fraction `f` of the staged file over a scan of `f`, by
normalised cross-correlation on 64×64 greyscale.

| card | on-card content starts | best NCC | at f |
|---|---|---|---|
| LIVE0005 | col 200 | 0.981 | 0.68 |
| LIVE0006 | col 200 | 0.981 | 0.68 |
| LIVE0007 | col 200 | 0.957 | 0.68 |
| LIVE0008 | col 200 | 0.978 | 0.68 |
| LIVE0009 | col 200 | 0.972 | 0.68 |
| LIVE0010 | col 200 | 0.972 | 0.68 |
| LIVE0011 | col 200 | 0.952 | 0.68 |

0.95–0.98 at a common `f = 0.68` on seven independent photographs is the signature of "same
content, band cut, scale unchanged". It also matches Juno's stated crop arithmetic: the 0388 crop
was top-anchored on a 945×2048 screenshot (3:4 crop = rows 0–1259, of which rows 0–395 are bars),
so the accepted card showed 864 of the 1256 content rows — 864/1256 = 0.688. The staged cards show
all 1256, which is the extra ~31 % of picture now included. A finer `f` scan (2 % steps, 2–3.5 s of
CPU) peaks at **0.997** for all seven at f = 0.69.

Contact sheet (2×7, on-card left / staged right, downscaled 2×):
`0389-old-vs-new-decode.png`.

## 4. Why the on-card half is not done

- Reader is attached and healthy: `lsusb` → `14cd:1212 Super Top microSD card reader`,
  `/dev/disk/by-id/usb-Mass_Storage_Device_121220160204-0:0 -> ../../sda`, `udisksctl status`
  lists it — **with 0 B of medium**: `lsblk` shows `sda 0B` and there is no `/dev/sda1`.
- Kernel log dates the removal: `sda: detected capacity change from 62333952 to 0` at
  **16:14:54 MST** — i.e. the card left the reader at the end of Stephen's 16:10–16:14 session,
  before this task was filed (16:17). No `sda` event since.

So the copy + on-card sha256 table needs one card insertion. Nothing else is missing: the seven
files are format-verified, band-free and content-verified above, and the copy itself is a
`cp` + `sync` + `sha256sum` pass.

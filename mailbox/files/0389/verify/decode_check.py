#!/usr/bin/env python3
"""0389 laptop-side verification of the regenerated LIVE0005-0011 cards.

Read-only: decodes the staged .BINs and the on-card (0388) set in the proven
640x480 r0g2b4 format and prints three checks:

  1. format gate   -- 307,200 bytes, decodes to a coherent 640x480 raster
  2. band metric   -- leading/trailing near-black column and row runs
                      (the letterbox band shows up as 200 dark columns)
  3. identity      -- NCC between the on-card card's content region and the
                      staged card, searching the content fraction. 0.997 at
                      f=0.69 means "same photo, band removed, the previously
                      cropped-off 31% of the content now included".

Usage: python3 decode_check.py <dir_0388_oncard> <dir_0389_staged>
Requires numpy + Pillow.
"""
import hashlib
import os
import sys

import numpy as np
from PIL import Image

W, H = 640, 480
BYTES = W * H  # r0g2b4 = 1 byte/px


def decode(path):
    d = np.fromfile(path, dtype=np.uint8)
    if d.size != BYTES:
        raise SystemExit(f"{path}: {d.size} bytes, expected {BYTES}")
    img = d.reshape(H, W)
    r = (img & 3).astype(np.uint16) * 85
    g = ((img >> 2) & 3).astype(np.uint16) * 85
    b = ((img >> 4) & 3).astype(np.uint16) * 85
    return np.dstack([r, g, b]).astype(np.uint8)


def edge_run(arr, thr=35.0):
    lead = 0
    for v in arr:
        if v < thr:
            lead += 1
        else:
            break
    trail = 0
    for v in arr[::-1]:
        if v < thr:
            trail += 1
        else:
            break
    return lead, trail


def band_stats(rgb):
    lum = rgb.mean(axis=2)
    col = lum.mean(axis=0)
    row = lum.mean(axis=1)
    cl, cr = edge_run(col)
    rt, rb = edge_run(row)
    return dict(pct_dark=round(float((lum < 30).mean() * 100), 1),
                dark_cols=(cl, cr), dark_rows=(rt, rb),
                edge_col_lum=(int(col[0]), int(col[-1])),
                edge_row_lum=(int(row[0]), int(row[-1])))


def ncc(a, b):
    a = a.astype(float) - a.mean()
    b = b.astype(float) - b.mean()
    den = np.sqrt((a * a).sum() * (b * b).sum())
    return float((a * b).sum() / den) if den else 0.0


def grey(rgb, size=(64, 64), crop=None):
    im = Image.fromarray(rgb)
    if crop:
        im = im.crop(crop)
    return np.array(im.convert("L").resize(size, Image.LANCZOS))


def main(olddir, newdir):
    print(f"{'card':<10}{'sha256':<66}{'bytes'}")
    for i in range(5, 12):
        f = f"LIVE{i:04d}.BIN"
        p = os.path.join(newdir, f)
        b = open(p, "rb").read()
        print(f"{f:<10}{hashlib.sha256(b).hexdigest():<66}{len(b)}")

    print("\nband metric (dark runs >= 35 lum, leading/trailing)")
    for i in range(5, 12):
        f = f"LIVE{i:04d}.BIN"
        o = band_stats(decode(os.path.join(olddir, f)))
        n = band_stats(decode(os.path.join(newdir, f)))
        print(f"{f}  on-card {o}")
        print(f"{f}  staged  {n}")

    print("\nidentity: NCC(on-card content region, staged[:f]) best over f")
    for i in range(5, 12):
        f = f"LIVE{i:04d}.BIN"
        old = decode(os.path.join(olddir, f))
        new = decode(os.path.join(newdir, f))
        col = old.mean(axis=(0, 2))
        first = int((col >= 35).argmax())
        og = grey(old, crop=(first, 0, W, H))
        best = max((round(ncc(og, grey(new, crop=(0, 0, int(W * f), H))), 3), f)
                   for f in [k / 100 for k in range(50, 86, 2)])
        print(f"{f}  content starts col {first}  NCC={best[0]} at f={best[1]}")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "mailbox/files/0388",
         sys.argv[2] if len(sys.argv) > 2 else "mailbox/files/0389")

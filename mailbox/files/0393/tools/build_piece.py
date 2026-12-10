#!/usr/bin/python3
"""Build the barbarian board piece from the approved illustration.

Source: mailbox/files/0393/barbarian-piece.webp (1120x2240, Stephen-approved
Dec 10 2026). It is a painted SCENE (figure + smoke + ground on a flat
(28,24,19) plate), not a pre-cut figure: every absolute-distance key from the
plate selects the whole lens-shaped content area (43% of the frame) as one
connected blob, because the vignette is content, not empty plate.

So the piece is produced the way 0374 produced its knight crops: the plate is
dropped, the content is cropped to its own extent, and the edge is feathered to
alpha instead of being a hard rectangle. A gamma lift brings its tonal range
into the range the shipped knight pieces occupy (measured, printed below).

Writes art/unit-barbarian.webp plus two debug PNGs for the human judgement:
the cutout on a checker, and a 64 px tile-sized composite.
"""
import json
import os
import sys

import numpy as np
from PIL import Image
from scipy import ndimage

SRC = "/home/astroboy/nordtronics/mailbox/files/0393/barbarian-piece.webp"
OUT = sys.argv[1] if len(sys.argv) > 1 else "art/unit-barbarian.webp"
DBG_DIR = sys.argv[2] if len(sys.argv) > 2 else "."

im = Image.open(SRC).convert("RGB")
a = np.asarray(im).astype(np.float32)
h, w, _ = a.shape

# --- content extent: local contrast, independent of the slow plate/vignette ---
small = np.asarray(im.resize((w // 4, h // 4), Image.BILINEAR)).astype(np.float32)
bgf = np.stack([ndimage.median_filter(small[..., c], size=61, mode="nearest") for c in range(3)], axis=-1)
bgf = np.asarray(Image.fromarray(bgf.astype(np.uint8)).resize((w, h), Image.BILINEAR)).astype(np.float32)
energy = ndimage.uniform_filter(np.abs(a - bgf).max(axis=2), 31)
mask = ndimage.binary_closing(energy > 6.0, np.ones((21, 21)))
lab, n = ndimage.label(mask)
sizes = ndimage.sum(mask, lab, range(1, n + 1))
mask = lab == (int(np.argmax(sizes)) + 1)
mask = ndimage.binary_fill_holes(ndimage.binary_closing(mask, np.ones((25, 25))))
ys, xs = np.where(mask)
y0, y1, x0, x1 = int(ys.min()), int(ys.max()), int(xs.min()), int(xs.max())

# --- tonal lift so the piece sits in the knights' range -------------------
opaque = a[mask]
mean_lum = float(opaque.mean())
TARGET = 80.0
gamma = np.log(TARGET / 255.0) / np.log(max(mean_lum, 1.0) / 255.0)
lifted = np.clip(255.0 * (a / 255.0) ** gamma, 0, 255)

# --- feathered elliptical alpha over the content box ----------------------
ch, cw = y1 - y0 + 1, x1 - x0 + 1
yy, xx = np.mgrid[0:ch, 0:cw]
cx, cy = (cw - 1) / 2.0, (ch - 1) / 2.0
r = np.sqrt(((xx - cx) / (cw * 0.5)) ** 2 + ((yy - cy) / (ch * 0.5)) ** 2)
feather = 0.18
alpha = np.clip((1.0 - r) / feather, 0.0, 1.0)
alpha = alpha ** 1.0

crop = np.dstack([lifted[y0:y1 + 1, x0:x1 + 1], alpha * 255.0]).astype(np.uint8)
piece = Image.fromarray(crop, "RGBA").resize((int(round(cw * 512.0 / ch)), 512), Image.LANCZOS)
piece.save(OUT, "WEBP", quality=88, method=6)

# --- debug #1: on a checker ----------------------------------------------
w2, h2 = piece.size
chk = np.zeros((h2, w2, 3), dtype=np.uint8)
for yy2 in range(0, h2, 16):
    for xx2 in range(0, w2, 16):
        chk[yy2:yy2 + 16, xx2:xx2 + 16] = 150 if ((yy2 // 16) + (xx2 // 16)) % 2 else 90
pg = np.asarray(piece).astype(np.float32)
al = pg[..., 3:4] / 255.0
Image.fromarray((pg[..., :3] * al + chk * (1 - al)).astype(np.uint8), "RGB").save(
    os.path.join(DBG_DIR, "piece-on-checker.png"))

# --- debug #2: tile-sized composite over the plains tile art -------------
tile = Image.open("art/tile-plains.webp").convert("RGBA")
small_piece = piece.resize((int(round(piece.width * 1.28 * tile.height / piece.height)),
                            int(round(tile.height * 1.28))), Image.LANCZOS)
base = tile.copy()
px = base.width // 2 - small_piece.width // 2
py = base.height - small_piece.height
base.alpha_composite(small_piece, (max(0, px), max(0, py)))
base.convert("RGB").save(os.path.join(DBG_DIR, "piece-on-tile.png"))

op = np.asarray(piece)[..., 3] > 128
lum = np.asarray(piece)[..., :3].mean(2)
print(json.dumps({
    "source": [w, h],
    "content_bbox": [x0, y0, x1, y1],
    "content_frac_of_frame": round(float(mask.mean()), 4),
    "source_content_mean_lum": round(mean_lum, 1),
    "gamma": round(float(gamma), 3),
    "clipped_high_frac": round(float((np.asarray(piece)[..., :3][op].max(1) >= 254).mean()), 5),
    "piece_size": list(piece.size),
    "opaque_frac": round(float(op.mean()), 4),
    "piece_mean_lum": round(float(lum[op].mean()), 1),
    "piece_p90_lum": round(float(np.percentile(lum[op], 90)), 1),
    "bytes": os.path.getsize(OUT),
}, indent=1))

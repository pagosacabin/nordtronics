#!/usr/bin/python3
"""Compose a review montage from the 0393 tile crops (human judgement aid)."""
import os
import sys

from PIL import Image, ImageDraw

D = sys.argv[1] if len(sys.argv) > 1 else "/tmp/0393-shots"
OUT = os.path.join(D, "0393-piece-montage.png")
SCALE = 4

rows = [
    ("diamond", "C3 seen", "diamond-camp-seen"),
    ("diamond", "D3 fogged", "diamond-camp-fogged"),
    ("diamond", "D3 revealed", "diamond-camp-revealed"),
    ("flat", "C3 seen", "flat-camp-seen"),
    ("flat", "D3 fogged", "flat-camp-fogged"),
    ("flat", "D3 revealed", "flat-camp-revealed"),
]

imgs = []
for label, cap, name in rows:
    p = os.path.join(D, "0393-%s.png" % name)
    im = Image.open(p).convert("RGB")
    im = im.resize((im.width * SCALE, im.height * SCALE), Image.NEAREST)
    canvas = Image.new("RGB", (im.width, im.height + 22), (24, 22, 20))
    canvas.paste(im, (0, 22))
    ImageDraw.Draw(canvas).text((4, 5), "%s %s" % (label, cap), fill=(255, 240, 210))
    imgs.append(canvas)

w = sum(i.width for i in imgs) + 10 * (len(imgs) + 1)
h = max(i.height for i in imgs) + 20
sheet = Image.new("RGB", (w, h), (12, 11, 10))
x = 10
for i in imgs:
    sheet.paste(i, (x, 10))
    x += i.width + 10
sheet.save(OUT)
print(OUT, sheet.size)

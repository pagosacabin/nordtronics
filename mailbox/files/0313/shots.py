#!/usr/bin/env python3
"""0313: proof screenshots (dark + light) and the 320 px no-horizontal-scroll check."""
import json
import os
import re
import sys

from playwright.sync_api import sync_playwright

URL = sys.argv[1]
OUT = sys.argv[2]
os.makedirs(OUT, exist_ok=True)
SRC = open("/home/astroboy/.hermes/profiles/cronrunner/cache/scratch/0313/measure.py").read()


def block(name):
    return re.search(name + r' = """(.*?)"""', SRC, re.S).group(1)


MIDGAME, HUD, FALL = block("MIDGAME"), block("HUD"), block("FALL")

SCREENS = [("hud", HUD, None), ("board", MIDGAME, None),
           ("fall-emberhold", FALL, "ember"), ("fall-frosthold", FALL, "nord")]

with sync_playwright() as pw:
    b = pw.chromium.launch(channel="chrome", args=["--no-sandbox"])
    report = []
    for scheme in ("dark", "light"):
        for width in (390, 320):
            ctx = b.new_context(viewport={"width": width, "height": 844},
                                device_scale_factor=2, color_scheme=scheme)
            p = ctx.new_page()
            p.goto(URL, wait_until="load")
            p.wait_for_timeout(500)
            for name, js, arg in SCREENS:
                p.goto(URL, wait_until="load")
                p.wait_for_timeout(400)
                p.evaluate(js, arg) if arg is not None else p.evaluate(js)
                p.wait_for_timeout(700)
                sw = p.evaluate("() => [document.documentElement.scrollWidth, innerWidth]")
                if width == 390:
                    p.screenshot(path=f"{OUT}/0313-{scheme}-{name}.png")
                report.append({"scheme": scheme, "width": width, "screen": name,
                               "scrollWidth": sw[0], "innerWidth": sw[1],
                               "ok": sw[0] <= sw[1]})
            ctx.close()
    b.close()
print(json.dumps(report, indent=1))
bad = [r for r in report if not r["ok"]]
print("ALL FIT" if not bad else "OVERFLOW: " + json.dumps(bad))
sys.exit(1 if bad else 0)

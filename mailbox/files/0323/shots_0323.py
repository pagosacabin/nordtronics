#!/usr/bin/env python3
"""0323: before/after screenshots (light+dark, phone width) and a responsive check.

  R1  no horizontal overflow on Settings at 320/390 px, for each selected level
  R2  before/after pairs captured from the base revision (0ef1402) and the branch
Usage: /usr/bin/python3 shots_0323.py <new_url> <base_url> <outdir>
"""
import sys

from playwright.sync_api import sync_playwright

NEW, BASE, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
LEVELS = ["noob", "normal", "advanced"]
fails = []


def check(name, cond, detail=""):
    print(("PASS  " if cond else "FAIL  ") + name + ("  [%s]" % detail if detail else ""), flush=True)
    if not cond:
        fails.append(name)


with sync_playwright() as pw:
    browser = pw.chromium.launch()
    for width in (320, 390):
        for scheme in ("light", "dark"):
            ctx = browser.new_context(color_scheme=scheme, viewport={"width": width, "height": 900},
                                      device_scale_factor=2)
            page = ctx.new_page()
            page.goto(NEW + "#/settings")
            page.wait_for_timeout(600)
            for lv in LEVELS:
                page.click('.diffbtn[data-diff="%s"]' % lv)
                page.wait_for_timeout(120)
                m = page.evaluate("""() => ({
                    scroll: document.documentElement.scrollWidth,
                    inner: window.innerWidth,
                    rowOverflow: (() => {
                      const r = document.getElementById('diffRow').getBoundingClientRect();
                      return Math.round(r.left + r.width) - window.innerWidth;
                    })()
                })""")
                check("no horizontal overflow at %dpx/%s with %s selected" % (width, scheme, lv),
                      m["scroll"] <= m["inner"], str(m))
            page.click('.diffbtn[data-diff="normal"]')
            page.wait_for_timeout(150)
            page.screenshot(path="%s/after-%s-%d.png" % (OUT, scheme, width), full_page=True)
            ctx.close()

    for scheme in ("light", "dark"):
        ctx = browser.new_context(color_scheme=scheme, viewport={"width": 390, "height": 900},
                                  device_scale_factor=2)
        page = ctx.new_page()
        page.goto(BASE + "#/settings")
        page.wait_for_timeout(600)
        page.evaluate("() => localStorage.removeItem('pc-difficulty')")
        page.reload()
        page.wait_for_timeout(600)
        page.screenshot(path="%s/before-%s-390.png" % (OUT, scheme), full_page=True)
        ctx.close()
    browser.close()

print("\n%d checks failed" % len(fails))
sys.exit(1 if fails else 0)

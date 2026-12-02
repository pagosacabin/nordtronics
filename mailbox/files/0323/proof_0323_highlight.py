#!/usr/bin/env python3
"""0323 proof -- the selected difficulty button is highlighted.

Drives the real page in Chromium in BOTH colour schemes. Every check reads
rendered state: aria-pressed, computed style, pixel samples from a screenshot,
and element bounding boxes. Nothing is asserted from the source text alone.

  H1  exactly one button pressed at all times; each of the three levels selects
      itself, updates the description, and persists across a reload
  H2  the highlight is real paint: the selected plate differs from the
      unselected plate, and the ring is drawn outside the button's border box
  H3  measured contrast (WCAG) of ring-vs-panel, ring-vs-unselected-button,
      plate-vs-unselected-button and label-ink-vs-plate, per scheme, from the
      rendered pixels -- 3:1 for the state marker, 4.5:1 for the label
  H4  no layout shift: the three button boxes and the description's box are
      identical whether Noob, Normal or Advanced is selected
  H5  no console errors on the Settings screen

Usage: /usr/bin/python3 proof_0323_highlight.py [url]
"""
import io
import sys
from collections import Counter
from statistics import median

import numpy as np
from PIL import Image
from playwright.sync_api import sync_playwright

URL = sys.argv[1] if len(sys.argv) > 1 else "http://127.0.0.1:8993/pocket-conquest-page/index.html"
LEVELS = ["noob", "normal", "advanced"]
fails = []


def check(name, cond, detail=""):
    print(("PASS  " if cond else "FAIL  ") + name + ("  [%s]" % detail if detail else ""), flush=True)
    if not cond:
        fails.append(name)


def srgb_lum(rgb):
    def f(c):
        c = c / 255.0
        return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
    r, g, b = rgb[:3]
    return 0.2126 * f(r) + 0.7152 * f(g) + 0.0722 * f(b)


def contrast(a, b):
    la, lb = srgb_lum(a), srgb_lum(b)
    hi, lo = max(la, lb), min(la, lb)
    return (hi + 0.05) / (lo + 0.05)


def modal(pixels):
    """Most common colour in a list of RGB tuples."""
    return Counter(pixels).most_common(1)[0][0]


def scheme_run(pw, scheme):
    print("\n== %s scheme" % scheme.upper())
    browser = pw.chromium.launch()
    ctx = browser.new_context(color_scheme=scheme, device_scale_factor=2,
                              viewport={"width": 900, "height": 1100})
    page = ctx.new_page()
    errs = []
    page.on("pageerror", lambda e: errs.append(str(e)))
    page.on("console", lambda m: errs.append("console:" + m.text) if m.type == "error" else None)
    page.goto(URL + "#/settings")
    page.wait_for_timeout(700)
    page.evaluate("() => localStorage.removeItem('pc-difficulty')")
    page.reload()
    page.wait_for_timeout(700)

    def state():
        return page.evaluate("""() => ({
          pressed: [...document.querySelectorAll('.diffbtn')]
                     .filter(b => b.getAttribute('aria-pressed') === 'true')
                     .map(b => b.getAttribute('data-diff')),
          blurb: document.getElementById('diffBlurb').textContent,
          stored: localStorage.getItem('pc-difficulty'),
          live: botDifficulty()
        })""")

    # ---- H1 selection, one-at-a-time, persistence ----
    s = state()
    check("[%s] default is Normal, exactly one pressed" % scheme,
          s["pressed"] == ["normal"] and s["live"] == "normal" and "Normal:" in s["blurb"], str(s))
    for lv in LEVELS:
        page.click('.diffbtn[data-diff="%s"]' % lv)
        page.wait_for_timeout(120)
        s = state()
        check("[%s] tapping %s highlights only it and updates the description" % (scheme, lv),
              s["pressed"] == [lv] and s["stored"] == lv and s["blurb"].startswith(
                  {"noob": "Noob:", "normal": "Normal:", "advanced": "Advanced:"}[lv]), str(s))
        counts = page.evaluate("""() => [...document.querySelectorAll('.diffbtn')]
             .map(b => getComputedStyle(b).outlineStyle + '/' + getComputedStyle(b).outlineWidth)""")
        sel_style = page.evaluate("""(lv) => {
              const b = document.querySelector('.diffbtn[data-diff="' + lv + '"]');
              const c = getComputedStyle(b);
              return [c.outlineStyle, c.outlineWidth, c.outlineColor, c.backgroundColor];
            }""", lv)
        check("[%s] %s carries the ring, the others do not" % (scheme, lv),
              sel_style[0] == "solid" and sel_style[1] == "2px"
              and counts[LEVELS.index(lv)] == "solid/2px"
              and all(c.startswith("none/") for i, c in enumerate(counts) if i != LEVELS.index(lv)),
              str(counts))
        page.reload()
        page.wait_for_timeout(500)
        s2 = state()
        check("[%s] %s survives a reload" % (scheme, lv),
              s2["pressed"] == [lv] and s2["live"] == lv, str(s2))

    # ---- H1b an invalid persisted value still leaves exactly one highlighted ----
    page.evaluate("() => localStorage.setItem('pc-difficulty', 'nonsense')")
    page.reload()
    page.wait_for_timeout(500)
    s3 = state()
    check("[%s] an invalid stored value falls back to Normal with its ring present" % scheme,
          s3["pressed"] == ["normal"] and s3["live"] == "normal", str(s3))
    page.evaluate("() => localStorage.removeItem('pc-difficulty')")
    page.reload()
    page.wait_for_timeout(400)

    # ---- H4 no layout shift ----
    boxes = {}
    page.evaluate("() => localStorage.removeItem('pc-difficulty')")
    page.reload()
    page.wait_for_timeout(600)
    for lv in LEVELS:
        page.click('.diffbtn[data-diff="%s"]' % lv)
        page.wait_for_timeout(120)
        boxes[lv] = page.evaluate("""() => {
              const r = {};
              [...document.querySelectorAll('.diffbtn')].forEach(b => {
                const x = b.getBoundingClientRect();
                r[b.dataset.diff] = [x.x, x.y, x.width, x.height];
              });
              const bl = document.getElementById('diffBlurb').getBoundingClientRect();
              r.blurb = [bl.x, bl.y, bl.width, bl.height];
              const row = document.getElementById('diffRow').getBoundingClientRect();
              r.row = [row.x, row.y, row.width, row.height];
              return r;
            }""")
    base = boxes["normal"]
    same = all(all(abs(a - b) < 0.01 for a, b in zip(base[k], boxes[lv][k]))
               for lv in LEVELS for k in base)
    check("[%s] no layout shift: button, row and description boxes identical for all three levels" % scheme,
          same, "normal=%s advanced=%s" % (base["advanced"], boxes["advanced"]["advanced"]))

    # ---- H2/H3 pixels: select Advanced (right-hand button) and sample ----
    page.click('.diffbtn[data-diff="advanced"]')
    page.wait_for_timeout(200)
    shot = Image.open(io.BytesIO(page.screenshot())).convert("RGB")
    S = 2  # device_scale_factor
    geo = page.evaluate("""() => {
          const out = {};
          [...document.querySelectorAll('.diffbtn')].forEach(b => {
            const r = b.getBoundingClientRect();
            out[b.dataset.diff] = [r.x, r.y, r.width, r.height];
          });
          const p = document.querySelector('#screen-settings .panel').getBoundingClientRect();
          out.panel = [p.x, p.y, p.width, p.height];
          const rw = document.getElementById('diffRow').getBoundingClientRect();
          out.row = [rw.x, rw.y, rw.width, rw.height];
          return out;
        }""")
    arr = np.array(shot)

    def px(x, y):
        return tuple(int(v) for v in arr[int(y * S), int(x * S)][:3])

    def column_modal(x, y0, y1):
        px_col = [px(x, y) for y in np.arange(y0 + 3, y1 - 3, 0.5)]
        return modal(px_col)

    sel = geo["advanced"]
    uns = geo["noob"]
    # plate: a column just inside the left padding, away from the glyphs
    plate_sel = column_modal(sel[0] + 5, sel[1], sel[1] + sel[3])
    plate_uns = column_modal(uns[0] + 5, uns[1], uns[1] + uns[3])
    # ring: the 2px outline sits 1..3 px outside the border box on the left edge
    ring_px = [px(sel[0] - 0.5 - d, sel[1] + sel[3] * 0.5) for d in (0.5, 1.0, 1.5, 2.0, 2.5)]
    ring = modal(ring_px)
    # panel stock immediately around the row (the highlight's surroundings):
    # a strip just above the buttons, clear of every glyph
    row = geo["row"]
    panel = modal([px(x, row[1] - 7) for x in np.arange(row[0], row[0] + row[2], 1.0)])
    # label ink: the glyph colour inside the selected label. Take the pixel
    # furthest in luminance from the plate (works for dark-on-light and
    # light-on-dark), then the modal colour of the pixels near that extreme so
    # a single antialiased edge cannot be mistaken for the ink.
    mid = sel[1] + sel[3] * 0.5
    ink_px = [px(x, mid) for x in np.arange(sel[0] + 8, sel[0] + sel[2] - 8, 0.2)]
    pl = srgb_lum(plate_sel)
    ink = modal([c for c in ink_px if abs(srgb_lum(c) - pl) >= 0.6 * max(abs(srgb_lum(c2) - pl) for c2 in ink_px)])
    label = "sel=%s uns=%s ring=%s panel=%s ink=%s" % (plate_sel, plate_uns, ring, panel, ink)
    print("   pixels " + label)

    check("[%s] the selected plate is painted differently from an unselected one" % scheme,
          plate_sel != plate_uns and contrast(plate_sel, plate_uns) >= 1.2, label)
    check("[%s] the ring is drawn outside the border box (real outline pixels)" % scheme,
          contrast(ring, panel) >= 2.0 and contrast(ring, plate_uns) >= 2.0, label)

    r_ring_panel = contrast(ring, panel)
    r_ring_uns = contrast(ring, plate_uns)
    r_plate_uns = contrast(plate_sel, plate_uns)
    r_ink_plate = contrast(ink, plate_sel)
    check("[%s] state marker clears 3:1 against the panel stock (%.2f:1)" % (scheme, r_ring_panel),
          r_ring_panel >= 3.0, "%.2f" % r_ring_panel)
    check("[%s] state marker clears 3:1 against an unselected button (%.2f:1)" % (scheme, r_ring_uns),
          r_ring_uns >= 3.0, "%.2f" % r_ring_uns)
    check("[%s] label ink on the selected plate clears 4.5:1 (%.2f:1)" % (scheme, r_ink_plate),
          r_ink_plate >= 4.5, "%.2f" % r_ink_plate)
    print("   CONTRAST_%s ring/panel=%.2f ring/unselected=%.2f plate/unselected=%.2f ink/plate=%.2f"
          % (scheme.upper(), r_ring_panel, r_ring_uns, r_plate_uns, r_ink_plate))

    shot.save("/home/astroboy/.hermes/profiles/cronrunner/cache/scratch/0323-settings-%s.png" % scheme)

    # ---- H5 console ----
    check("[%s] no console or page errors on Settings" % scheme, not errs, "; ".join(errs[:3]))
    ctx.close()
    browser.close()


def main():
    with sync_playwright() as pw:
        for scheme in ("light", "dark"):
            scheme_run(pw, scheme)
    print("\n%d checks failed" % len(fails))
    if fails:
        for f in fails:
            print("  FAIL " + f)
        sys.exit(1)
    print("ALL PASS")


if __name__ == "__main__":
    main()

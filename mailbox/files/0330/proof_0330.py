#!/usr/bin/env python3
"""0330 proof -- the product version is on the menu, from one source.

  A the menu shows "Pocket Conquest 0.8" without opening another screen
  B one source: mutating PRODUCT_VERSION moves the menu, the How to Play header
    and the tab title together (a second literal would leave one behind)
  C contrast >= 4.5:1 in both colour schemes, measured from rendered pixels
  D no layout shift of the menu buttons vs the base page at 320/390/480 px
  E no horizontal overflow at those widths
  F no page errors

Usage: /usr/bin/python3 proof_0330.py [page_url] [base_page_url]
"""
import io
import sys
from collections import Counter

from playwright.sync_api import sync_playwright
from PIL import Image

PAGE = sys.argv[1] if len(sys.argv) > 1 else "http://127.0.0.1:8995/pocket-conquest-page/index.html"
BASE = sys.argv[2] if len(sys.argv) > 2 else "http://127.0.0.1:8996/pocket-conquest-page/index.html"
fails = []


def check(name, cond, detail=""):
    print(("PASS  " if cond else "FAIL  ") + name + ("  [%s]" % detail if detail else ""), flush=True)
    if not cond:
        fails.append(name)


def lin(c):
    c = c / 255.0
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4


def lum(rgb):
    return 0.2126 * lin(rgb[0]) + 0.7152 * lin(rgb[1]) + 0.0722 * lin(rgb[2])


def ratio(a, b):
    la, lb = lum(a), lum(b)
    hi, lo = max(la, lb), min(la, lb)
    return (hi + 0.05) / (lo + 0.05)


def text_contrast(page, selector):
    """Measure the text's colour against the background it actually sits on.

    Screenshot the element's box, take the most common colour as the background,
    and the pixel furthest from it as the glyph core (the anti-aliased edges sit
    between the two and would flatter the result).
    """
    el = page.query_selector(selector)
    box = el.bounding_box()
    png = page.screenshot(clip={"x": box["x"], "y": box["y"],
                                "width": max(1, box["width"]), "height": max(1, box["height"])})
    im = Image.open(io.BytesIO(png)).convert("RGB")
    px = list(im.getdata())
    bg = Counter(px).most_common(1)[0][0]
    far = max(px, key=lambda p: abs(p[0] - bg[0]) + abs(p[1] - bg[1]) + abs(p[2] - bg[2]))
    return round(ratio(far, bg), 2), bg, far


def menu_boxes(page):
    return page.evaluate("""() => Array.from(document.querySelectorAll('.splash-menu .splash-btn'))
        .filter(b => !b.classList.contains('hidden'))
        .map(b => { const r = b.getBoundingClientRect(); return [b.textContent.trim(), Math.round(r.x), Math.round(r.y), Math.round(r.width), Math.round(r.height)]; })""")


def main():
    with sync_playwright() as pw:
        # ---- A. the version is on the menu, no navigation --------------------
        b = pw.chromium.launch()
        p = b.new_page(viewport={"width": 390, "height": 844})
        errs = []
        p.on("pageerror", lambda e: errs.append("pageerror: " + str(e)))
        p.on("console", lambda m: errs.append("console: " + m.text) if m.type == "error" else None)
        p.goto(PAGE)
        p.wait_for_timeout(700)
        shown = p.evaluate("() => document.querySelector('.splash-ver').textContent.trim()")
        check("A the menu shows the product version", shown == "Pocket Conquest 0.8", shown)
        check("A it is visible on the intro screen",
              p.evaluate("() => { const e = document.querySelector('.splash-ver'); const r = e.getBoundingClientRect(); const s = getComputedStyle(e); return r.width > 0 && r.height > 0 && s.visibility !== 'hidden' && s.display !== 'none' && location.hash !== '#/docs'; }"),
              "")
        check("A the tab title agrees", p.evaluate("() => document.title") == "Pocket Conquest 0.8",
              p.evaluate("() => document.title"))

        # ---- B. one source ---------------------------------------------------
        moved = p.evaluate("""() => {
            PRODUCT_VERSION = '9.9-test';
            applyProductVersion();
            const menu = document.querySelector('.splash-ver').textContent.trim();
            nav('docs');
            const docs = document.querySelector('#screen-docs .sub').textContent.trim();
            nav('intro');
            return { menu: menu, docs: docs, title: document.title };
        }""")
        check("B changing the constant changes the menu", "9.9-test" in moved["menu"], moved["menu"])
        check("B ... and the How to Play header", "9.9-test" in moved["docs"], moved["docs"])
        check("B ... and the tab title", moved["title"] == "Pocket Conquest 9.9-test", moved["title"])
        p.reload()
        p.wait_for_timeout(500)
        check("B a fresh load is back to the real version",
              p.evaluate("() => document.title") == "Pocket Conquest 0.8", p.evaluate("() => document.title"))
        stale = p.evaluate("""() => {
            const body = document.body.innerHTML;
            const hits = body.match(/Pocket Conquest 0\\.8/g) || [];
            return hits.length;
        }""")
        check("B no second product-version literal in the page body", stale <= 0, stale)
        # Copilot 0330 NIT: the served file itself must hold exactly one "0.8"
        import urllib.request
        raw = urllib.request.urlopen(PAGE).read().decode("utf-8", "replace")
        check("B the served HTML holds exactly one 0.8 literal", raw.count("0.8") == 1,
              "%d occurrence(s)" % raw.count("0.8"))
        check("B the static title no longer names a version", "<title>Pocket Conquest</title>" in raw, "")

        # ---- C. contrast, both schemes --------------------------------------
        p.add_style_tag(content="*{animation:none!important;transition:none!important}")
        p.wait_for_timeout(1200)
        for scheme in ("dark", "light"):
            p.emulate_media(color_scheme=scheme)
            p.wait_for_timeout(500)
            r, bg, fg = text_contrast(p, ".splash-ver")
            check("C %s: the version text reaches 4.5:1" % scheme, r >= 4.5, "%s bg=%s text=%s" % (r, bg, fg))
        p.emulate_media(color_scheme="dark")

        # ---- D/E. responsive: no shift, no overflow --------------------------
        p2 = pw.chromium.launch().new_page()
        p2.goto(BASE)
        # same animation freeze as p: a button measured mid-fade sits a few px
        # away from its final place, which would read as a layout shift
        p2.add_style_tag(content="*{animation:none!important;transition:none!important}")
        p2.wait_for_timeout(900)
        for w in (320, 390, 480):
            p.set_viewport_size({"width": w, "height": 800})
            p.wait_for_timeout(250)
            p2.set_viewport_size({"width": w, "height": 800})
            p2.wait_for_timeout(250)
            now, before = menu_boxes(p), menu_boxes(p2)
            check("D %dpx: the menu buttons did not move" % w, now == before, "%s vs %s" % (now, before))
            over = p.evaluate("() => document.documentElement.scrollWidth - window.innerWidth")
            check("E %dpx: no horizontal overflow" % w, over <= 0, over)
            txt = p.evaluate("() => document.querySelector('.splash-ver').textContent.trim()")
            check("E %dpx: the version is still on one line" % w, txt == "Pocket Conquest 0.8", txt)

        check("F no page errors", not errs, errs[:3])
        b.close()

    print("\nRESULT: " + ("ALL PASS" if not fails else "FAILURES: " + ", ".join(fails)))
    sys.exit(0 if not fails else 1)


if __name__ == "__main__":
    main()

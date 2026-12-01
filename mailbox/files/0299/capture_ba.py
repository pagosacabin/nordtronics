#!/usr/bin/env python3
"""0299 before/after capture: board, tech bar, and an assault, from one page URL.

Usage: /usr/bin/python3 capture_ba.py <page-url> <out-dir> <label>
Writes <label>-board.png, <label>-techbar.png, <label>-assault.png.
"""
import pathlib, sys
from playwright.sync_api import sync_playwright

url, out, label = sys.argv[1], pathlib.Path(sys.argv[2]), sys.argv[3]
out.mkdir(parents=True, exist_ok=True)

SCENE = """() => {
  S = newState(fixedLayout());
  S.tiles['C1'].owner = 'ember'; S.tiles['C1'].armies = 1; S.tiles['C1'].terrain = 'plains';
  S.tiles['B2'].armies = 8; S.tiles['B2'].immobile = 0;
  runFullAssault('nord', 'B2', 'C1', 6, []); render();
  return S.log.filter(e => e.kind === 'battle').length;
}"""

with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={"width": 1280, "height": 1100})
    errs = []
    pg.on("pageerror", lambda e: errs.append(str(e)))
    pg.goto(url, wait_until="load")
    pg.wait_for_timeout(700)
    pg.locator("#board").screenshot(path=str(out / f"{label}-board.png"))
    pg.locator(".techbar").screenshot(path=str(out / f"{label}-techbar.png"))
    rounds = pg.evaluate(SCENE)
    pg.wait_for_timeout(500)
    pg.locator("#board").screenshot(path=str(out / f"{label}-assault-board.png"))
    pg.locator("#log").screenshot(path=str(out / f"{label}-assault-log.png"))
    print(f"{label}: battle rounds={rounds} pageerrors={errs}")
    b.close()

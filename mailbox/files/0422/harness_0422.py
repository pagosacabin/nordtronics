#!/usr/bin/env python3
"""0422 harness: Research panel description line must follow the selected tech.

Drives the real page UI at phone width (412x915, dsf 2, touch):
  splash -> New Game -> vs Friend card -> game screen -> Research sheet.
Checks:
  A. fresh game: Cartography offered (fog on) and its static line present.
  B. tap Smithing -> description line is Smithing's own; no Cartography line;
     confirm box reads "Research Smithing for 10 gold?".
  C. purchase regression: confirm -> gold 10->0, smithing owned, confirm gone.
  D. every one of the six techs: tap -> desc line == "Name — own blurb." and
     no other tech's line present. (gold raised in-page for the 15g techs.)
Mode "base" (--expect-defect): stops after B and reports DEFECT PRESENT when
the Smithing tap still shows the Cartography line (the 0422 bug).
Usage: harness_0422.py <page-url> <out-dir> [fixed|base]
"""
import sys, os
from playwright.sync_api import sync_playwright

URL = sys.argv[1]
OUT = sys.argv[2]
MODE = sys.argv[3] if len(sys.argv) > 3 else "fixed"
os.makedirs(OUT, exist_ok=True)
LOG = []
def log(*a):
    s = " ".join(str(x) for x in a)
    LOG.append(s); print(s, flush=True)
FAILS = []
def check(cond, msg):
    log(("PASS " if cond else "FAIL ") + msg)
    if not cond: FAILS.append(msg)

EM = "\u2014"
EXPECT = {
    "smithing":      f"Smithing {EM} +1 attack in assaults.",
    "fortification": f"Fortification {EM} +1 defense when defending.",
    "logistics":     f"Logistics {EM} move 2 tiles (no attack after).",
    "banking":       f"Banking {EM} each town you own pays 5 instead of 4.",
    "siege":         f"Siege {EM} +2 attacking towns and capitals.",
    "cartography":   f"Cartography {EM} reveal the foe capital and all fixed terrain (towns, camps, treasures).",
}
STATIC_CARTO = f"Cartography {EM} reveal the foe capital and all fixed terrain."

def whys(page):
    return page.evaluate("""() => Array.from(document.querySelectorAll('#techBar .tresearch .why'))
        .map(e => e.textContent.trim().replace(/\\s+/g, ' '))""")

def shot(page, name):
    p = os.path.join(OUT, name)
    page.screenshot(path=p)
    log("shot", p)

with sync_playwright() as pw:
    browser = pw.chromium.launch(args=["--no-sandbox"])
    ctx = browser.new_context(viewport={"width": 412, "height": 915},
                              device_scale_factor=2, is_mobile=True, has_touch=True)
    page = ctx.new_page()
    page.on("pageerror", lambda e: log("PAGEERROR", str(e)[:300]))
    page.goto(URL)
    page.wait_for_selector("#introPlayBtn", state="visible", timeout=15000)
    page.tap("#introPlayBtn")
    page.wait_for_selector('.opp-card[data-mode="friend"]', state="visible", timeout=15000)
    page.tap('.opp-card[data-mode="friend"]')
    page.wait_for_selector("#barResearchBtn", state="visible", timeout=20000)
    page.tap("#barResearchBtn")
    btn = page.locator('button.techbtn[data-tech="smithing"]')
    btn.wait_for(state="visible", timeout=15000)
    state = page.evaluate("""() => ({gold: S.gold.nord, fog: S.fog ? true : false,
        capsFog: capsFogInPlay(), turn: S.turn, ply: S.ply,
        offered: Array.from(document.querySelectorAll('#techBar button.techbtn'))
          .map(b => b.getAttribute('data-tech'))})""")
    log("state", state)
    check(state["capsFog"] is True, "A precondition: capital fog in play (Cartography offered)")
    check("cartography" in state["offered"], "A precondition: cartography button offered")
    check(state["gold"] == 10, f"A precondition: fresh-game gold is 10 (got {state['gold']})")
    w0 = whys(page)
    log("whys@open", w0)
    check(STATIC_CARTO in w0, "A: pre-tap static Cartography line present (0335)")
    shot(page, "01-sheet-open.png")

    # B: tap Smithing
    btn.tap()
    page.wait_for_selector("#researchConfirm", state="visible", timeout=10000)
    w1 = whys(page)
    confirm = page.evaluate("() => document.querySelector('#researchConfirm .why')?.textContent.trim()")
    log("whys@smithing", w1, "| confirm:", confirm)
    shot(page, "02-smithing-selected.png")
    if MODE == "base":
        defect = (STATIC_CARTO in w1) and (EXPECT["smithing"] not in w1)
        if defect:
            log("DEFECT PRESENT on base")
        else:
            log("DEFECT ABSENT on base")
        check(confirm == "Research Smithing for 10 gold? Research can\u2019t be undone.",
              "B(base): confirm box already read Smithing correctly")
        with open(os.path.join(OUT, "harness-base.log"), "w") as f:
            f.write("\n".join(LOG) + "\n")
        sys.exit(0 if defect else 1)
    check(EXPECT["smithing"] in w1, "B: Smithing selected -> Smithing's own description line")
    check(STATIC_CARTO not in w1, "B: Cartography line gone once Smithing selected")
    check(all(not (w.startswith("Cartography ")) for w in w1), "B: no Cartography text anywhere in the row")
    check(confirm == "Research Smithing for 10 gold? Research can\u2019t be undone.",
          "B: confirm box unchanged and correct")

    # C: purchase regression
    page.tap("#researchGo")
    page.wait_for_timeout(600)
    st = page.evaluate("""() => ({gold: S.gold.nord, techs: S.techs.nord.slice(),
        confirm: !!document.getElementById('researchConfirm'),
        smithBtn: !!document.querySelector('button.techbtn[data-tech="smithing"]'),
        owned: Array.from(document.querySelectorAll('#techBar .techown'))
          .map(e => e.textContent.trim().replace(/\\s+/g, ' '))})""")
    log("after purchase", st)
    check(st["gold"] == 0, "C: gold deducted 10 -> 0")
    check("smithing" in st["techs"], "C: smithing now owned")
    check(st["confirm"] is False, "C: confirm box cleared")
    check(st["smithBtn"] is False, "C: smithing button removed from the row")
    check(any("Smithing" in o for o in st["owned"]), "C: smithing shows in owned-tech display")
    shot(page, "03-after-purchase.png")

    # D: every tech's own line (raise gold in-page so 15g techs are enabled)
    page.evaluate("""() => { S.techs.nord = []; S.researchedPly.nord = 0; S.gold.nord = 99;
        ui.researchConfirm = null; render(); }""")
    page.wait_for_timeout(400)
    for tech, exp in EXPECT.items():
        b = page.locator(f'button.techbtn[data-tech="{tech}"]')
        b.wait_for(state="visible", timeout=10000)
        b.tap()
        page.wait_for_selector("#researchConfirm", state="visible", timeout=10000)
        w = whys(page)
        others = [t for t, e2 in EXPECT.items() if t != tech and e2 in w]
        # pre-tap static line also counts as another tech's text when armed on a non-cartography tech
        if tech != "cartography" and STATIC_CARTO in w: others.append("<static-cartography>")
        check(exp in w, f"D: {tech} selected -> own line present")
        check(not others, f"D: {tech} selected -> no other tech's line present ({others})")
        if tech == "banking":
            shot(page, "04-banking-selected.png")
        if tech == "cartography":
            shot(page, "05-cartography-selected.png")
        page.tap("#researchCancel")
        page.wait_for_timeout(300)

    browser.close()

log(f"RESULT mode={MODE} fails={len(FAILS)}")
with open(os.path.join(OUT, f"harness-{MODE}.log"), "w") as f:
    f.write("\n".join(LOG) + "\n")
sys.exit(1 if FAILS else 0)

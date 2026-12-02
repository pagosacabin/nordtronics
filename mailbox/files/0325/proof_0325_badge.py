#!/usr/bin/env python3
"""0325 proof -- the play screen names the mode and the live difficulty.

Drives the real page in Chromium in BOTH colour schemes, at three phone widths.
Every check reads rendered state: textContent, computed style, bounding boxes,
and pixel samples from a screenshot. Nothing is asserted from source text.

  B1  per-mode text: vs Computer <dot> <difficulty>, vs Juno, vs Agent, vs Friend
  B2  the badge tracks a difficulty change made in Settings mid-game, without a
      reload, and the game itself is not reset by that trip
  B3  after a reload the resumed game's badge is correct (and difficulty persists)
  B4  a share code opens as vs Friend
  B5  the badge is empty (and takes no room) when no game is on screen
  B6  measured contrast (WCAG) of badge ink on badge plate, per scheme, from the
      rendered pixels -- 4.5:1 required for informational text
  B7  no layout shift: board, score and tech boxes are identical for every mode
      and difficulty; no horizontal overflow at 320/390/480 px
  B8  no console or page errors on the game screen

Usage: /usr/bin/python3 proof_0325_badge.py [url] [base_url]
"""
import io
import sys
from collections import Counter

import numpy as np
from PIL import Image
from playwright.sync_api import sync_playwright

URL = sys.argv[1] if len(sys.argv) > 1 else "http://127.0.0.1:8995/pocket-conquest-page/index.html"
BASE = sys.argv[2] if len(sys.argv) > 2 else None
OUT = "/home/astroboy/nordtronics/mailbox/files/0325/shots"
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
    return Counter(pixels).most_common(1)[0][0]


BADGE = """() => {
  const el = document.getElementById('modeBadge');
  if (!el) return null;
  const cs = getComputedStyle(el);
  const r = el.getBoundingClientRect();
  return { text: el.textContent, mode: el.getAttribute('data-mode'),
           display: cs.display, color: cs.color, bg: cs.backgroundColor,
           box: [r.x, r.y, r.width, r.height] };
}"""

BOXES = """() => {
  const g = s => { const e = document.querySelector(s); if (!e) return null;
                   const r = e.getBoundingClientRect();
                   return [r.x, r.y + window.scrollY, r.width, r.height]; };
  return { badge: g('#modeBadge'), board: g('.board-frame'), score: g('#scoreboard'),
           tech: g('#techBar'), turn: g('#turnPanel'),
           overflow: [document.documentElement.scrollWidth, window.innerWidth,
                      document.documentElement.scrollHeight, window.innerHeight] };
}"""


def same_box(a, b, tol=0.01):
    return a is not None and b is not None and all(abs(x - y) <= tol for x, y in zip(a, b))


def new_page(pw, scheme, width=390, height=900):
    browser = pw.chromium.launch()
    ctx = browser.new_context(color_scheme=scheme, device_scale_factor=2,
                              viewport={"width": width, "height": height})
    page = ctx.new_page()
    errs = []
    page.on("pageerror", lambda e: errs.append(str(e)))
    page.on("console", lambda m: errs.append("console:" + m.text) if m.type == "error" else None)
    page.goto(URL)
    page.wait_for_timeout(500)
    return browser, ctx, page, errs


def badge(page):
    return page.evaluate(BADGE)


def start_game(page, mode):
    """From whatever screen, go menu -> play -> pick mode (real taps)."""
    page.evaluate("() => { if (typeof S !== 'undefined' && S) { window.__S = S; } }")
    page.evaluate("() => nav('play')")
    page.wait_for_timeout(150)
    page.click('.opp-card[data-mode="%s"]' % mode)
    page.wait_for_timeout(350)


def fingerprint(page):
    return page.evaluate("""() => ({
        ply: S.ply, turn: S.turn, gold: JSON.stringify(S.gold),
        tiles: Object.keys(S.tiles).map(k => k + ':' + S.tiles[k].owner + ':' + S.tiles[k].armies).join(','),
        winner: S.winner })""")


def scheme_run(pw, scheme):
    print("\n== %s scheme (390 px)" % scheme.upper())
    browser, ctx, page, errs = new_page(pw, scheme)

    # ---- B5 no game on screen: empty and not rendered ----
    b = badge(page)
    hidden = page.evaluate("() => document.getElementById('screen-game').classList.contains('hidden')")
    check("[%s] before a game is started the badge is not on screen" % scheme,
          b["box"][2] == 0 and b["box"][3] == 0 and hidden, "hidden=%s %s" % (hidden, b))
    # the empty-state rule itself: no game state -> empty text -> display:none
    empty = page.evaluate("""() => { const keep = S; S = null; renderModeBadge();
        const el = document.getElementById('modeBadge');
        const out = [el.textContent, getComputedStyle(el).display,
                     el.getBoundingClientRect().width, el.getBoundingClientRect().height];
        S = keep; render(); return out; }""")
    check("[%s] no game state -> empty badge with display:none (takes no room)" % scheme,
          empty[0] == "" and empty[1] == "none" and empty[2] == 0 and empty[3] == 0, str(empty))

    # ---- B1 vs Computer, default difficulty ----
    page.evaluate("() => localStorage.removeItem('pc-difficulty')")
    page.reload(); page.wait_for_timeout(500)
    start_game(page, "computer")
    b = badge(page)
    check("[%s] vs Computer default reads 'vs Computer · Normal'" % scheme,
          b["text"] == "vs Computer \u00b7 Normal" and b["display"] != "none", str(b))

    # ---- B2 mid-game difficulty change, no reload ----
    fp0 = fingerprint(page)
    page.evaluate("() => { ui.started = true; nav('settings'); }")
    page.wait_for_timeout(200)
    page.click('.diffbtn[data-diff="advanced"]')
    page.wait_for_timeout(200)
    page.evaluate("() => nav('game')")
    page.wait_for_timeout(300)
    b2 = badge(page)
    fp1 = fingerprint(page)
    check("[%s] a Settings tap moves the badge to Advanced without a reload" % scheme,
          b2["text"] == "vs Computer \u00b7 Advanced", str(b2))
    check("[%s] the same trip did not reset or alter the game" % scheme, fp0 == fp1,
          "ply=%s/%s turn=%s/%s" % (fp0["ply"], fp1["ply"], fp0["turn"], fp1["turn"]))
    check("[%s] botDifficulty() agrees with the badge" % scheme,
          page.evaluate("() => botDifficulty()") == "advanced")

    # ---- B1 other difficulties ----
    for lv, name in (("noob", "Noob"), ("normal", "Normal"), ("advanced", "Advanced")):
        page.evaluate("() => { nav('settings'); }"); page.wait_for_timeout(120)
        page.click('.diffbtn[data-diff="%s"]' % lv); page.wait_for_timeout(150)
        page.evaluate("() => nav('game')"); page.wait_for_timeout(250)
        bb = badge(page)
        check("[%s] difficulty %s shown as '%s'" % (scheme, lv, name),
              bb["text"] == "vs Computer \u00b7 " + name, str(bb))

    # ---- B1 other modes, in session ----
    for mode, label in (("juno", "vs Juno"), ("agent", "vs Agent"), ("friend", "vs Friend")):
        start_game(page, mode)
        bb = badge(page)
        check("[%s] %s shows '%s'" % (scheme, mode, label),
              bb["text"] == label and bb["mode"] == mode, str(bb))

    # ---- B7 layout stability across every mode/difficulty ----
    stable = True
    detail = []
    per_mode = {}
    for mode in ("computer", "juno", "agent", "friend"):
        start_game(page, mode)
        per_mode[mode] = page.evaluate(BOXES)   # this mode's normal-difficulty layout
        for lv in ("noob", "normal", "advanced"):
            page.evaluate("() => nav('settings')"); page.wait_for_timeout(80)
            page.click('.diffbtn[data-diff="%s"]' % lv); page.wait_for_timeout(120)
            page.evaluate("() => nav('game')"); page.wait_for_timeout(200)
            bx = page.evaluate(BOXES)
            bad = [k for k in ("board", "score", "tech", "turn")
                   if not same_box(per_mode[mode][k], bx[k])]
            if bad:
                stable = False
                detail.append("%s/%s %s" % (mode, lv, "; ".join(
                    "%s %s vs %s" % (k, bx[k], per_mode[mode][k]) for k in bad)))
    check("[%s] within each mode, board/score/tech/turn boxes never move when the badge text changes"
          % scheme, stable, "; ".join(detail[:2]))
    # the badge is the only thing that changes size across modes; everything else
    # below the header must be identical for a given mode
    same_modes = all(same_box(per_mode["computer"]["board"], per_mode[m]["board"]) for m in per_mode)
    check("[%s] the board sits at the same place in every mode" % scheme, same_modes,
          "; ".join("%s=%s" % (m, per_mode[m]["board"]) for m in per_mode))

    # ---- B3 reload resumes and the badge is right ----
    page.evaluate("() => { nav('settings'); }"); page.wait_for_timeout(100)
    page.click('.diffbtn[data-diff="advanced"]'); page.wait_for_timeout(150)
    page.evaluate("() => nav('game')"); page.wait_for_timeout(200)
    page.reload(); page.wait_for_timeout(700)
    b3 = badge(page)
    on_game = page.evaluate("() => !document.getElementById('screen-game').classList.contains('hidden')")
    check("[%s] reload resumes the saved game with the badge intact" % scheme,
          on_game and b3["text"] == "vs Computer \u00b7 Advanced", "game=%s %s" % (on_game, b3))

    # ---- B6 contrast from rendered pixels ----
    page.wait_for_timeout(100)
    shot = Image.open(io.BytesIO(page.screenshot())).convert("RGB")
    S = 2
    arr = np.array(shot)
    bx = badge(page)["box"]

    def px(x, y):
        return tuple(int(v) for v in arr[int(y * S), int(x * S)][:3])

    # plate: a column inside the left padding, clear of the glyphs
    plate = modal([px(bx[0] + 4, y) for y in np.arange(bx[1] + 3, bx[1] + bx[3] - 3, 0.5)])
    # ink: darkest/lightest pixels on the text midline, modal of the extreme half
    mid = bx[1] + bx[3] * 0.5
    line = [px(x, mid) for x in np.arange(bx[0] + 10, bx[0] + bx[2] - 10, 0.2)]
    pl = srgb_lum(plate)
    far = sorted(line, key=lambda c: -abs(srgb_lum(c) - pl))[:max(3, len(line) // 4)]
    ink = modal(far)
    r = contrast(ink, plate)
    print("   pixels plate=%s ink=%s  (CSS color=%s bg=%s)" % (plate, ink, bx and badge(page)["color"], badge(page)["bg"]))
    check("[%s] badge ink on plate clears 4.5:1 (%.2f:1)" % (scheme, r), r >= 4.5, "%.2f" % r)
    print("   CONTRAST_%s badge_ink/plate=%.2f" % (scheme.upper(), r))

    # also contrast against the page background behind the badge (the shell)
    shell = modal([px(x, bx[1] - 6) for x in np.arange(bx[0] + 2, bx[0] + bx[2] - 2, 1.0)])
    rs = contrast(ink, shell)
    print("   CONTRAST_%s badge_ink/shell=%.2f plate/shell=%.2f" % (scheme.upper(), rs, contrast(plate, shell)))
    check("[%s] badge ink also clears 4.5:1 against the shell behind it (%.2f:1)" % (scheme, rs), rs >= 4.5, "%.2f" % rs)

    # badge sits inside the viewport, not clipped by the header
    check("[%s] badge box is inside the viewport and has a real height" % scheme,
          bx[0] >= 0 and bx[0] + bx[2] <= 390 and bx[3] > 10, str(bx))

    # ---- B4 share code opens as vs Friend ----
    code = page.evaluate("() => encodeState()")
    ctx2 = browser.new_context(color_scheme=scheme, device_scale_factor=2,
                               viewport={"width": 390, "height": 900})
    p2 = ctx2.new_page()
    e2 = []
    p2.on("pageerror", lambda e: e2.append(str(e)))
    p2.goto(URL + "?code=" + code + "#/game")
    p2.wait_for_timeout(700)
    b4 = badge(p2)
    on_game2 = p2.evaluate("() => !document.getElementById('screen-game').classList.contains('hidden')")
    check("[%s] a share code opens on the board badged 'vs Friend'" % scheme,
          on_game2 and b4["text"] == "vs Friend" and b4["mode"] == "friend", "game=%s %s" % (on_game2, b4))
    ctx2.close()

    # ---- screenshots for the record ----
    page.evaluate("() => nav('game')"); page.wait_for_timeout(400)
    page.screenshot(path="%s/computer-advanced-%s.png" % (OUT, scheme), full_page=False)
    page.evaluate("() => nav('settings')"); page.wait_for_timeout(200)
    page.click('.diffbtn[data-diff="noob"]'); page.wait_for_timeout(150)
    page.evaluate("() => nav('game')"); page.wait_for_timeout(300)
    b5 = badge(page)
    page.screenshot(path="%s/computer-noob-%s.png" % (OUT, scheme), full_page=False)
    check("[%s] Noob screenshot was taken with the Noob badge on screen" % scheme,
          b5["text"] == "vs Computer \u00b7 Noob", str(b5))

    # friend mode shot
    start_game(page, "friend")
    page.screenshot(path="%s/friend-%s.png" % (OUT, scheme), full_page=False)

    # ---- B8 console ----
    check("[%s] no console or page errors across the run" % scheme, not errs, "; ".join(errs[:3]))
    ctx.close(); browser.close()


def responsive_run(pw):
    print("\n== responsive sweep")
    browser = pw.chromium.launch()
    for width in (320, 390, 480):
        for scheme in ("light", "dark"):
            ctx = browser.new_context(color_scheme=scheme, device_scale_factor=2,
                                      viewport={"width": width, "height": 900})
            page = ctx.new_page()
            errs = []
            page.on("pageerror", lambda e: errs.append(str(e)))
            page.goto(URL); page.wait_for_timeout(400)
            start_game(page, "computer")
            bx = page.evaluate(BOXES)
            sw, iw, sh, ih = bx["overflow"]
            check("%dpx/%s no horizontal overflow (scrollWidth %s <= %s)" % (width, scheme, sw, iw),
                  sw <= iw, str(bx["overflow"]))
            check("%dpx/%s badge is fully inside the viewport" % (width, scheme),
                  bx["badge"][0] >= 0 and bx["badge"][0] + bx["badge"][2] <= iw + 0.01,
                  str(bx["badge"]))
            check("%dpx/%s board frame fits the viewport" % (width, scheme),
                  bx["board"][0] >= 0 and bx["board"][0] + bx["board"][2] <= iw + 0.01,
                  str(bx["board"]))
            # tighten the difficulty and confirm nothing below the badge moves
            page.evaluate("() => nav('settings')"); page.wait_for_timeout(120)
            page.click('.diffbtn[data-diff="advanced"]'); page.wait_for_timeout(150)
            page.evaluate("() => nav('game')"); page.wait_for_timeout(250)
            bx2 = page.evaluate(BOXES)
            check("%dpx/%s board box unchanged when the badge text grows" % (width, scheme),
                  same_box(bx["board"], bx2["board"]) and same_box(bx["tech"], bx2["tech"]),
                  "%s -> %s" % (bx["board"], bx2["board"]))
            if width == 320:
                page.screenshot(path="%s/narrow-320-%s.png" % (OUT, scheme), full_page=True)
            ctx.close()
    browser.close()


def base_compare(pw):
    if not BASE:
        return
    print("\n== vs base 0323 (declared, not a pass/fail criterion)")
    browser = pw.chromium.launch()
    rows = {}
    for label, url in (("0323", BASE), ("0325", URL)):
        ctx = browser.new_context(color_scheme="light", device_scale_factor=2,
                                  viewport={"width": 390, "height": 900})
        page = ctx.new_page()
        page.goto(url); page.wait_for_timeout(400)
        start_game(page, "computer")
        rows[label] = page.evaluate(BOXES)
        ctx.close()
    b0, b1 = rows["0323"], rows["0325"]
    print("   board-frame top: 0323=%.1f  0325=%.1f  delta=%.1f px"
          % (b0["board"][1], b1["board"][1], b1["board"][1] - b0["board"][1]))
    print("   score top:       0323=%.1f  0325=%.1f" % (b0["score"][1], b1["score"][1]))
    print("   badge box 0325:  %s" % b1["badge"])
    print("   page height:     0323=%s  0325=%s" % (b0["overflow"][2], b1["overflow"][2]))
    browser.close()


def main():
    with sync_playwright() as pw:
        for scheme in ("light", "dark"):
            scheme_run(pw, scheme)
        responsive_run(pw)
        base_compare(pw)
    print("\n%d checks failed" % len(fails))
    if fails:
        for f in fails:
            print("  FAIL " + f)
        sys.exit(1)
    print("ALL PASS")


if __name__ == "__main__":
    main()

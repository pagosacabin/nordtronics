#!/usr/bin/env python3
"""0313 contrast harness: measure every text box against the background actually
behind it, in a given colour scheme.

Method (the 0310 harness): screenshot the frame, then screenshot the same frame
with every glyph transparent; for each text box sample the median background pixel
inside that box from the transparent-glyph frame and compute the WCAG contrast
ratio against the element's computed colour (alpha-composited over that
background).

Usage: /usr/bin/python3 measure.py <index.html> <outdir> <light|dark>
"""
import json
import os
import sys
from statistics import median

import numpy as np
from PIL import Image
from playwright.sync_api import sync_playwright

PATH = os.path.abspath(sys.argv[1])
OUT = sys.argv[2]
SCHEME = sys.argv[3]
MODE = sys.argv[4] if len(sys.argv) > 4 else "extended"   # compat = the 0310 selector set + alpha ignored
os.makedirs(OUT, exist_ok=True)

MIDGAME = """() => {
  S = newState(fixedLayout(V11_SHAPE));
  S.turn = 'nord'; S.ply = 9; S.winner = null; S.log = [];
  S.techs = { nord: ['logistics'], ember: [] };
  S.researchedPly = { nord: 0, ember: 0 };
  S.fog = null;
  Object.keys(S.tiles).forEach(function (id) {
    S.tiles[id] = { id: id, terrain: 'plains', name: '', owner: null, armies: 0, immobile: 0,
                    acquiredPly: 0, capitalSide: null, militia: 0, treasure: null,
                    camp: false, barbarians: 0 };
  });
  Object.keys(HILLS).forEach(function (id) { if (S.tiles[id]) S.tiles[id].terrain = 'hills'; });
  Object.keys(TOWNS).forEach(function (id) {
    if (!S.tiles[id]) return;
    S.tiles[id].terrain = 'town'; S.tiles[id].name = TOWNS[id].name;
    S.tiles[id].owner = 'neutral'; S.tiles[id].militia = TOWNS[id].militia;
  });
  S.tiles['B2'].terrain = 'capital'; S.tiles['B2'].capitalSide = 'nord'; S.tiles['B2'].owner = 'nord';
  S.tiles['B2'].name = 'Frosthold'; S.tiles['B2'].armies = 3; S.tiles['B2'].immobile = 1;
  S.tiles['F6'].terrain = 'capital'; S.tiles['F6'].capitalSide = 'ember'; S.tiles['F6'].owner = 'ember';
  S.tiles['F6'].name = 'Emberhold'; S.tiles['F6'].armies = 2;
  S.tiles['E2'].owner = 'nord'; S.tiles['E2'].armies = 4;
  S.tiles['C5'].owner = 'ember'; S.tiles['C5'].armies = 3;
  S.tiles['D4'].treasure = { kind: 'gold' };
  S.tiles['G1'].barbarians = 2; S.tiles['G1'].camp = true;
  S.tiles['A6'].barbarians = 2; S.tiles['A6'].camp = true;
  S.tiles['C3'].barbarians = 1;
  ui.mode = 'computer'; ui.sel = 'E2'; ui.pendingAttack = null; ui.assault = null;
  ui.locked = false; ui.busy = false; ui.newGameArmed = false; ui.moveCount = 1;
  showScreen('game');
  render();
  return {screen: location.hash, tiles: document.querySelectorAll('#board [data-tile]').length};
}"""

HUD = """() => {
  S = newState(fixedLayout(V11_SHAPE));
  S.turn = 'nord'; S.ply = 1; S.winner = null; S.log = [];
  S.techs = { nord: [], ember: [] };
  S.researchedPly = { nord: 0, ember: 0 };
  S.fog = null;
  S.gold = { nord: 10, ember: 10 };
  ui.mode = 'computer'; ui.sel = null; ui.pendingAttack = null; ui.assault = null;
  ui.locked = false; ui.busy = false; ui.newGameArmed = false; ui.moveCount = 0;
  showScreen('game');
  render();
  return {screen: location.hash, tiles: document.querySelectorAll('#board [data-tile]').length,
          techbtn: document.querySelectorAll('.techbtn').length,
          techs: (document.getElementById('techBar')||{}).textContent};
}"""

FALL = """(winner) => {
  S = newState(fixedLayout(V11_SHAPE));
  S.turn = winner; S.ply = 12; S.log = [];
  S.techs = { nord: [], ember: [] };
  S.researchedPly = { nord: 0, ember: 0 };
  var loser = winner === 'nord' ? 'ember' : 'nord';
  S.winner = winner; ui.fallKey = null;
  showScreen('game');
  S.tiles[winner === 'nord' ? 'B2' : 'F6'].owner = winner;
  S.tiles[winner === 'nord' ? 'F6' : 'B2'].owner = winner;
  announceFall();
  return {title: document.getElementById('fallTitle').textContent,
          overlay: document.getElementById('fallOverlay').className,
          capital: document.getElementById('fallOverlay').getAttribute('data-capital')};
}"""

# Text-bearing leaves inside the surfaces that carry text.
BOXES = """() => {
  const sels = ['.splash-ui *', '.side *', '.techbar *', '.turnbox *',
                '.board-frame .tile .tname', '.board-frame .tile .coord',
                '.board-frame .legend *', '.fallcard *', '.fall *', '.banner *',
                '#logbox *', '.log *'];
  const set = new Set();
  sels.forEach(s => document.querySelectorAll(s).forEach(e => set.add(e)));
  const out = [];
  for (const el of set) {
    const txt = (el.textContent || '').trim();
    if (!txt || el.children.length) continue;
    const r = el.getBoundingClientRect();
    if (r.width < 4 || r.height < 4) continue;
    if (r.bottom < 0 || r.top > innerHeight || r.right < 0 || r.left > innerWidth) continue;
    const st = getComputedStyle(el);
    if (st.visibility === 'hidden' || st.display === 'none' || parseFloat(st.opacity) < 0.2) continue;
    out.push({text: txt.slice(0, 30), x: r.x, y: r.y, w: r.width, h: r.height,
              color: st.color, size: st.fontSize,
              cls: (el.className || '') + ' @ ' + (el.parentElement ? el.parentElement.className : ''),
              screen: (el.closest('.screen') || {}).id || ''});
  }
  return out;
}"""


BOXES_COMPAT = """() => {
  const out = [];
  const els = Array.from(document.querySelectorAll(
    '.splash-ui *, .board-frame .tile .tname, .board-frame .tile .coord, .side *, .fallcard *'));
  const seen = new Set();
  for (const el of els) {
    const txt = (el.textContent || '').trim();
    if (!txt || el.children.length) continue;
    const r = el.getBoundingClientRect();
    if (r.width < 4 || r.height < 4) continue;
    const st = getComputedStyle(el);
    const key = [txt, Math.round(r.x), Math.round(r.y), st.color].join('|');
    if (seen.has(key)) continue;
    seen.add(key);
    out.push({text: txt.slice(0, 30), x: r.x, y: r.y, w: r.width, h: r.height,
              color: st.color, size: st.fontSize,
              cls: (el.className || '') + ' @ ' + (el.parentElement ? el.parentElement.className : ''),
              screen: (el.closest('.screen') || {}).id || ''});
  }
  return out;
}"""


def parse_color(s):
    s = s.strip()
    if s.startswith('rgb'):
        nums = s[s.find('(') + 1:s.rfind(')')].replace('/', ',').split(',')
        v = [float(n) for n in nums if n.strip() != '']
        r, g, b = v[0], v[1], v[2]
        a = v[3] if len(v) > 3 else 1.0
        return r, g, b, a
    if s == 'transparent':
        return 0, 0, 0, 0.0
    raise ValueError(s)


def lum(rgb):
    def f(c):
        c = c / 255.0
        return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
    r, g, b = rgb
    return 0.2126 * f(r) + 0.7152 * f(g) + 0.0722 * f(b)


def ratio(a, b):
    la, lb = lum(a), lum(b)
    hi, lo = max(la, lb), min(la, lb)
    return (hi + 0.05) / (lo + 0.05)


def run(pw, name, js=None, arg=None, wait=600):
    b = pw.chromium.launch(channel="chrome", args=["--no-sandbox", "--force-color-profile=srgb"])
    ctx = b.new_context(viewport={"width": 390, "height": 844}, device_scale_factor=2,
                        color_scheme=SCHEME)
    page = ctx.new_page()
    errors = []
    page.on("pageerror", lambda e: errors.append(str(e)))
    page.goto("file://" + PATH, wait_until="load")
    page.wait_for_timeout(500)
    res = None
    if js:
        res = page.evaluate(js, arg) if arg is not None else page.evaluate(js)
        page.wait_for_timeout(wait)
    boxes = page.evaluate(BOXES_COMPAT if MODE == "compat" else BOXES)
    shot = f"{OUT}/{SCHEME}-{name}"
    page.screenshot(path=shot + ".png")
    page.add_style_tag(content="* { color: transparent !important; text-shadow: none !important; }")
    page.wait_for_timeout(150)
    page.screenshot(path=shot + "-bg.png")
    sw = page.evaluate("() => [document.documentElement.scrollWidth, innerWidth]")
    b.close()

    bg = np.asarray(Image.open(shot + "-bg.png").convert("RGB")).astype(float)
    rows = []
    for bx in boxes:
        x0 = max(0, int(round(bx["x"] * 2)))
        y0 = max(0, int(round(bx["y"] * 2)))
        x1 = min(bg.shape[1], int(round((bx["x"] + bx["w"]) * 2)))
        y1 = min(bg.shape[0], int(round((bx["y"] + bx["h"]) * 2)))
        if x1 <= x0 or y1 <= y0:
            continue
        patch = bg[y0:y1, x0:x1].reshape(-1, 3)
        med = tuple(median(patch[:, i]) for i in range(3))
        ch, a = parse_color(bx["color"])[:3], parse_color(bx["color"])[3]
        if MODE == "compat":
            a = 1.0
        fg = tuple(ch[i] * a + med[i] * (1 - a) for i in range(3))
        cr = ratio(fg, med)
        if cr < 2.0:
            print("DBG", bx["text"], bx["color"], med, fg, cr, file=sys.stderr)
        rows.append(dict(text=bx["text"], cr=round(cr, 2), color=bx["color"],
                        bg=[round(c) for c in med], cls=bx["cls"], size=bx["size"],
                        screen=bx["screen"], y=round(bx["y"]), x=round(bx["x"]),
                        w=round(bx["w"]), h=round(bx["h"])))
    rows.sort(key=lambda r: r["cr"])
    below = [r for r in rows if r["cr"] < 3.0]
    return dict(screen=name, scheme=SCHEME, mode=MODE, boxes=len(rows),
                min=rows[0]["cr"] if rows else None, below3=len(below),
                scroll=sw, errors=errors, res=res, worst=rows[:12], all_below=below, rows=rows)


with sync_playwright() as pw:
    out = []
    out.append(run(pw, "splash"))
    out.append(run(pw, "hud", HUD))
    out.append(run(pw, "board", MIDGAME))
    out.append(run(pw, "fall-emberhold", FALL, "ember"))
    out.append(run(pw, "fall-frosthold", FALL, "nord"))
    print(json.dumps(out, indent=1))

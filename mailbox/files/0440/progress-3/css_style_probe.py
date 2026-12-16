#!/usr/bin/env python3
"""0440 progress 3 CSS-split probe: prove the split changes no computed style.

Seeds Math.random, walks a set of page states (intro, play, docs, settings, game
flat, game drama, game with a selected tile + open sheet), and for every element
dumps the full computed style. Emits a per-state JSON of {element_key: stylehash}
plus the styles themselves for a diff.

Usage: css_style_probe.py <base_url> <after_url> <out_prefix>
"""
import hashlib
import json
import sys

from playwright.sync_api import sync_playwright

SEED_PRE = """
(function () { var s = 20261215;
  Math.random = function () { s = (s * 1103515245 + 12345) % 2147483648; return s / 2147483648; };
})();
"""

DUMP = """(state) => {
  const out = {};
  const els = document.querySelectorAll('*');
  const seen = {};
  for (const el of els) {
    const key = el.tagName + (el.id ? '#' + el.id : '') + (el.className && typeof el.className === 'string' ? '.' + el.className.trim().replace(/\\s+/g, '.') : '');
    seen[key] = (seen[key] || 0) + 1;
    const k = key + ':' + seen[key];
    const cs = getComputedStyle(el);
    let parts = [];
    for (let i = 0; i < cs.length; i++) {
      const p = cs[i];
      parts.push(p + '=' + cs.getPropertyValue(p));
    }
    out[k] = parts.sort().join(';');
  }
  return out;
}"""

STATES = [
    ("intro", "() => { location.hash = '#/intro'; render(); }"),
    ("play", "() => { location.hash = '#/play'; render(); }"),
    ("docs", "() => { location.hash = '#/docs'; render(); }"),
    ("settings", "() => { location.hash = '#/settings'; render(); }"),
    ("game-flat", """() => {
        ui.started = true; ui.mode = 'computer'; ui.localSide = 'nord';
        ui.sel = null; ui.assault = null; ui.moveCount = 0; setDrama(false);
        location.hash = '#/game'; render();
      }"""),
    ("game-drama", """() => {
        ui.started = true; ui.mode = 'computer'; ui.localSide = 'nord';
        ui.sel = null; ui.assault = null; ui.moveCount = 0; setDrama(true);
        location.hash = '#/game'; render();
      }"""),
    ("game-sheet", """() => {
        ui.started = true; ui.mode = 'computer'; ui.localSide = 'nord';
        setDrama(true);
        const caps = {}; Object.keys(S.tiles).forEach(function (id) { var t = S.tiles[id]; if (t.terrain === 'capital') caps[t.capitalSide] = id; });
        S.tiles[caps.nord].owner = 'nord'; S.tiles[caps.nord].armies = 12;
        S.fog = { nord: Object.keys(S.tiles), ember: [caps.nord, caps.ember] };
        ui.sel = caps.nord;
        location.hash = '#/game'; render();
        if (typeof openSheet === 'function') openSheet('sel');
      }"""),
]


def grab(url):
    res = {}
    with sync_playwright() as pw:
        b = pw.chromium.launch()
        pg = b.new_page(viewport={"width": 390, "height": 844}, device_scale_factor=2)
        pg.add_init_script(SEED_PRE)
        pg.goto(url, wait_until="domcontentloaded", timeout=120000)
        pg.wait_for_function("() => typeof render === 'function'", timeout=60000)
        for name, js in STATES:
            try:
                pg.evaluate(js)
            except Exception as exc:  # noqa
                print("STATE-ERR", name, exc, file=sys.stderr)
            pg.wait_for_timeout(250)
            pg.evaluate("() => document.getAnimations().forEach(a => { try { a.pause(); a.currentTime = 0; } catch (e) {} })")
            pg.wait_for_timeout(120)
            res[name] = pg.evaluate(DUMP, name)
        b.close()
    return res


def main():
    base_url, after_url, prefix = sys.argv[1], sys.argv[2], sys.argv[3]
    base, after = grab(base_url), grab(after_url)
    for m in (base, after):
        for st in m:
            for k, v in list(m[st].items()):
                m[st][k] = v.replace("127.0.0.1:8991", "HOST").replace("127.0.0.1:8992", "HOST")
    report = []
    for state in base:
        bmap, amap = base[state], after.get(state, {})
        diffs = []
        for k in sorted(set(bmap) | set(amap)):
            if bmap.get(k) != amap.get(k):
                bv, av = bmap.get(k, ""), amap.get(k, "")
                bp, ap = dict(x.split("=", 1) for x in bv.split(";") if "=" in x), \
                         dict(x.split("=", 1) for x in av.split(";") if "=" in x)
                changed = [f"{p}: {bp.get(p)} -> {ap.get(p)}" for p in sorted(set(bp) | set(ap)) if bp.get(p) != ap.get(p)]
                diffs.append({"key": k, "changed": changed[:40]})
        report.append({"state": state, "elements": len(bmap), "differing": len(diffs), "diffs": diffs[:20]})
    json.dump(report, open(prefix + ".json", "w"), indent=1)
    for r in report:
        print("%-12s elements=%d differing=%d" % (r["state"], r["elements"], r["differing"]))
        for d in r["diffs"][:5]:
            print("   ", d["key"], d["changed"][:4])


if __name__ == "__main__":
    main()

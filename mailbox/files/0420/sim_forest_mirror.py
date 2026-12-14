
import json, sys, time
from playwright.sync_api import sync_playwright

PRELUDE = r"""
window.__seed = 1;
Math.random = function () { window.__seed = (window.__seed * 1103515245 + 12345) % 2147483648; return window.__seed / 2147483648; };
window.__setSeed = function (s) { window.__seed = s; };
"""

MIRROR = PRELUDE + r"""
window.__forestMirror = function (n, level, forestOff, sizeKey, fogOn) {
  var out = { nord: 0, ember: 0, none: 0, plies: [], byArch: {} };
  for (var g = 0; g < n; g++) {
    var seed = 7000 + g * 97;
    window.__setSeed(seed);
    S = newState(randomLayout(BOARD_SIZES[sizeKey]));
    S.winner = null; S.fogOn = !!fogOn;
    if (!fogOn) { S.fog = null; S.fogSnap = null; }
    if (forestOff) {
      Object.keys(S.tiles).forEach(function (id) {
        if (S.tiles[id].terrain === 'forest') S.tiles[id].terrain = 'plains';
      });
    }
    var arch = ARCH_ORDER[g % ARCH_ORDER.length];
    var plies = 0;
    while (!S.winner && plies < 120) {
      aiTakeTurn(S.turn, level, arch);
      plies++;
      if (!S.winner) endPly();
    }
    var w = S.winner || 'none';
    out[w]++;
    out.plies.push(plies);
    var a = out.byArch[arch] = out.byArch[arch] || { nord: 0, ember: 0, none: 0 };
    a[w]++;
  }
  return out;
};
"""

with sync_playwright() as pw:
    br = pw.chromium.launch()
    pg = br.new_page()
    pg.goto("file:///home/astroboy/.hermes/profiles/cronrunner/cache/scratch/0420/0404-fixed.html", wait_until="load", timeout=120000)
    pg.wait_for_function("() => typeof newState === 'function' && typeof aiTakeTurn === 'function'", timeout=30000)
    pg.evaluate(MIRROR)
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 100
    res = {}
    for size in ["7x7", "8x8"]:
        for level in ["normal", "advanced"]:
            for fogOn in [False, True]:
                for forestOff in [False, True]:
                    t0=time.time()
                    r = pg.evaluate("([n,lv,fo,sz,fg]) => window.__forestMirror(n,lv,fo,sz,fg)", [N, level, forestOff, size, fogOn])
                    key = f"{size}|{level}|{'fog' if fogOn else 'nofog'}|{'forest-off' if forestOff else 'forest-on'}"
                    res[key] = {k: (v if k!='plies' else None) for k,v in r.items()}
                    res[key]['meanPlies'] = round(sum(r['plies'])/len(r['plies']),1)
                    print(key, 'nord', r['nord'], 'ember', r['ember'], 'none', r['none'], 'meanPlies', res[key]['meanPlies'], '%.1fs'%(time.time()-t0), flush=True)
    br.close()
json.dump(res, open('/home/astroboy/.hermes/profiles/cronrunner/cache/scratch/0420/forest-mirror.json','w'), indent=1)

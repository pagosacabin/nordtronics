#!/usr/bin/env python3
"""0362 tuning harness -- ablation sweep for the new Advanced policy.

Plays the mirror (new vs old Advanced) under different feature/gate settings and
prints the pooled win rate, so tuning is measurement rather than guesswork.
Nothing here ships; proof_0362.py is the deliverable harness.

Usage: /usr/bin/python3 ablate_0362.py [new_dir] [--games N]
"""
import json
import sys
import threading
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer

from playwright.sync_api import sync_playwright

new_dir = sys.argv[1] if len(sys.argv) > 1 else "/home/astroboy/wt/0362/pocket-conquest-page"
PER = 10
if "--games" in sys.argv:
    PER = int(sys.argv[sys.argv.index("--games") + 1])

MIRROR = open("/dev/stdin").read() if False else r"""
window.__seed = 1;
Math.random = function () { window.__seed = (window.__seed * 1103515245 + 12345) % 2147483648; return window.__seed / 2147483648; };
window.__setSeed = function (s) { window.__seed = s; };
window.__arch = ["conqueror", "explorer", "economist", "balanced"];
window.__mirror = function (perArch, fog, feat) {
  var out = [];
  for (var ai = 0; ai < window.__arch.length; ai++) {
    var arch = window.__arch[ai];
    for (var g = 0; g < perArch; g++) {
      var seed = 5000 + ai * 100000 + g * 137;
      var newSide = g % 2 === 0 ? "nord" : "ember";
      window.__setSeed(seed);
      S = newState(randomLayout(V11_SHAPE));
      S.winner = null; S.arch = arch; S.fogOn = fog;
      if (!fog) { S.fog = null; S.fogSnap = null; }
      ADV_HARD_OFF = {}; ADV_HARD_OFF[newSide === "nord" ? "ember" : "nord"] = true;
      ADV_FEAT = { defend: true, mass: true, townAll: true, gateScale: 1.0, townFloor: 0, splitCap: 2, splitEnd: 12, revealMul: 1.0, splitMinAdd: 0 };
      for (var k in (feat || {})) ADV_FEAT[k] = feat[k];
      var plies = 0;
      while (!S.winner && plies < 80) {
        aiTakeTurn(S.turn, "advanced", arch);
        plies++;
        if (!S.winner) endPly();
      }
      ADV_HARD_OFF = {};
      out.push({ arch: arch, seed: seed, newSide: newSide, winner: S.winner, plies: plies });
    }
  }
  return out;
};
"""


def serve(path):
    class H(SimpleHTTPRequestHandler):
        def __init__(self, *a, **k):
            super().__init__(*a, directory=path, **k)

        def log_message(self, *a):
            pass

    srv = ThreadingHTTPServer(("127.0.0.1", 0), H)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return srv, "http://127.0.0.1:%d/index.html" % srv.server_address[1]


def main():
    srv, url = serve(new_dir)
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page()
        errs = []
        pg.on("pageerror", lambda e: errs.append(str(e)))
        pg.goto(url, wait_until="load")
        pg.evaluate(MIRROR)

        def mirror(per, fog, feat):
            rows = pg.evaluate("(a) => window.__mirror(a[0], a[1], a[2])", [per, fog, feat])
            w = sum(1 for r in rows if r["winner"] == r["newSide"])
            l = sum(1 for r in rows if r["winner"] and r["winner"] != r["newSide"])
            per_arch = {}
            for arch in ["conqueror", "explorer", "economist", "balanced"]:
                rs = [r for r in rows if r["arch"] == arch]
                per_arch[arch] = 100.0 * sum(1 for r in rs if r["winner"] == r["newSide"]) / max(1, len(rs))
            return 100.0 * w / max(1, w + l), per_arch, len(rows) - w - l

        cases = [
            ("base g.55", {"mass": False, "defend": False, "gateScale": 0.55 / 0.70}),
            ("base g.45", {"mass": False, "defend": False, "gateScale": 0.45 / 0.70}),
            ("base g.50", {"mass": False, "defend": False, "gateScale": 0.50 / 0.70}),
            ("base g.62", {"mass": False, "defend": False, "gateScale": 0.62 / 0.70}),
            ("base g.55 +defend", {"mass": False, "gateScale": 0.55 / 0.70}),
            ("base g.55 +mass", {"defend": False, "gateScale": 0.55 / 0.70}),
            ("base g.55 +both", {"gateScale": 0.55 / 0.70}),
            ("base g.55 splitEnd99", {"mass": False, "defend": False, "gateScale": 0.55 / 0.70, "splitEnd": 99}),
            ("base g.55 rev2", {"mass": False, "defend": False, "gateScale": 0.55 / 0.70, "revealMul": 2.0}),
            ("base g.55 +defend splitEnd99", {"mass": False, "gateScale": 0.55 / 0.70, "splitEnd": 99}),
        ]
        for fog in (True, False):
            print("== fog %s (per archetype=%d)" % ("on" if fog else "off", PER), flush=True)
            for name, feat in cases:
                wr, pa, d = mirror(PER, fog, feat)
                print("   %-26s pooled %5.1f%%  draws %d  %s"
                      % (name, wr, d, " ".join("%s %.0f" % (k[:4], v) for k, v in pa.items())), flush=True)
        if errs:
            print("PAGE ERRORS", errs[:5])


if __name__ == "__main__":
    main()

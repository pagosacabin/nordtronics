#!/usr/bin/env python3
"""0362 tuning search -- random search over the Advanced policy's weights.

Scores a candidate by its pooled win rate in the mirror (new vs old Advanced)
on a seed block that the proof harness does not use, so the search cannot
overfit the numbers that will be staged. Prints a leaderboard.

Usage: /usr/bin/python3 search_0362.py [--cands N] [--games N] [--seed0 S]
"""
import json
import random
import sys
import threading
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer

from playwright.sync_api import sync_playwright

DIR = "/home/astroboy/wt/0362/pocket-conquest-page"
CANDS = 40
PER = 8
SEED0 = 20000
if "--cands" in sys.argv:
    CANDS = int(sys.argv[sys.argv.index("--cands") + 1])
if "--games" in sys.argv:
    PER = int(sys.argv[sys.argv.index("--games") + 1])
if "--seed0" in sys.argv:
    SEED0 = int(sys.argv[sys.argv.index("--seed0") + 1])

JS = r"""
window.__seed = 1;
Math.random = function () { window.__seed = (window.__seed * 1103515245 + 12345) % 2147483648; return window.__seed / 2147483648; };
window.__arch = ["conqueror", "explorer", "economist", "balanced"];
// cand: {gate, funnel, reveal, townFloor, splitCap, splitEnd, splitMinAdd, defend}
window.__benchLegacyGate = function (perArch, fog, seed0, cand) {
  var out = { w: 0, l: 0, d: 0, per: {} };
  for (var ai = 0; ai < window.__arch.length; ai++) {
    var arch = window.__arch[ai];
    for (var g = 0; g < perArch; g++) {
      var seed = seed0 + ai * 100000 + g * 97;
      var newSide = g % 2 === 0 ? "nord" : "ember";
      window.__seed = seed;
      S = newState(randomLayout(V11_SHAPE));
      S.winner = null; S.arch = arch; S.fogOn = fog;
      if (!fog) { S.fog = null; S.fogSnap = null; }
      // BOTH sides run the legacy Advanced policy; the new seat carries the EV gate.
      ADV_HARD_OFF = { nord: true, ember: true };
      window.__gateSides = {}; window.__gateSides[newSide] = true;
      ADV_FEAT = { gate: cand.gate, minRatio: cand.minRatio || 0 };
      var plies = 0;
      while (!S.winner && plies < 80) {
        aiTakeTurn(S.turn, "advanced", arch); plies++;
        if (!S.winner) endPly();
      }
      ADV_HARD_OFF = {}; window.__gateSides = null;
      var r = { w: 0, l: 0, d: 1 };
      if (S.winner === newSide) r = { w: 1, l: 0, d: 0 };
      else if (S.winner) r = { w: 0, l: 1, d: 0 };
      out.w += r.w; out.l += r.l; out.d += r.d;
      var pp = out.per[arch] || (out.per[arch] = { w: 0, l: 0, d: 0 });
      pp.w += r.w; pp.l += r.l; pp.d += r.d;
    }
  }
  return out;
};
window.__bench = function (perArch, fog, seed0, cand) {
  var out = { w: 0, l: 0, d: 0, per: {} };
  for (var ai = 0; ai < window.__arch.length; ai++) {
    var arch = window.__arch[ai];
    for (var g = 0; g < perArch; g++) {
      var seed = seed0 + ai * 100000 + g * 97;
      var newSide = g % 2 === 0 ? "nord" : "ember";
      window.__seed = seed;
      S = newState(randomLayout(V11_SHAPE));
      S.winner = null; S.arch = arch; S.fogOn = fog;
      if (!fog) { S.fog = null; S.fogSnap = null; }
      ADV_HARD_OFF = {}; ADV_HARD_OFF[newSide === "nord" ? "ember" : "nord"] = true;
      ADV_FEAT = { defend: false, mass: false, townAll: true, gateScale: 1.0,
                   townFloor: 0, splitCap: 2, splitEnd: 12, revealMul: 1.0, splitMinAdd: 0 };
      for (var ck in cand) ADV_FEAT[ck] = cand[ck];
      ADV_TUNE = { funnel: cand.funnel || 1, reveal: cand.reveal || 1, town: cand.town === undefined ? 1 : cand.town };
      var plies = 0;
      while (!S.winner && plies < 80) {
        aiTakeTurn(S.turn, "advanced", arch); plies++;
        if (!S.winner) endPly();
      }
      ADV_HARD_OFF = {}; ADV_TUNE = {};
      var r = { w: 0, l: 0, d: 1 };
      if (S.winner === newSide) r = { w: 1, l: 0, d: 0 };
      else if (S.winner) r = { w: 0, l: 1, d: 0 };
      out.w += r.w; out.l += r.l; out.d += r.d;
      var p = out.per[arch] || (out.per[arch] = { w: 0, l: 0, d: 0 });
      p.w += r.w; p.l += r.l; p.d += r.d;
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


def sample(rng):
    return {
        "gate": round(rng.choice([0.42, 0.45, 0.48, 0.50, 0.52, 0.55, 0.58, 0.62]), 3),
        "funnel": rng.choice([0.8, 0.9, 1.0, 1.1, 1.25]),
        "reveal": rng.choice([1.0, 1.25, 1.5, 1.75, 2.0]),
        "townFloor": rng.choice([0, 6, 8, 10]),
        "splitCap": rng.choice([2, 3]),
        "splitEnd": rng.choice([12, 20, 99]),
        "splitMinAdd": rng.choice([-1, 0]),
        "defend": rng.choice([False, False, True]),
    }


def main():
    srv, url = serve(DIR)
    rng = random.Random(362)
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page()
        errs = []
        pg.on("pageerror", lambda e: errs.append(str(e)))
        pg.goto(url, wait_until="load")
        pg.evaluate(JS)

        def score(cand, fog=True, per=PER, seed0=SEED0):
            r = pg.evaluate("(a) => window.__bench(a[0], a[1], a[2], a[3])", [per, fog, seed0, cand])
            return 100.0 * r["w"] / max(1, r["w"] + r["l"]), r

        results = []
        for i in range(CANDS):
            c = sample(rng)
            wr, r = score(c)
            results.append((wr, c, r))
            print("  %2d  %5.1f%%  %s" % (i, wr, json.dumps(c)), flush=True)
        results.sort(key=lambda x: -x[0])
        print("\nTOP 5 on block A (fog on, %d games each):" % (PER * 4))
        for wr, c, r in results[:5]:
            print("  %5.1f%%  %s" % (wr, json.dumps(c)))
        print("\nValidating top 3 on block B (fog on) and block C (fog off), 400 games each:")
        for wr0, c, _ in results[:3]:
            wrB, rB = score(c, True, 25, 60000)
            wrC, rC = score(c, False, 25, 90000)
            print("  A %5.1f%%  B %5.1f%%  C %5.1f%%  %s" % (wr0, wrB, wrC, json.dumps(c)))
            print("      per-arch B: %s" % json.dumps(rB["per"]))
        if errs:
            print("PAGE ERRORS", errs[:3])


if __name__ == "__main__":
    main()

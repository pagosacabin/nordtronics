#!/usr/bin/env python3
"""0326 tuning harness: run paired Advanced-vs-Normal games over candidate
archetype weight profiles, from the 0326 branch page.

Paired: every config replays the same layout seeds, so differences are signal
rather than layout noise.
"""
import json
import sys
from playwright.sync_api import sync_playwright

URL = "http://127.0.0.1:8997/pocket-conquest-page/index.html"

SETUP = """() => {
  window.__seed = 12345;
  Math.random = function () { window.__seed = (window.__seed * 1103515245 + 12345) % 2147483648; return window.__seed / 2147483648; };
  // paired run: n games for one archetype (or the 4-archetype pooled mix)
  window.__run = function (arch, n, seedBase) {
    var w = 0, d = 0, plies = 0;
    for (var i = 0; i < n; i++) {
      window.__seed = seedBase + i * 7919;          // layout seed (paired across configs)
      S = newState(randomLayout(V11_SHAPE)); S.winner = null;
      window.__seed = seedBase * 31 + i * 104729;   // dice stream, decorrelated from the layout
      S.arch = arch || ["economist", "explorer", "conqueror", "balanced"][i % 4];
      var advSide = i % 2 === 0 ? "nord" : "ember";
      var lvl = { nord: "normal", ember: "normal" };
      lvl[advSide] = "advanced";
      var p = 0;
      while (!S.winner && p++ < 160) {
        aiTakeTurn(S.turn, lvl[S.turn], S.turn === advSide ? S.arch : null);
        if (!S.winner) endPly();
      }
      plies += p;
      if (!S.winner) d++; else if (S.winner === advSide) w++;
    }
    return { wins: w, draws: d, n: n, pct: Math.round(1000 * w / n) / 10, avgPlies: Math.round(plies / n) };
  };
}"""

BASELINE = {
    "balanced": {"town": 6, "reveal": 4, "treasure": 6, "funnel": 10, "aggression": 0, "garrison": True},
    "economist": {"town": 11, "reveal": 3, "treasure": 4, "funnel": 7, "aggression": 1, "garrison": True},
    "explorer": {"town": 6, "reveal": 9, "treasure": 9, "funnel": 8, "aggression": 0, "garrison": False},
    "conqueror": {"town": 4, "reveal": 3, "treasure": 5, "funnel": 12, "aggression": -1, "garrison": False},
}


def main():
    cands = json.load(open(sys.argv[1]))
    n_pool = int(sys.argv[2]) if len(sys.argv) > 2 else 200
    n_arch = int(sys.argv[3]) if len(sys.argv) > 3 else 60
    with sync_playwright() as pw:
        b = pw.chromium.launch()
        p = b.new_page()
        p.goto(URL)
        p.wait_for_timeout(600)
        p.evaluate(SETUP)
        for name, cfg in cands.items():
            merged = {k: dict(BASELINE[k]) for k in BASELINE}
            for arch, over in cfg.get("arch", {}).items():
                merged[arch].update(over)
            p.evaluate("(m) => { for (const k in m) Object.assign(ARCH[k], m[k]); }", merged)
            out = {}
            if cfg.get("pooled", True):
                out["pooled"] = p.evaluate("([n]) => window.__run(null, n, 500000)", [n_pool])
            if cfg.get("per_arch", True):
                for arch in ("economist", "explorer", "conqueror", "balanced"):
                    out[arch] = p.evaluate("([a, n]) => window.__run(a, n, 900000)", [arch, n_arch])
            # restore baseline for the next candidate
            base = {k: dict(BASELINE[k]) for k in BASELINE}
            p.evaluate("(m) => { for (const k in m) Object.assign(ARCH[k], m[k]); }", base)
            print(name, json.dumps(out), flush=True)
        b.close()


if __name__ == "__main__":
    main()

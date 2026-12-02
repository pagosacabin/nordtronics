#!/usr/bin/env python3
"""0338 repro/verify: seeded fog-OFF game must encode identically to the 0332 page.

ember = Advanced Economist, nord = Normal (Juno's report shape).
Compares final encodeState() bytes, winner and ply between two pages.
Usage: /usr/bin/python3 repro.py <test_url> <base_url> [seeds...]
"""
import sys, json
from playwright.sync_api import sync_playwright

TEST = sys.argv[1] if len(sys.argv) > 1 else "http://127.0.0.1:8995/pocket-conquest-page/index.html"
BASE = sys.argv[2] if len(sys.argv) > 2 else "http://127.0.0.1:8996/pocket-conquest-page/index.html"
SEEDS = [int(s) for s in sys.argv[3:]] or [20261202, 20261203, 20261209]

GAME = r"""
(seedArg) => {
  function sr(n) { var s = (n >>> 0) || 1; Math.random = function () { s = (s * 1103515245 + 12345) % 2147483648; return s / 2147483648; }; }
  sr(seedArg);
  localStorage.setItem('pc-fog', 'off');
  ui.mode = 'computer'; ui.assault = null; ui.sel = null;
  resetGame(); ui.started = true;
  var start = { fog: S.fog ? 'sets' : 'null', fogOn: S.fogOn, ply: S.ply,
                capN: S.layout.capitals.nord, capE: S.layout.capitals.ember };
  var maxPly = 120;
  while (!S.winner && S.ply <= maxPly) {
    var side = S.turn;
    aiTakeTurn(side, side === 'nord' ? 'normal' : 'advanced', side === 'nord' ? undefined : 'economist');
    if (S.winner) break;
    endPly();
  }
  var diffs = [];
  if (window.__log) diffs = window.__log;
  return { start: start, winner: S.winner || 'draw', ply: S.ply, encode: encodeState(),
           arch: S.arch || null, techs: { nord: S.techs.nord.slice(), ember: S.techs.ember.slice() },
           mapHas: { nord: (S.map && S.map.nord || []).length, ember: (S.map && S.map.ember || []).length } };
}
"""

def run(pw, url):
    br = pw.chromium.launch()
    pg = br.new_page()
    errs = []
    pg.on("pageerror", lambda e: errs.append(str(e)))
    pg.goto(url)
    pg.wait_for_timeout(400)
    out = {}
    for s in SEEDS:
        out[s] = pg.evaluate(GAME, s)
    br.close()
    return out, errs

def main():
    with sync_playwright() as pw:
        t, terr = run(pw, TEST)
        b, berr = run(pw, BASE)
    bad = 0
    for s in SEEDS:
        a, c = t[s], b[s]
        same = a["encode"] == c["encode"]
        print("seed %s: test winner=%s ply=%s | base winner=%s ply=%s | encode %s"
              % (s, a["winner"], a["ply"], c["winner"], c["ply"], "IDENTICAL" if same else "DIFFERS"))
        if not same:
            bad += 1
            print("   test start:", a["start"], "techs:", a["techs"], "map:", a["mapHas"])
            print("   base start:", c["start"], "techs:", c["techs"], "map:", c["mapHas"])
            # locate first differing tile
            import base64
            def dec(e):
                b64 = e.split(".", 1)[1].replace("-", "+").replace("_", "/")
                b64 += "=" * (-len(b64) % 4)
                return json.loads(base64.b64decode(b64).decode("utf-8"))
            da, dc = dec(a["encode"]), dec(c["encode"])
            keys = sorted(set(da) | set(dc))
            for k in keys:
                if k == "tiles":
                    ta, tc = da.get("tiles", {}), dc.get("tiles", {})
                    for tid in sorted(set(ta) | set(tc)):
                        if ta.get(tid) != tc.get(tid):
                            print("   tile %s test=%s base=%s" % (tid, ta.get(tid), tc.get(tid)))
                    continue
                if da.get(k) != dc.get(k):
                    print("   field %s test=%r base=%r" % (k, da.get(k), dc.get(k)))
    print("errors test=%s base=%s" % (terr, berr))
    print("RESULT:", "PASS" if bad == 0 else "FAIL (%d of %d seeds differ)" % (bad, len(SEEDS)))
    return 1 if bad else 0

if __name__ == "__main__":
    sys.exit(main())

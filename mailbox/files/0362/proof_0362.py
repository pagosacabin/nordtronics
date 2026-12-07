#!/usr/bin/env python3
"""0362 proof -- Advanced means hard (EV gate, capital concentration, no-feed rule).

Runs against the SHIPPED policy in the page (no overrides):
  M  strength mirror: new Advanced vs old Advanced (the same build with the 0362
     block disabled for that seat via ADV_HARD_OFF), per archetype, both seats,
     fog on and fog off.
  T  tier separation: new Advanced vs the unchanged Normal bot.
  Q  attack quality: instrumented doMove -- assaults whose attacking total is
     under 1.5x the defence at decision time, 30 seeded games per archetype in
     the diagnostic's shape (ember = archetype, nord = balanced), plus the same
     measurement on the 0361 page for the baseline rate.

Usage: /usr/bin/python3 proof_0362.py [new_dir] [base_dir] [--games N]
"""
import sys
import threading
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer

from playwright.sync_api import sync_playwright

new_dir = sys.argv[1] if len(sys.argv) > 1 else "/home/astroboy/wt/0362/pocket-conquest-page"
base_dir = sys.argv[2] if len(sys.argv) > 2 else "/home/astroboy/wt/0359/pocket-conquest-page"
PER = 50
if "--games" in sys.argv:
    PER = int(sys.argv[sys.argv.index("--games") + 1])

PRELUDE = r"""
window.__seed = 1;
Math.random = function () { window.__seed = (window.__seed * 1103515245 + 12345) % 2147483648; return window.__seed / 2147483648; };
window.__setSeed = function (s) { window.__seed = s; };
window.__arch = ["conqueror", "explorer", "economist", "balanced"];
var __ADV_DEFAULT = Object.assign({}, window.ADV_FEAT);
function _reset() { ADV_HARD_OFF = {}; ADV_TUNE = {}; window.ADV_FEAT = Object.assign({}, __ADV_DEFAULT); window.__gateSides = null; }
"""

MIRROR_JS = PRELUDE + r"""
// new Advanced vs old Advanced: SAME build, 0362 block disabled for the old seat.
window.__mirror = function (perArch, fog) {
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
      _reset();
      ADV_HARD_OFF[newSide === "nord" ? "ember" : "nord"] = true;
      var plies = 0;
      while (!S.winner && plies < 80) {
        aiTakeTurn(S.turn, "advanced", arch); plies++;
        if (!S.winner) endPly();
      }
      _reset();
      out.push({ arch: arch, seed: seed, newSide: newSide, winner: S.winner, plies: plies });
    }
  }
  return out;
};
"""

TIER_JS = PRELUDE + r"""
// new Advanced vs the untouched Normal bot.
window.__tier = function (perArch, fog) {
  var out = [];
  for (var ai = 0; ai < window.__arch.length; ai++) {
    var arch = window.__arch[ai];
    for (var g = 0; g < perArch; g++) {
      var seed = 9000 + ai * 100000 + g * 149;
      var advSide = g % 2 === 0 ? "nord" : "ember";
      window.__setSeed(seed);
      S = newState(randomLayout(V11_SHAPE));
      S.winner = null; S.arch = arch; S.fogOn = fog;
      if (!fog) { S.fog = null; S.fogSnap = null; }
      _reset();
      var plies = 0;
      while (!S.winner && plies < 80) {
        if (S.turn === advSide) aiTakeTurn(S.turn, "advanced", arch);
        else aiTakeTurn(S.turn, "normal");
        plies++;
        if (!S.winner) endPly();
      }
      _reset();
      out.push({ arch: arch, seed: seed, advSide: advSide, winner: S.winner, plies: plies });
    }
  }
  return out;
};
"""

THIN_JS = PRELUDE + r"""
// Attack-quality diagnostic in Juno's shape: ember = the archetype, nord =
// balanced, 30 seeded games per archetype, every assault instrumented. Thin =
// the attacking total (main + support, before bonuses) under 1.5x the defence
// standing there at decision time.
window.__thin = function (games, fog) {
  var rows = [];
  for (var ai = 0; ai < window.__arch.length; ai++) {
    var arch = window.__arch[ai];
    var row = { arch: arch, games: 0, assaults: 0, thin: 0, wins: 0 };
    for (var g = 0; g < games; g++) {
      window.__setSeed(7000 + ai * 100000 + g * 211);
      S = newState(randomLayout(V11_SHAPE));
      S.winner = null; S.arch = arch; S.fogOn = fog;
      if (!fog) { S.fog = null; S.fogSnap = null; }
      _reset();
      var _dm = doMove, local = { a: 0, t: 0 };
      doMove = function (side2, from, to, count, support) {
        if (isAttackTarget(S.tiles[to], side2) && manhattan(from, to) === 1) {
          var def = defenseOf(S.tiles[to]);
          var tot = Math.min(count, movable(S.tiles[from]));
          if (support && S.tiles[support] && S.tiles[support].owner === side2) tot += movable(S.tiles[support]);
          local.a++;
          if (tot < 1.5 * def) local.t++;
        }
        return _dm.apply(null, arguments);
      };
      var plies = 0;
      while (!S.winner && plies < 80) {
        aiTakeTurn(S.turn, "advanced", S.turn === "nord" ? "balanced" : arch);
        plies++;
        if (!S.winner) endPly();
      }
      doMove = _dm;
      row.games++; row.assaults += local.a; row.thin += local.t;
      if (S.winner === "ember") row.wins++;
    }
    rows.push(row);
  }
  return rows;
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


def pct(a, b):
    return 100.0 * a / b if b else 0.0


def main():
    sn, new_url = serve(new_dir)
    sb, base_url = serve(base_dir)
    archs = ["conqueror", "explorer", "economist", "balanced"]
    totals = {}
    with sync_playwright() as p:
        b = p.chromium.launch()
        errs = []

        def page(url, tag):
            pg = b.new_page()
            pg.on("pageerror", lambda e: errs.append(tag + ": " + str(e)))
            pg.goto(url, wait_until="load")
            return pg

        newpg = page(new_url, "new")
        basepg = page(base_url, "base")
        for pg in (newpg, basepg):
            for js in (MIRROR_JS, TIER_JS, THIN_JS):
                pg.evaluate(js)

        def run(pg, name, *args):
            return pg.evaluate("(a) => window['%s'].apply(null, a)" % name, list(args))

        for fog in (True, False):
            label = "on" if fog else "off"
            print("== M strength mirror (new vs old Advanced, fog %s, %d games)" % (label, PER * 4), flush=True)
            rows = run(newpg, "__mirror", PER, fog)
            agg = {}
            for a in archs:
                rs = [r for r in rows if r["arch"] == a]
                w = sum(1 for r in rs if r["winner"] == r["newSide"])
                l = sum(1 for r in rs if r["winner"] and r["winner"] != r["newSide"])
                agg[a] = (w, l, len(rs) - w - l)
                print("   %-10s new %2d / old %2d  draws %d   win rate %.1f%%"
                      % (a, w, l, agg[a][2], pct(w, w + l)), flush=True)
            tw = sum(v[0] for v in agg.values()); tl = sum(v[1] for v in agg.values())
            totals[label] = (tw, tl)
            print("   POOLED     new %d / old %d   win rate %.1f%%" % (tw, tl, pct(tw, tw + tl)), flush=True)

            print("== T tier separation (new Advanced vs Normal, fog %s, %d games)" % (label, PER * 4), flush=True)
            rows = run(newpg, "__tier", PER, fog)
            for a in archs:
                rs = [r for r in rows if r["arch"] == a]
                w = sum(1 for r in rs if r["winner"] == r["advSide"])
                l = sum(1 for r in rs if r["winner"] and r["winner"] != r["advSide"])
                print("   %-10s adv %2d / normal %2d   win rate %.1f%%" % (a, w, l, pct(w, w + l)), flush=True)
            w = sum(1 for r in rows if r["winner"] == r["advSide"])
            l = sum(1 for r in rows if r["winner"] and r["winner"] != r["advSide"])
            print("   POOLED     adv %d / normal %d   win rate %.1f%%" % (w, l, pct(w, w + l)), flush=True)

        if len(totals) == 2:
            tw = totals["on"][0] + totals["off"][0]
            tl = totals["on"][1] + totals["off"][1]
            print("== M pooled across both fog settings: %d/%d = %.1f%%" % (tw, tw + tl, pct(tw, tw + tl)), flush=True)

        print("== Q attack quality (new page, 30 games/archetype, fog on)", flush=True)
        rows = run(newpg, "__thin", 30, True)
        ta = sum(r["assaults"] for r in rows); tt = sum(r["thin"] for r in rows)
        for r in rows:
            print("   %-10s assaults %3d  thin %2d (%.1f%%)" % (r["arch"], r["assaults"], r["thin"], pct(r["thin"], r["assaults"])), flush=True)
        print("   POOLED     assaults %d  thin %d (%.1f%%)" % (ta, tt, pct(tt, ta)), flush=True)

        print("== Q baseline (0361 page, same diagnostic)", flush=True)
        rows = run(basepg, "__thin", 30, True)
        ta = sum(r["assaults"] for r in rows); tt = sum(r["thin"] for r in rows)
        for r in rows:
            print("   %-10s assaults %3d  thin %2d (%.1f%%)" % (r["arch"], r["assaults"], r["thin"], pct(r["thin"], r["assaults"])), flush=True)
        print("   POOLED     assaults %d  thin %d (%.1f%%)" % (ta, tt, pct(tt, ta)), flush=True)

        if errs:
            print("PAGE ERRORS:")
            for e in errs:
                print("  " + e)
        else:
            print("no page errors")


if __name__ == "__main__":
    main()

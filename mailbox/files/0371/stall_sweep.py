import subprocess, socket, time, json, sys
from playwright.sync_api import sync_playwright

import os
PAGE_DIR = os.environ.get("PAGE_DIR", "/home/astroboy/wt/0371/pocket-conquest-page")
s = socket.socket(); s.bind(("127.0.0.1", 0)); port = s.getsockname()[1]; s.close()
p = subprocess.Popen(["/usr/bin/python3", "-m", "http.server", str(port), "--bind", "127.0.0.1"],
                     cwd=PAGE_DIR, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
time.sleep(1.2)

JS = """(args) => {
  var cols = args.cols, rows = args.rows, n = args.n, cap = args.cap, base = args.base;
  var res = {games: 0, stalls: [], minPlies: 1e9, maxPlies: 0};
  for (var g = 0; g < n; g++) {
    var seed = base + g * 37;
    window.__seed = seed;
    Math.random = function () { window.__seed = (window.__seed * 1103515245 + 12345) % 2147483648; return window.__seed / 2147483648; };
    S = newState(randomLayout({cols: cols, rows: rows}));
    S.fogOn = true; S.winner = null;
    if (!S.fog) { S.fog = {nord: [], ember: []}; setupReveal(S); }
    var plies = 0;
    while (!S.winner && plies < cap) { aiTakeTurn(S.turn, 'advanced', 'balanced'); plies++; if (!S.winner) endPly(); }
    res.games++;
    if (S.winner) { if (plies < res.minPlies) res.minPlies = plies; if (plies > res.maxPlies) res.maxPlies = plies; continue; }
    // stalled: describe the position
    var fronts = [], emberCap = capitalOf('ember'), nordCap = capitalOf('nord');
    var nearE = null, nearN = null;
    Object.keys(S.tiles).forEach(function (id) {
      var t = S.tiles[id];
      if (t.owner === 'nord' && t.armies > 0) { var d = manhattan(id, emberCap); if (!nearE || d < nearE.d) nearE = {id: id, d: d, a: t.armies}; }
      if (t.owner === 'ember' && t.armies > 0) { var d2 = manhattan(id, nordCap); if (!nearN || d2 < nearN.d) nearN = {id: id, d: d2, a: t.armies}; }
      if (t.owner !== 'nord') return;
      neighbors(id).forEach(function (nb) {
        var u = S.tiles[nb];
        if (u && u.owner === 'ember' && t.armies > 0) fronts.push(id + '>' + nb + ' atk' + t.armies + ' def' + u.armies);
      });
    });
    res.stalls.push({
      seed: seed, plies: plies,
      frontiers: fronts.length, sample: fronts.slice(0, 3),
      emberCapRevealed: isRevealed('nord', emberCap),
      nordCapRevealed: isRevealed('ember', nordCap),
      foeCapitalKnown_nord: foeCapitalKnown('nord'),
      nearE: nearE, nearN: nearN,
      armiesN: Object.keys(S.tiles).filter(function(i){return S.tiles[i].owner==='nord';}).reduce(function(a,i){return a + S.tiles[i].armies;},0),
      armiesE: Object.keys(S.tiles).filter(function(i){return S.tiles[i].owner==='ember';}).reduce(function(a,i){return a + S.tiles[i].armies;},0),
      tilesN: Object.keys(S.tiles).filter(function(i){return S.tiles[i].owner==='nord';}).length,
      tilesE: Object.keys(S.tiles).filter(function(i){return S.tiles[i].owner==='ember';}).length
    });
  }
  return res;
}"""

args = {"cols": int(sys.argv[1]), "rows": int(sys.argv[2]), "n": int(sys.argv[3]),
        "cap": int(sys.argv[4]), "base": int(sys.argv[5]),
        "out": sys.argv[6] if len(sys.argv) > 6 else "/tmp/stall.json"}
try:
    with sync_playwright() as pw:
        b = pw.chromium.launch()
        pg = b.new_page(viewport={"width": 390, "height": 844})
        errs = []
        pg.on("pageerror", lambda e: errs.append(str(e)))
        pg.goto(f"http://127.0.0.1:{port}/index.html"); pg.wait_for_timeout(700)
        r = pg.evaluate(JS, args)
        out = args.get("out") or "/tmp/stall.json"
        print("SUMMARY cols=%d rows=%d games=%d stalls=%d minPlies=%s maxPlies=%s" % (
            args["cols"], args["rows"], r["games"], len(r["stalls"]), r["minPlies"], r["maxPlies"]))
        for st in r["stalls"]:
            print("  stall seed=%s nearE=%s nearN=%s frontier0=%s" % (
                st["seed"], st.get("nearE"), st.get("nearN"), st["sample"][:1]))
        open(out, "w").write(json.dumps(r, indent=1))
        print("pageerrors", errs[:3])
        b.close()
finally:
    p.terminate()
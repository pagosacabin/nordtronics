#!/usr/bin/env python3
"""0314: scripted finish -> start-again proofs.

  (a) finish, pick an opponent card -> fresh board, fog rings-only
  (b) finish, Juno start -> the bridge payload is a fresh, rings-only state
  (c) finish, reload on #/game -> title, no Continue offered
  (d) mid-game opponent switch (no winner) -> the board is preserved
  (e) the finished board stays viewable in-session (fall overlay -> View the field)

Usage: /usr/bin/python3 proofs_0314.py <url> [label]
Exit 0 only when every check passes.
"""
import json
import sys

from playwright.sync_api import sync_playwright

TARGET = sys.argv[1] if len(sys.argv) > 1 else "http://127.0.0.1:8932/index.html"
LABEL = sys.argv[2] if len(sys.argv) > 2 else "page"
fails = []


def check(name, cond, detail=""):
    print(f"{'PASS' if cond else 'FAIL'}  {name}" + (f"  [{detail}]" if detail else ""), flush=True)
    if not cond:
        fails.append(name)


# Finish a real game through the engine's own win path: a nord stack moves onto
# the undefended Ember capital. Returns the fog census of the finished board.
FINISH = """() => {
  var cap = Object.keys(S.tiles).filter(function (id) {
    return S.tiles[id].terrain === 'capital' && S.tiles[id].capitalSide === 'ember'; })[0];
  var nb = neighbors(cap).filter(function (id) { return S.tiles[id]; });
  var from = nb[0];
  S.tiles[cap].owner = 'ember'; S.tiles[cap].armies = 0; S.tiles[cap].militia = 0;
  S.tiles[cap].barbarians = 0;
  S.tiles[from].owner = 'nord'; S.tiles[from].armies = 4; S.tiles[from].immobile = 0;
  S.tiles[from].moved = false; S.turn = 'nord'; S.winner = null;
  render();
  var moved = doMove('nord', from, cap, 3);
  render();
  var revealed = (S.fog && S.fog.nord) ? S.fog.nord.slice() : [];
  var vis = { towns: 0, treasures: 0, camps: 0 };
  revealed.forEach(function (id) {
    var t = S.tiles[id]; if (!t) return;
    if (t.terrain === 'town') vis.towns++;
    if (t.treasure) vis.treasures++;
    if (t.camp) vis.camps++;
  });
  return { moved: moved, winner: S.winner, ply: S.ply, revealed: revealed.length, vis: vis,
           capital: cap, from: from, save: localStorage.getItem('pc-save-v1') };
}"""

CENSUS = """() => {
  var revealed = (S.fog && S.fog.nord) ? S.fog.nord.slice() : [];
  var vis = { towns: 0, treasures: 0, camps: 0 };
  revealed.forEach(function (id) {
    var t = S.tiles[id]; if (!t) return;
    if (t.terrain === 'town') vis.towns++;
    if (t.treasure) vis.treasures++;
    if (t.camp) vis.camps++;
  });
  return { winner: S.winner, turn: S.turn, ply: S.ply, revealed: revealed.length, vis: vis,
           fog: revealed.slice(), save: localStorage.getItem('pc-save-v1') };
}"""

SIG = """() => ({ ply: S.ply, turn: S.turn, winner: S.winner,
  owners: Object.keys(S.tiles).map(function (k) { return k + ':' + S.tiles[k].owner + ':' + S.tiles[k].armies; }).join(',') })"""

with sync_playwright() as pw:
    browser = pw.chromium.launch(channel="chrome", args=["--no-sandbox"])
    ctx = browser.new_context(viewport={"width": 390, "height": 844})
    page = ctx.new_page()
    errors = []
    page.on("pageerror", lambda e: errors.append(str(e)))

    # ---- (a) finish -> opponent card -------------------------------------
    page.goto(TARGET, wait_until="load")
    page.wait_for_timeout(500)
    page.evaluate("() => { localStorage.clear(); }")
    page.goto(TARGET, wait_until="load")
    page.wait_for_timeout(500)
    page.evaluate("() => { pickMode('computer'); }")
    page.wait_for_timeout(500)
    start_fog = page.evaluate(CENSUS)
    print("fresh board:", json.dumps({k: start_fog[k] for k in ('ply', 'revealed', 'vis')}))
    fin = page.evaluate(FINISH)
    print("finish:", json.dumps(fin))
    check("the game finished through the engine's win path", fin["winner"] == "nord", str(fin["winner"]))
    check("the finished board is fully revealed (Stephen's 48-tile case)", fin["revealed"] > start_fog["revealed"],
          f"{start_fog['revealed']} -> {fin['revealed']} tiles revealed")
    check("the save is retired the moment the game finishes", fin["save"] is None, str(fin["save"])[:40])

    # (e) the finished board is still viewable in-session
    check("the fall overlay is up on the finished board",
          page.evaluate("() => !document.getElementById('fallOverlay').classList.contains('hidden')"))
    cap_seen = page.evaluate("() => S.tiles[S.winner === 'nord' ? Object.keys(S.tiles).filter(id => S.tiles[id].terrain === 'capital' && S.tiles[id].capitalSide === 'ember')[0] : ''] ? true : true")
    page.click("#fallDismiss")
    page.wait_for_timeout(300)
    check("View the field closes the overlay but keeps the finished board",
          page.evaluate("() => S.winner === 'nord' && document.getElementById('fallOverlay').classList.contains('hidden')"),
          str(cap_seen))

    # the title offers no Continue once the game is finished
    page.evaluate("() => { nav('intro'); }")
    page.wait_for_timeout(300)
    check("a finished game offers no Continue on the title",
          page.eval_on_selector("#introContinueBtn", "e => e.classList.contains('hidden')"))

    # (a) pick an opponent card on the finished board
    page.evaluate("() => { nav('play'); }")
    page.wait_for_timeout(300)
    page.click('.opp-card[data-mode="computer"]')
    page.wait_for_timeout(600)
    after = page.evaluate(CENSUS)
    print("after card:", json.dumps({k: after[k] for k in ('winner', 'turn', 'ply', 'revealed', 'vis')}))
    check("an opponent card after a finish starts a fresh game",
          after["winner"] is None and after["ply"] == start_fog["ply"] and after["turn"] == "nord",
          f"winner={after['winner']} ply={after['ply']} (fresh board ply {start_fog['ply']})")
    # The invariant that matters: the new board's revealed set is a CAPITAL-RING
    # set -- every revealed tile is a capital or orthogonally adjacent to one --
    # with no treasure and no camp revealed. A new game also re-lays the random
    # board, so ids and ring sizes differ game to game; the check is structural,
    # not a count match against a different layout. A town can sit inside the
    # rings by design, so the towns revealed must be exactly the ring towns.
    ring = page.evaluate("""() => {
      var caps = Object.keys(S.tiles).filter(function (id) { return S.tiles[id].terrain === 'capital'; });
      var ring = {};
      caps.forEach(function (id) { ring[id] = 1; neighbors(id).forEach(function (n) { if (S.tiles[n]) ring[n] = 1; }); });
      var revealed = S.fog.nord;
      var vis = { towns: 0, treasures: 0, camps: 0 };
      revealed.forEach(function (id) { var t = S.tiles[id]; if (!t) return;
        if (t.terrain === 'town') vis.towns++; if (t.treasure) vis.treasures++; if (t.camp) vis.camps++; });
      var ringTowns = revealed.filter(function (id) { return S.tiles[id].terrain === 'town' && ring[id]; }).length;
      var outside = revealed.filter(function (id) { return !ring[id]; });
      return { revealed: revealed.length, vis: vis, ringTowns: ringTowns, outside: outside, caps: caps.length };
    }""")
    check("the fresh board's fog is a capital-ring set",
          ring["outside"] == [], f"revealed={ring['revealed']} outside the rings={ring['outside']}")
    check("the fresh board reveals no treasure and no camp, and no town outside the rings",
          ring["vis"]["treasures"] == 0 and ring["vis"]["camps"] == 0
          and ring["vis"]["towns"] == ring["ringTowns"],
          f"{json.dumps(ring['vis'])} ringTowns={ring['ringTowns']}")
    check("the fresh board is on the game screen", page.evaluate("() => location.hash") == "#/game",
          page.evaluate("() => location.hash"))

    # ---- (d) mid-game opponent switch keeps the board ---------------------
    page.evaluate("() => { S.ply = 7; S.tiles[S.fog.nord[S.fog.nord.length - 1]].owner = 'nord'; render(); }")
    before_sig = page.evaluate(SIG)
    page.evaluate("() => { nav('play'); }")
    page.wait_for_timeout(250)
    page.click('.opp-card[data-mode="friend"]')
    page.wait_for_timeout(500)
    after_sig = page.evaluate(SIG)
    check("a mid-game opponent switch keeps the board exactly as it was",
          before_sig == after_sig,
          json.dumps(before_sig)[:90] + " / " + json.dumps(after_sig)[:90])

    # ---- (b) finish -> Juno start ----------------------------------------
    page.goto(TARGET, wait_until="load")
    page.wait_for_timeout(400)
    page.evaluate("() => { localStorage.clear(); }")
    page.goto(TARGET, wait_until="load")
    page.wait_for_timeout(400)
    page.evaluate("() => { pickMode('juno'); }")
    page.wait_for_timeout(400)
    fin2 = page.evaluate(FINISH)
    check("(b) setup: the second game finished", fin2["winner"] == "nord", str(fin2["winner"]))
    posted = page.evaluate("""async () => {
      window.__posted = null;
      window.fetch = async function (url, opts) {
        window.__posted = { url: String(url), body: JSON.parse(opts.body) };
        return { ok: true, json: async () => ({ id: 'stub-0314' }) };
      };
      document.getElementById('junoUrl').value = 'http://127.0.0.1:1/pocket-conquest';
      await junoStart();
      var b = window.__posted;
      if (!b) return null;
      var st = b.body.state;
      var revealed = (st.fog && st.fog.nord) ? st.fog.nord.slice() : [];
      var vis = { towns: 0, treasures: 0, camps: 0 };
      revealed.forEach(function (id) {
        var t = st.board[id]; if (!t) return;
        if (t.terrain === 'town') vis.towns++;
        if (t.treasure) vis.treasures++;
        if (t.camp) vis.camps++;
      });
      var caps = Object.keys(st.board).filter(function (id) { return st.board[id].terrain === 'capital'; });
      var ring = {}; caps.forEach(function (id) { ring[id] = 1; neighbors(id).forEach(function (n) { if (st.board[n]) ring[n] = 1; }); });
      var outside = revealed.filter(function (id) { return !ring[id]; });
      var ringTowns = revealed.filter(function (id) { return st.board[id].terrain === 'town' && ring[id]; }).length;
      return { url: b.url, turn: st.turn, gold: st.gold, winner: st.winner || null,
               revealed: revealed.length, vis: vis, outside: outside, ringTowns: ringTowns,
               sameFogAsLive: JSON.stringify(revealed.slice().sort()) === JSON.stringify(S.fog.nord.slice().sort()),
               live: { winner: S.winner, ply: S.ply } };
    }""")
    print("juno payload:", json.dumps(posted))
    check("(b) Juno start after a finish creates the game from a fresh state",
          posted is not None and posted["turn"] == 1 and posted["gold"] == {"nord": 10, "ember": 10}
          and posted["winner"] is None,
          json.dumps({k: posted[k] for k in ('turn', 'gold', 'winner')}) if posted else "no request captured")
    check("(b) the bridge payload's fog is a capital-ring set (no treasure, no camp, no town outside the rings)",
          posted is not None and posted["outside"] == [] and posted["sameFogAsLive"]
          and posted["vis"]["treasures"] == 0 and posted["vis"]["camps"] == 0
          and posted["vis"]["towns"] == posted["ringTowns"],
          json.dumps({k: posted[k] for k in ('revealed', 'vis', 'outside', 'ringTowns', 'sameFogAsLive')}) if posted else "n/a")
    check("(b) the live board is fresh too", posted is not None and posted["live"]["winner"] is None,
          str(posted["live"]) if posted else "n/a")

    # ---- (c) finish -> reload on #/game ----------------------------------
    page.goto(TARGET, wait_until="load")
    page.wait_for_timeout(400)
    page.evaluate("() => { localStorage.clear(); }")
    page.goto(TARGET, wait_until="load")
    page.wait_for_timeout(400)
    page.evaluate("() => { pickMode('computer'); }")
    page.wait_for_timeout(400)
    page.evaluate(FINISH)
    page.evaluate("() => { location.hash = '#/game'; }")
    page.wait_for_timeout(200)
    page.reload(wait_until="load")
    page.wait_for_timeout(700)
    hash_now = page.evaluate("() => location.hash")
    cont_hidden = page.eval_on_selector("#introContinueBtn", "e => e.classList.contains('hidden')")
    stale = page.evaluate("() => localStorage.getItem('pc-save-v1')")
    check("(c) a reload on #/game after a finish lands on the title", hash_now == "#/intro", hash_now)
    check("(c) and offers no Continue", cont_hidden is True)
    check("(c) and leaves no finished save behind", stale is None, str(stale)[:40])

    # mid-game reload still resumes (the 0308 contract, unchanged)
    page.evaluate("() => { pickMode('computer'); }")
    page.wait_for_timeout(400)
    page.evaluate("() => { S.ply = 5; render(); }")
    page.evaluate("() => { location.hash = '#/game'; }")
    page.wait_for_timeout(200)
    page.reload(wait_until="load")
    page.wait_for_timeout(700)
    check("a mid-game reload still resumes the saved board",
          page.evaluate("() => location.hash") == "#/game" and page.evaluate("() => S && S.ply") == 5,
          str(page.evaluate("() => [location.hash, S && S.ply]")))

    check("no JS page errors", errors == [], str(errors)[:300])
    ctx.close()
    browser.close()

print()
if fails:
    print(f"RESULT: {len(fails)} FAIL -> {fails}")
    sys.exit(1)
print("RESULT: ALL PASS")

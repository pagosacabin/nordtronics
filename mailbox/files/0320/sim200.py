from playwright.sync_api import sync_playwright
import json
U = 'http://127.0.0.1:8990/pocket-conquest-page/index.html'
with sync_playwright() as pw:
    b = pw.chromium.launch(); p = b.new_page(); p.goto(U); p.wait_for_timeout(400)
    r = p.evaluate("""() => {
        function one(i) {
            S = newState(randomLayout(V11_SHAPE)); S.winner = null;
            const advSide = i % 2 === 0 ? "nord" : "ember";
            const lvl = { nord: "normal", ember: "normal" };
            lvl[advSide] = "advanced";
            lvl[advSide === "nord" ? "ember" : "nord"] = "noob";
            let plies = 0;
            while (!S.winner && plies++ < 160) { aiTakeTurn(S.turn, lvl[S.turn]); if (!S.winner) endPly(); }
            return { winner: S.winner, adv: advSide, plies: plies };
        }
        let advWins = 0, draws = 0;
        const N = 200;
        for (let i = 0; i < N; i++) { const r = one(i); if (!r.winner) draws++; else if (r.winner === r.adv) advWins++; }
        let aW = 0, d2 = 0;
        for (let i = 0; i < 100; i++) { const r = one(i); if (!r.winner) d2++; else if (r.winner === r.adv) aW++; }
        return { first100: aW, draws100: d2, over200: advWins, draws200: draws };
    }""")
    print(json.dumps(r))
    b.close()

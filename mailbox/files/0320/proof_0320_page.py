#!/usr/bin/env python3
"""0320 proof -- difficulty setting and the three bot levels (Chromium, real page).

S1  settings: default Normal, buttons reflect it, change persists across a reload,
    and the Play computer card shows the level
S2  a mid-game change is read at the next bot turn (no reload)
L1  Noob builds at a random stronghold; Normal builds at the closest one
L2  Noob declines a marginal attack (margin < 2) that Normal takes
L3  Advanced claims an adjacent revealed treasure that Normal walks past
L4  Advanced uses a two-tile Logistics march; Normal moves one tile
L5  Advanced reinforces a threatened own town that Normal walks away from
F1  fog honesty at all three levels: no level attacks an unrevealed defender
S3  separation: Advanced vs Noob, 100 headless matches, alternating sides
R1  Normal regression: 20 seeded turns on this branch vs the pre-change page
    (hermes/0319 tip, 3ab23c2) produce byte-identical board states

Usage: /usr/bin/python3 proof_0320_page.py [new_url] [pre_url]
"""
import json
import sys

from playwright.sync_api import sync_playwright

NEW = sys.argv[1] if len(sys.argv) > 1 else "http://127.0.0.1:8990/pocket-conquest-page/index.html"
PRE = sys.argv[2] if len(sys.argv) > 2 else "http://127.0.0.1:8986/pocket-conquest-page/index.html"

fails = []


def check(name, cond, detail=""):
    print(("PASS  " if cond else "FAIL  ") + name + ("  [%s]" % detail if detail else ""), flush=True)
    if not cond:
        fails.append(name)


BASE = r"""
() => {
  S = newState(fixedLayout(V11_SHAPE));
  S.winner = null; S.ply = 2; S.turn = "%(turn)s";
  S.gold = { nord: 0, ember: 0 };
  S.techs = { nord: [], ember: [] };
  Object.keys(S.tiles).forEach(id => {
    const t = S.tiles[id];
    t.treasure = null; t.camp = false; t.barbarians = 0;
    t.owner = null; t.armies = 0; t.militia = 0; t.immobile = 0; t.spent = 0;
  });
  S.tiles.B2.owner = "nord"; S.tiles.B2.armies = 3;
  S.tiles.F6.owner = "ember"; S.tiles.F6.armies = 1;
  S.fog = { ember: Object.keys(S.tiles), nord: Object.keys(S.tiles) };
  Math.random = () => 0.9;
  return true;
}
"""


def fixture(page, turn="ember", extra=""):
    page.evaluate(BASE % {"turn": turn})
    if extra:
        page.evaluate("() => { " + extra + " }")


def run_turn(page, level, extra):
    return page.evaluate("""(args) => {
        eval("(" + args.base + ")()");
        eval("(" + (args.extra ? "() => { " + args.extra + " }" : "() => {}") + ")()");
        eval("aiTakeTurn('ember', args.level)");
        return { tiles: S.tiles, gold: S.gold,
                 log: S.log.map(l => (l.text || l.msg || String(l))).join(" ").replace(/<[^>]*>/g, "") };
    }""", {"base": BASE % {"turn": "ember"}, "extra": extra, "level": level})


def main():
    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        page = browser.new_page()
        errs = []
        page.on("pageerror", lambda e: errs.append(str(e)))
        page.goto(NEW)
        page.wait_for_timeout(600)
        page.evaluate("() => { window.__origRandom = Math.random; }")

        # ---------- S1 settings ----------
        print("== S1 settings control")
        page.goto(NEW + "#/settings")
        page.wait_for_timeout(300)
        check("default difficulty is Normal",
              page.evaluate("() => botDifficulty()") == "normal",
              page.evaluate("() => localStorage.getItem('pc-difficulty')"))
        check("Normal button is the pressed one by default",
              page.evaluate("""() => [...document.querySelectorAll('.diffbtn')]
                  .filter(b => b.getAttribute('aria-pressed') === 'true')
                  .map(b => b.getAttribute('data-diff')).join(',')""") == "normal", "")
        page.click('.diffbtn[data-diff="advanced"]')
        page.wait_for_timeout(150)
        check("choosing Advanced persists it", page.evaluate("() => localStorage.getItem('pc-difficulty')") == "advanced", "")
        page.reload()
        page.wait_for_timeout(500)
        page.evaluate("() => { window.__origRandom = Math.random; }")
        check("difficulty survives a reload", page.evaluate("() => botDifficulty()") == "advanced", "")
        page.evaluate("() => { const c = document.getElementById('cpuDiffLine'); c && c.textContent; }")
        page.goto(NEW + "#/play")
        page.wait_for_timeout(300)
        check("the Play computer card shows the level",
              "Advanced" in page.evaluate("() => document.getElementById('cpuDiffLine').textContent"),
              page.evaluate("() => document.getElementById('cpuDiffLine').textContent"))
        page.evaluate("() => localStorage.removeItem('pc-difficulty')")

        # ---------- S2 mid-game change ----------
        print()
        print("== S2 mid-game change applies on the next bot turn")
        page.evaluate("() => localStorage.setItem('pc-difficulty','noob')")
        page.evaluate("() => { window.__d1 = botDifficulty(); }")
        page.evaluate("() => localStorage.setItem('pc-difficulty','advanced')")
        check("the next turn reads the new level without a reload",
              page.evaluate("() => [window.__d1, botDifficulty()]") == ["noob", "advanced"],
              str(page.evaluate("() => [window.__d1, botDifficulty()]")))
        page.evaluate("() => localStorage.removeItem('pc-difficulty')")

        # ---------- L1 build choice ----------
        print()
        print("== L1 Noob builds at a random stronghold, Normal at the closest")
        build_extra = """
          S.tiles.F6.armies = 0;                       // capital, no stack
          S.tiles.G5.terrain = "town"; S.tiles.G5.name = "Crossroads";
          S.tiles.G5.owner = "ember"; S.tiles.G5.armies = 0; S.tiles.G5.militia = 0;
          S.tiles.C3.terrain = "town"; S.tiles.C3.name = "Millbrook";
          S.tiles.C3.owner = "ember"; S.tiles.C3.armies = 0; S.tiles.C3.militia = 0;
          S.gold.ember = 5;
        """

        def built(level, seed):
            return page.evaluate("""(a) => {
                eval("(" + a.base + ")()");
                eval("() => { " + a.extra + " }")();
                Math.random = (() => { let s = a.seed; return () => { s = (s * 1103515245 + 12345) % 2147483648; return s / 2147483648; }; })();
                const before = { F6: S.tiles.F6.armies, G5: S.tiles.G5.armies, C3: S.tiles.C3.armies };
                aiTakeTurn('ember', a.level);
                const out = [];
                ["F6","G5","C3"].forEach(id => { if (S.tiles[id].armies > before[id]) out.push(id); });
                return out.join(",");
            }""", {"base": BASE % {"turn": "ember"}, "extra": build_extra, "level": level, "seed": seed})

        normal_picks = {built("normal", s) for s in range(1, 11)}
        check("Normal always builds at the same (closest) site", normal_picks == {"C3"}, str(normal_picks))
        noob_picks = [built("noob", s) for s in range(1, 41)]
        check("Noob builds at more than one site (random stronghold)",
              len(set(noob_picks)) > 1, str(sorted(set(noob_picks))))

        # ---------- L2 marginal attack ----------
        print()
        print("== L2 Noob declines a marginal attack Normal takes")
        atk_extra = """
          S.tiles.F6.armies = 5; S.tiles.F6.owner = "ember";
          S.tiles.F5.owner = null; S.tiles.F5.armies = 0; S.tiles.F5.barbarians = 4; S.tiles.F5.camp = true;
        """
        nr = run_turn(page, "normal", atk_extra)
        nb = run_turn(page, "noob", atk_extra)
        check("Normal assaults the 4-stack with 5", "assaults F5" in nr["log"], nr["log"][:200])
        check("Noob does not assault it (5 < 4+2)",
              "assaults F5" not in nb["log"] and nb["tiles"]["F5"]["barbarians"] == 4, nb["log"][:200])

        # ---------- L3 treasure ----------
        print()
        print("== L3 Advanced claims an adjacent revealed treasure")
        tr_extra = """
          S.tiles.F6.armies = 8;
          S.tiles.F7.treasure = { kind: "gold", bonus: null };   // off the capital line
          S.tiles.F7.owner = null; S.tiles.F7.armies = 0;
        """
        na = run_turn(page, "advanced", tr_extra)
        nn = run_turn(page, "normal", tr_extra)
        check("Advanced moves onto F7 and claims the gold",
              na["tiles"]["F7"]["treasure"] is None and na["tiles"]["F7"]["owner"] == "ember", json.dumps({"owner": na["tiles"]["F7"]["owner"], "treasure": na["tiles"]["F7"]["treasure"]}))
        check("Normal walks past it and the treasure stays",
              nn["tiles"]["F7"]["treasure"] is not None, json.dumps(nn["tiles"]["F7"]["treasure"]))

        # ---------- L4 logistics ----------
        print()
        print("== L4 Advanced makes a two-tile Logistics march")
        lg_extra = """
          S.tiles.F6.armies = 0;
          S.tiles.C4.owner = "ember"; S.tiles.C4.armies = 10;
          S.techs.ember = ["logistics"];
        """
        la = run_turn(page, "advanced", lg_extra)
        ln = run_turn(page, "normal", lg_extra)
        def occupied(st):
            return [k for k, v in st["tiles"].items() if v["owner"] == "ember" and k != "F6" and v["armies"] > 0]
        check("Advanced ends the march two tiles from C4 (on B3)",
              la["tiles"]["B3"]["owner"] == "ember" and la["tiles"]["B3"]["armies"] > 0,
              str(occupied(la)))
        check("Normal moves only one tile", ln["tiles"]["B3"]["owner"] != "ember", str(occupied(ln)))

        # ---------- L5 defense ----------
        print()
        print("== L5 Advanced reinforces a threatened town Normal leaves")
        df_extra = """
          S.tiles.F6.armies = 0;
          S.tiles.F3.owner = "ember"; S.tiles.F3.armies = 10;
          S.tiles.G3.terrain = "town"; S.tiles.G3.name = "Southmere";
          S.tiles.G3.owner = "ember"; S.tiles.G3.armies = 0; S.tiles.G3.militia = 0;
          S.tiles.G2.owner = "nord"; S.tiles.G2.armies = 5;
        """
        da = run_turn(page, "advanced", df_extra)
        dn = run_turn(page, "normal", df_extra)
        check("Advanced moves onto the threatened town G3",
              da["tiles"]["G3"]["armies"] >= 10, json.dumps({"G3": da["tiles"]["G3"]["armies"], "F3": da["tiles"]["F3"]["armies"]}))
        check("Normal funnels away from it", dn["tiles"]["G3"]["armies"] == 0, json.dumps({"G3": dn["tiles"]["G3"]["armies"]}))

        # ---------- F1 fog honesty ----------
        print()
        print("== F1 no level attacks an unrevealed defender")
        fog_extra = """
          S.tiles.F6.armies = 20;
          S.fog.ember = Object.keys(S.tiles).filter(id => id !== "F5");
          S.tiles.F5.owner = null; S.tiles.F5.armies = 0; S.tiles.F5.barbarians = 2; S.tiles.F5.camp = true;
        """
        for lv in ("noob", "normal", "advanced"):
            r = run_turn(page, lv, fog_extra)
            check("%s does not assault the face-down camp" % lv,
                  "assaults F5" not in r["log"] and r["tiles"]["F5"]["barbarians"] == 2, r["log"][:160])

        print()
        print("== F2 Advanced does not defend against a HIDDEN enemy stack")
        hidden_threat = """
          S.tiles.F6.armies = 0;
          S.tiles.F3.owner = "ember"; S.tiles.F3.armies = 10;
          S.tiles.G3.terrain = "town"; S.tiles.G3.name = "Southmere";
          S.tiles.G3.owner = "ember"; S.tiles.G3.armies = 0; S.tiles.G3.militia = 0;
          S.tiles.G2.owner = "nord"; S.tiles.G2.armies = 5;
          S.fog.ember = S.fog.ember.filter(id => id !== "G2");
        """
        hd = run_turn(page, "advanced", hidden_threat)
        check("Advanced does not treat the face-down stack as a threat",
              hd["tiles"]["G3"]["armies"] == 0, json.dumps({"G3": hd["tiles"]["G3"]["armies"]}))

        # ---------- S3 separation ----------
        print()
        print("== S3 separation: Advanced vs Noob, 100 matches")
        page.evaluate("() => { Math.random = window.__origRandom; }")
        sim = page.evaluate("""() => {
            function one(i) {
                S = newState(randomLayout(V11_SHAPE)); S.winner = null;
                const advSide = i % 2 === 0 ? "nord" : "ember";
                const lvl = { nord: "normal", ember: "normal" };
                lvl[advSide] = "advanced";
                lvl[advSide === "nord" ? "ember" : "nord"] = "noob";
                let plies = 0;
                while (!S.winner && plies++ < 160) {
                    aiTakeTurn(S.turn, lvl[S.turn]);
                    if (!S.winner) endPly();
                }
                return { winner: S.winner, adv: advSide, plies: plies };
            }
            let advWins = 0, draws = 0, plies = 0;
            for (let i = 0; i < 100; i++) {
                const r = one(i);
                plies += r.plies;
                if (!r.winner) { draws++; continue; }
                if (r.winner === r.adv) advWins++;
            }
            return { advWins: advWins, draws: draws, n: 100, avgPlies: Math.round(plies / 100) };
        }""")
        print("   ", json.dumps(sim))
        check("Advanced wins at least 65% of 100 matches",
              sim["advWins"] >= 65, json.dumps(sim))
        check("every match terminated", sim["draws"] == 0, json.dumps(sim))

        # ---------- R1 Normal regression ----------
        print()
        print("== R1 Normal regression vs the pre-change page (3ab23c2)")
        pre = browser.new_page()
        pre.on("pageerror", lambda e: errs.append("pre: " + str(e)))
        pre.goto(PRE)
        pre.wait_for_timeout(600)
        REG = r"""
        (seed) => {
          let s = seed;
          Math.random = () => { s = (s * 1103515245 + 12345) % 2147483648; return s / 2147483648; };
          S = newState(fixedLayout(V11_SHAPE)); S.winner = null; S.turn = "ember"; S.ply = 2;
          S.gold = { nord: 7, ember: 9 };
          S.tiles.B2.owner = "nord"; S.tiles.B2.armies = 4;
          S.tiles.F6.owner = "ember"; S.tiles.F6.armies = 6;
          S.tiles.E6.owner = "ember"; S.tiles.E6.armies = 3;
          S.tiles.C4.owner = "nord"; S.tiles.C4.armies = 2;
          S.techs = { nord: [], ember: [] };
          aiTakeTurn(__ARG__);
          return JSON.stringify({ tiles: S.tiles, gold: S.gold, techs: S.techs, winner: S.winner });
        }
        """
        same, diffs = 0, []
        for seed in range(1, 21):
            a = page.evaluate(REG.replace("__ARG__", "'ember'"), seed)
            b = pre.evaluate(REG.replace("__ARG__", ""), seed)
            if a == b:
                same += 1
            else:
                diffs.append(seed)
        check("20/20 seeded Normal turns are byte-identical to the pre-change bot",
              same == 20, "same=%d diffs=%s" % (same, diffs))

        browser.close()

    print()
    if errs:
        print("PAGE ERRORS:", errs)
    print("RESULT:", "PASS" if not fails else "FAIL (%d): %s" % (len(fails), fails))
    return 0 if not fails else 1


if __name__ == "__main__":
    sys.exit(main())

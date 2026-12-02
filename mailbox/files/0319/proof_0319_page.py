#!/usr/bin/env python3
"""0319 proof -- PAGE half (Chromium, real page, real functions) + bridge roundtrip.

Cases:
  P1  the custom-agent payload is Ember's fog view: unrevealed tiles carry no
      treasure/camp/barbarians and no enemy stack or army numbers; terrain and
      name survive; revealed tiles travel complete; own tiles travel complete
  P2  the legal list offers no `attack` flag on an unrevealed tile, and still
      offers one on a revealed defender
  P3  the Juno bridge payloads (create + move) are byte-identical to the base
      revision 2b1617d for the same fixture
  B1  bot steps onto an UNREVEALED camp tile and the assault resolves (new);
      the base revision does not move at all (negative control)
  B2  bot still avoids a REVEALED defender at the same spot (both revisions)
  B3  bot still attacks a REVEALED weaker target at the same spot (both)
  D1  docs wording: agent pane + Settings say "Ember's view ... with fog applied"
      and "full game state" is gone
  R1  one Juno-mode roundtrip against the preview bridge (create + move)

Usage: /usr/bin/python3 proof_0319_page.py [new_url] [base_url]
"""
import json
import sys
import urllib.request

from playwright.sync_api import sync_playwright

NEW = sys.argv[1] if len(sys.argv) > 1 else "http://127.0.0.1:8986/pocket-conquest-page/index.html"
BASE = sys.argv[2] if len(sys.argv) > 2 else "http://127.0.0.1:8987/pocket-conquest-page/index.html"
BRIDGE = "http://127.0.0.1:8768/pocket-conquest-preview"

fails, errors = [], []


def check(name, cond, detail=""):
    print(("PASS  " if cond else "FAIL  ") + name + ("  [%s]" % detail if detail else ""), flush=True)
    if not cond:
        fails.append(name)


# A fully deterministic board: newState's random treasures/camps are wiped and
# the fixture sets every field it cares about.
WIPE = r"""
() => {
  S = newState(fixedLayout(V11_SHAPE));
  S.winner = null; S.ply = 2; S.turn = "ember";
  S.gold = { nord: 10, ember: 10 };
  S.techs = { nord: [], ember: [] };
  Object.keys(S.tiles).forEach(id => {
    const t = S.tiles[id];
    t.treasure = null; t.camp = false; t.barbarians = 0;
    t.owner = null; t.armies = 0; t.militia = 0; t.immobile = 0; t.spent = 0;
  });
  S.tiles.B2.owner = "nord"; S.tiles.B2.armies = 3;       // capitals
  S.tiles.F6.owner = "ember"; S.tiles.F6.armies = 3;
  // Ember has NOT revealed E6 (the hidden camp) or D5 (the hidden enemy stack).
  S.fog = { ember: ["F6","F5","G6","F7","G5","E7"], nord: ["B2","A2","C2","B1","B3","A1","C1"] };
  return true;
}
"""

PAYLOAD_FIXTURE = WIPE.replace("return true;", r"""
  // hidden camp + treasure on an unrevealed tile
  const u = S.tiles.E6; u.terrain = "plains"; u.name = ""; u.treasure = { kind: "gold", bonus: null };
  u.camp = true; u.barbarians = 2; u.owner = null; u.armies = 0;
  // hidden enemy stack on an unrevealed tile
  const x = S.tiles.D5; x.owner = "nord"; x.armies = 4;
  // revealed treasure tile
  const r = S.tiles.G5; r.treasure = { kind: "relic", bonus: "attack" }; r.owner = null; r.armies = 0;
  // revealed barbarian defender next to Ember's capital
  const f = S.tiles.F5; f.barbarians = 1; f.camp = true; f.owner = null; f.armies = 0;
  // Ember's own stack, partly spent, so `ready` is a real number
  const e = S.tiles.F6; e.armies = 5; e.spent = 2; e.immobile = 0;
  return true;
""")


def payloads(page):
    return page.evaluate("""() => ({
        bridge_nord: JSON.stringify(statePayload("nord")),
        bridge_ember: JSON.stringify(statePayload("ember"))
    })""")


BOT_FIXTURE = WIPE.replace("return true;", r"""
  const f = S.tiles.F6; f.owner = "ember"; f.armies = 20; f.immobile = 0; f.spent = 0;
  S.gold.ember = 0;                    // no builds, no research: moves only
  const e6 = S.tiles.E6;
  e6.owner = null; e6.armies = 0; e6.militia = 0; e6.barbarians = %(barb)d;
  e6.camp = %(camp)s; e6.treasure = null;
  S.fog.ember = %(fog)s;
  Math.random = () => 0;               // deterministic funnel + d6
  return true;
""")


def bot_run(page, barb, camp, revealed):
    fixture = BOT_FIXTURE % {"barb": barb, "camp": "true" if camp else "false",
                             "fog": json.dumps(["F6", "F5", "G6", "F7", "E6"] if revealed
                                               else ["F6", "F5", "G6", "F7"])}
    return page.evaluate("""(fixture) => {
        eval("(" + fixture + ")()");
        eval("aiTakeTurn()");
        return { e6owner: S.tiles.E6.owner, e6armies: S.tiles.E6.armies,
                 e6barb: S.tiles.E6.barbarians, f6armies: S.tiles.F6.armies,
                 f6spent: S.tiles.F6.spent || 0,
                 log: S.log.slice(-4).map(l => l.text || l.msg || String(l)),
                 logtext: S.log.slice(-6).map(l => (l.text || l.msg || String(l))).join(" ").replace(/<[^>]*>/g, "") };
    }""", fixture)


def main():
    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        newp = browser.new_page()
        newp.on("pageerror", lambda e: errors.append("new: " + str(e)))
        newp.goto(NEW)
        newp.wait_for_timeout(600)
        basep = browser.new_page()
        basep.on("pageerror", lambda e: errors.append("base: " + str(e)))
        basep.goto(BASE)
        basep.wait_for_timeout(600)
        for p in (newp, basep):
            p.evaluate("() => { try { document.querySelectorAll('.screen').forEach(s => s.classList.add('hidden')); } catch (e) {} }")

        # ---- P1/P2 masked payload ----
        print("== P1/P2 custom-agent payload = Ember's fog view")
        newp.evaluate(PAYLOAD_FIXTURE)
        masked = newp.evaluate("""() => JSON.parse(JSON.stringify(statePayload("ember", { mask: true })))""")
        full = newp.evaluate("""() => JSON.parse(JSON.stringify(statePayload("ember")))""")
        m, b = masked["board"], full["board"]

        u, uf = m["E6"], b["E6"]
        check("unrevealed camp hides treasure/camp/barbarians",
              u["treasure"] is None and u["camp"] is False and u["barbarians"] == 0, json.dumps(u))
        check("unrevealed tile hides enemy stack and army numbers",
              u["armies"] == 0 and u["militia"] == 0 and u["defenders"] == 0 and u["ready"] == 0, json.dumps(u))
        check("unrevealed tile keeps its face-up terrain and name",
              u["terrain"] == uf["terrain"] and u["name"] == uf["name"], json.dumps(u))
        check("unrevealed tile is marked unrevealed", u.get("unrevealed") is True, json.dumps(u))
        check("the true state still holds the camp (the map is masked, not the game)",
              uf["camp"] is True and uf["barbarians"] == 2 and uf["treasure"]["kind"] == "gold", json.dumps(uf))

        x = m["D5"]
        check("unrevealed enemy stack reports no owner, armies or readiness",
              x["owner"] is None and x["armies"] == 0 and x["defenders"] == 0, json.dumps(x))

        r = m["G5"]
        check("revealed tile carries full contents (relic intact)",
              r["treasure"] == {"kind": "relic", "bonus": "attack"} and "unrevealed" not in r, json.dumps(r))

        e = m["F6"]
        check("own tile is complete (armies/spent/ready)",
              e["owner"] == "ember" and e["armies"] == 5 and e["spent"] == 2 and e["ready"] == 3, json.dumps(e))

        moves = masked["legal"]["moves"]
        hidden_flagged = [mv for mv in moves if mv["attack"] and mv["to"] in ("E6", "D5")]
        check("no legal move advertises an attack on an unrevealed tile", hidden_flagged == [], str(hidden_flagged))
        rev_attacks = [mv for mv in moves if mv["attack"] and mv["to"] == "F5"]
        check("a revealed defender still advertises attack=true", len(rev_attacks) > 0, str(rev_attacks))
        true_moves = full["legal"]["moves"]
        check("the true (bridge) legal list still flags the hidden camp as a fight",
              any(mv["attack"] for mv in true_moves if mv["to"] == "E6"), "")

        # ---- P3 bridge payloads byte-identical ----
        print()
        print("== P3 Juno bridge payloads unchanged vs base 2b1617d")
        basep.evaluate(PAYLOAD_FIXTURE)
        base_pay = payloads(basep)
        new_pay = payloads(newp)
        check("create payload (statePayload('nord')) byte-identical",
              base_pay["bridge_nord"] == new_pay["bridge_nord"],
              "len base=%d new=%d" % (len(base_pay["bridge_nord"]), len(new_pay["bridge_nord"])))
        check("move payload (statePayload('ember')) byte-identical",
              base_pay["bridge_ember"] == new_pay["bridge_ember"],
              "len base=%d new=%d" % (len(base_pay["bridge_ember"]), len(new_pay["bridge_ember"])))

        # ---- B1/B2/B3 bot ----
        print()
        print("== B1 hidden camp: bot may blunder in, assault resolves")
        nb = bot_run(newp, barb=2, camp=True, revealed=False)
        bb = bot_run(basep, barb=2, camp=True, revealed=False)
        print("   new :", json.dumps({k: nb[k] for k in ("e6owner", "e6barb", "f6armies")}), "| E6 in log:", "E6" in nb["logtext"])
        print("   base:", json.dumps({k: bb[k] for k in ("e6owner", "e6barb", "f6armies")}), "| E6 in log:", "E6" in bb["logtext"])
        check("base revision never touches the unrevealed camp (leak control)",
              bb["e6owner"] is None and bb["e6barb"] == 2 and "E6" not in bb["logtext"], bb["logtext"])
        check("new revision steps in and the assault resolves on E6",
              nb["e6owner"] == "ember" and nb["e6barb"] == 0 and "assaults E6" in nb["logtext"], nb["logtext"])

        print()
        print("== B2 revealed defender too strong to attack is still avoided")
        nr = bot_run(newp, barb=40, camp=True, revealed=True)
        br = bot_run(basep, barb=40, camp=True, revealed=True)
        print("   new :", json.dumps({k: nr[k] for k in ("e6owner", "e6barb", "f6armies")}), "| E6 in log:", "E6" in nr["logtext"])
        print("   base:", json.dumps({k: br[k] for k in ("e6owner", "e6barb", "f6armies")}), "| E6 in log:", "E6" in br["logtext"])
        check("new revision does not step into the revealed 40-stack",
              nr["e6owner"] is None and nr["e6barb"] == 40 and "E6" not in nr["logtext"], nr["logtext"])
        check("and still moves elsewhere (avoidance, not paralysis)", nr["f6armies"] < 20, json.dumps(nr))
        check("base revision behaves identically (unchanged here)",
              br["e6owner"] is None and br["e6barb"] == 40 and br["f6armies"] < 20 and "E6" not in br["logtext"], br["logtext"])

        print()
        print("== B3 a revealed weaker target is still attacked")
        na = bot_run(newp, barb=1, camp=False, revealed=True)
        ba = bot_run(basep, barb=1, camp=False, revealed=True)
        print("   new :", json.dumps({k: na[k] for k in ("e6owner", "e6barb")}), "| E6 in log:", "E6" in na["logtext"])
        print("   base:", json.dumps({k: ba[k] for k in ("e6owner", "e6barb")}), "| E6 in log:", "E6" in ba["logtext"])
        check("new revision attacks the revealed defender",
              na["e6owner"] == "ember" and "assaults E6" in na["logtext"], na["logtext"])
        check("base revision attacks it identically (behaviour unchanged here)",
              ba["e6owner"] == "ember" and "assaults E6" in ba["logtext"], ba["logtext"])

        # ---- D1 docs ----
        print()
        print("== D1 docs wording")
        text = newp.evaluate("() => document.documentElement.innerHTML")
        check("agent pane says Ember's view with fog applied",
              "Ember's view of the game state" in text and "fog applied" in text, "")
        check("the old 'full game state' claim is gone", "full game state" not in text, "")
        base_text = basep.evaluate("() => document.documentElement.innerHTML")
        check("negative control: the base revision DID carry 'full game state' (twice)",
              base_text.count("full game state") == 2, "count=%d" % base_text.count("full game state"))

        # ---- R1 bridge roundtrip, from a real fresh game ----
        print()
        print("== R1 Juno-mode roundtrip against the preview bridge")
        newp.evaluate(WIPE)
        create_state = json.loads(newp.evaluate("() => JSON.stringify(statePayload('nord'))"))
        req = urllib.request.Request(BRIDGE + "/games", method="POST",
                                     data=json.dumps({"game": "pocket-conquest", "mode": "juno",
                                                      "state": create_state}).encode(),
                                     headers={"Content-Type": "application/json"})
        with urllib.request.urlopen(req, timeout=120) as resp:
            created = json.loads(resp.read())
        print("   create ->", created.get("id"))
        check("bridge created the game", bool(created.get("id")), json.dumps(list(created.keys())))
        newp.evaluate("() => { S.turn = 'ember'; }")
        move_state = json.loads(newp.evaluate("() => JSON.stringify(statePayload('ember'))"))
        req = urllib.request.Request(BRIDGE + "/games/%s/move" % created["id"], method="POST",
                                     data=json.dumps({"game": "pocket-conquest",
                                                      "state": move_state}).encode(),
                                     headers={"Content-Type": "application/json"})
        with urllib.request.urlopen(req, timeout=180) as resp:
            moved = json.loads(resp.read())
        print("   move ->", json.dumps({k: moved.get(k) for k in ("id", "move")}))
        check("bridge answered Ember's move and handed the turn back",
              bool(moved.get("move")) and (moved.get("state") or {}).get("turn") == "nord",
              json.dumps({"move": moved.get("move"), "turn": (moved.get("state") or {}).get("turn")}))

        browser.close()

    print()
    if errors:
        print("PAGE ERRORS:", errors)
    print("RESULT:", "PASS" if not fails else "FAIL (%d): %s" % (len(fails), fails))
    return 0 if not fails else 1


if __name__ == "__main__":
    sys.exit(main())

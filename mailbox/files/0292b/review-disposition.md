# 0292b review disposition

Reviewer: NVIDIA `nvidia/nemotron-3.5-lightning-30b-a3b` — the substitute 0282/0283/0292/0292a
used. **The Copilot pane (t17) is still in `status: error` (monthly quota exceeded)**, re-checked
with `hc ls` this run, so the Copilot lane was not available. This is not a Copilot review, and
**no pass reached a SHIP verdict** — that is stated here rather than dressed up.

Four passes. Passes 1 and 2 saw only `git diff 162af6a..HEAD`; passes 3 and 4 were given the
surrounding code (4: a focused extract of every tech-related function in both implementations).
The reviewer's findings are listed with the evidence that settles each. Where a finding was
wrong the code was not changed; where it was right the fix is in the branch.

| Pass | # | Severity claimed | Finding | Disposition |
|---|---|---|---|---|
| 1 | 1 | BLOCKER | JS `actedThisTurn` only sees built armies, so a side that moved could still research | **Refuted.** `doMove` marks the destination stack `to.immobile += count`, and `actedThisTurn` scans `t.immobile > 0`. Proven by execution: `verify-log.txt` — "research blocked after a move [{act: True, can: False}]". |
| 1 | 2 | BLOCKER | JS `moveDestinations` lets a two-tile move end on an enemy stack | **Refuted.** The destination guard is `if (defenseOf(dt) > 0 && dt.owner !== side) return;` inside the range-2 loop. Proven by execution: "a two-tile move cannot land on an enemy stack". |
| 1 | 3 | BLOCKER | Fortification never applies to a defender-owned tile because of `to.owner !== a.side` | **Refuted — the reviewer inverted the comparison.** On a defender-held tile `to.owner` IS the defending side, so `to.owner !== a.side` is true and the bonus applies. Proven by execution: 5 v 5 with rolls 5/4 captures without Fortification and holds with it, the round line reading `5 + 🎲4 + 1 tech = 10. Held`. |
| 1 | 4 | MAJOR | The agent rules string says "town 4 (5 with Banking)", which could be read as +1 total | **Applied** — reworded to "town 4 ... with Banking each town you own pays 5 instead of 4" (commit `e37be7e`). |
| 1 | 5 | MAJOR | Speculation about the two "one-per-turn" mechanisms, ending "seems functional" | No defect identified; nothing to change. |
| 1 | 6 | MINOR | A render/click race on the research button, self-described as unlikely | Benign: `doResearch` re-checks `canResearch`, so a stale click is a no-op. No change. |
| 2 | 1 | BLOCKER | Engine `can_research` does not short-circuit when `_acted_this_turn` is true | **Refuted.** It does: `if _acted_this_turn(position, side): return False, "research must come before moving or building"`. `proof_techs.py` check `research_is_the_first_action` executes exactly that path. |
| 2 | 2 | BLOCKER | `move_destinations` does not stop a two-tile move ending on a defended tile | **Refuted.** `if _is_attack_target(grid[dst], side): continue` guards the destination; the engine check `logistics_two_tile_move_blocks_the_attack` covers it. |
| 2 | 3 | BLOCKER | Destination validation unsound because of finding 2 | Falls with finding 2; `if dst_name not in dests: return False` is the validation. |
| 2 | 4 | MAJOR | A second `resolve_attack` call exists without tech bonuses | **Refuted — there is no second call site.** `grep -n 'resolve_attack(' pocket_conquest.py` shows 18 matches: the definition, the self-tests, and exactly **one** call in production code (line 949, inside `apply_move`), which passes both `attacker_tech_bonus` and `defender_tech_bonus`. |
| 2 | 5 | MAJOR | Banking may be applied to capitals too (asks for verification) | **Verified correct**: the bonus is only inside `elif terrain == "town"`. |
| 2 | 6 | MINOR | The `done` button / "one tech per turn" hint text may not update | Cosmetic; `researchBlockedReason` returns "one tech per turn" for exactly that state and the buttons are all disabled. |
| 3 | — | — | Returned the bare line `Verdict: FIX` with **no findings** (6 completion tokens) | Unanswerable: a verdict with no finding cannot be disposed. Recorded rather than hidden. |
| 4 | 1/2 | BLOCKER | Repeats the `_acted_this_turn` claim | Same refutation as pass 2 #1; pass 4's own text also re-derives and then abandons other findings. |
| 4 | 3 | — | "A two-tile move with no support is accepted" | **Working as specified** — a two-tile move IS legal; what the rule forbids is *attacking* after it, and the mover is marked spent. |
| 4 | 4/5 | — | Retracted by the reviewer inside its own answer ("No defect here", "not a generation bug") | Nothing to change. |

## What was actually verified, by execution

- `proof_techs.py` — 9/9 PASS, including a **local instance of the new bridge** on 127.0.0.1:8799
  driven by a loopback model stub, in which the bridge agent's move is `T banking` and the engine
  accepts it (`techs ['banking']`, gold 25).
- `pocket_conquest.selftest()` + `agent_core.selftest()` — 0 failures: 28 engine checks (7 of them
  new tech checks, 2 previously-defined town-growth checks now actually registered) plus 8
  `agent_core` prompt checks.
- `verify_tech_page.py` (Chromium) — 19/19 PASS, including the two review refutations above and
  three screenshots.
- No rule outside the tech tree changed, with one declared exception: `normalise_position` used to
  reject an **owned** town whose militia had regrown (`owner is not None or armies != 0` under a
  "neutral militia town" message), which is a reachable v1.1 state — `_grow_towns` grows every
  town, including owned ones. The guard now applies to neutral towns only. It was surfaced by the
  tech work (the added position keys change the deterministic dice seed, so the self-test walked a
  different full game and hit it); it is a validation defect, not a rule change.

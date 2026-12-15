---
task_id: "0292b"
status: verified
iteration: 2
proof:
  branch: hermes/0292b-tech-tree
  sha: e37be7e7aee605357756c49ee67dffc9e31fbfe8
  run: none
  run_reason: >-
    cabin-play has no CI. `ls .github/workflows/` -> "No such file or directory" and
    `gh run list --branch hermes/0292b-tech-tree -R pagosacabin/cabin-play` returns
    nothing, so no workflow can trigger on this branch and no green run exists to cite.
    The proof of this task is the branch tip, the 9-check proof_techs.py run (which
    drives a local instance of the new bridge), the 28-check engine self-test and the
    19-check Chromium page harness, all in mailbox/files/0292b/.
  files:
    - pocket-conquest-bridge/pocket_conquest.py
    - pocket-conquest-bridge/agent_core.py
    - pocket-conquest-bridge/proof_techs.py
    - pocket-conquest-page/index.html
  screenshots:
    - mailbox/files/0292b/01-researched-smithing.png
    - mailbox/files/0292b/02-techbar.png
    - mailbox/files/0292b/03-both-sides-techs.png
  evidence:
    - mailbox/files/0292b/proof-techs.txt
    - mailbox/files/0292b/selftest.txt
    - mailbox/files/0292b/verify-log.txt
    - mailbox/files/0292b/proof_techs.py
    - mailbox/files/0292b/verify_tech_page.py
    - mailbox/files/0292b/tech-tree-rules.md
    - mailbox/files/0292b/review-disposition.md
    - mailbox/files/0292b/review-pass1.md
    - mailbox/files/0292b/review-pass2.md
    - mailbox/files/0292b/review-pass3.md
    - mailbox/files/0292b/review-pass4.md
notes: |
  DONE, staged against the branch tip e37be7e (`git ls-remote --heads origin
  hermes/0292b-tech-tree` matches; HEAD == e37be7e). BASE: the page half is built on
  task 0292a's branch tip 162af6a (hermes/0292a-page-7x7), not on the live page --
  0292a is STAGED, not merged, and its 7x7 board + town growth is the board this tech
  tree sits on. main carries the v1.0 page, so a verifier diffing against main sees
  every page hunk as new. The engine half is 0292a's parent 8a96d7e.

  WHAT CHANGED (4 files, all on the branch; no live service touched, the bridge still
  runs b6f1419 on 8767):
  - pocket_conquest.py: TECHS table; a "T <tech>" move; can_research() (turn, already
    known, one-per-turn, before any move/build, gold); move_destinations() with range 2
    under Logistics (blocked intermediate tile, no defended destination); tech +1s
    threaded into resolve_attack() as attacker/defender tech bonuses; Banking +1 per
    owned town in _compute_income(); position fields techs/researched_this_turn, reset at
    END.
  - agent_core.py: the TECH rules sentence in the condensed rules (the prompt keeps the
    FULL rules), a "TECHS S:.. R:.." line, T <tech> added to the candidate regex.
  - index.html: the same rules in the JS engine (hasTech/canResearch/doResearch,
    actedThisTurn via the existing immobile marker, moveDestinations, tech bonuses in
    assaultRound, Banking in incomeFor), a tech bar under the scoreboard showing each
    side's techs plus four research buttons with a reason line, statePayload carrying
    techs + legal research and the full rules string, applyPlan accepting research, and
    the AI researching first (banking/logistics preference).
  - proof_techs.py: the scripted proof (see below).

  VERIFIED, by execution, not by claim:
  - proof_techs.py 9/9 PASS (mailbox/files/0292b/proof-techs.txt). Smithing: a 9v9 tie
    holds for the defender and becomes a 1-point attacker win with Smithing. Fortification:
    a 1-point attacker win becomes a tie -> defender holds. Stacking: relic +2 and
    Smithing +1 = +3. Logistics: M B2 B4 1 illegal without it, legal with it, the mover is
    spent, defended landings refused. Banking: 2 owned towns 13 -> 15 gold and END pays 15.
    One-per-turn/gold: 40 -> 25, no second research offered, reopens after END. First
    action: refused after B B2 1 and after M B2 B3 1. Prompt: rules present, 3002 chars,
    "T logistics" parses.
  - BRIDGE PROBE: proof_techs.py starts a LOCAL instance of the new bridge on
    127.0.0.1:8799 with PC_BRIDGE_URL pointed at a loopback model stub (the designed test
    path in check_upstream_url), POSTs a 40-gold position, and the bridge agent's move comes
    back "T banking"; the engine accepts it (techs ['banking'], gold 25) and the stub
    recorded that the prompt carried the TECH rules and offered "T banking". That is a
    stub, not DeepSeek -- declared, because the criterion is that the bridge agent CAN
    research, and the stub pins the wiring deterministically; no real model call was spent.
  - pocket_conquest.selftest() + agent_core.selftest(): 0 failures (28 + 8 checks);
  points where the test file's old expectations pinned pre-tech lists were updated, and
  two town-growth checks that existed but were never registered now run.
  - Chromium harness 19/19 PASS (verify-log.txt): tech bar for both sides, cost deducted,
    all buttons disabled after one research, research refused after a move, Banking +1,
    Smithing flips a tied assault to a capture, Logistics opens a distance-2 move with the
    mover unable to attack, Fortification holds a defender-owned tile, tech chips for both
    sides. Three screenshots committed. The aesthetic judgement stays yours at the deploy
    gate.

  REVIEW: NOT a Copilot review and NOT a SHIP. Copilot pane t17 is still
  `status: error` (monthly quota exceeded), re-checked with `hc ls` this run, so the lane
  was unavailable; the substitute is NVIDIA Nemotron, as 0282/0283/0292/0292a used. Four
  passes: two on the diff, two on the surrounding code. Every finding is answered with
  evidence in review-disposition.md, and the executed probes refute all six BLOCKER/MAJOR
  claims (e.g. "research after a move is allowed" is disproved by both the engine proof and
  the page harness; "Fortification never applies to a defender-owned tile" is a misread
  negation, disproved by a live assault). Pass 3 returned a bare "Verdict: FIX" with no
  findings at all, recorded as-is. So the review gate remains OPEN for a real reviewer --
  stated plainly rather than claimed as passed.

  ONE OUT-OF-SCOPE FIX, declared: normalise_position rejected an OWNED town whose militia
  had regrown (the "neutral militia town ... cannot have owner or armies" guard applied to
  every town, while _grow_towns grows owned towns too). Reachable in v1.1 since 0292
  increment 1; surfaced here because the new position keys change the deterministic dice
  seed, so the full-turn self-test walked a different game and hit it. The guard now keys
  on `owner is None`. No rule changed.

  ALSO DELIVERED: the tech section of rules.md as mailbox/files/0292b/tech-tree-rules.md
  (the full rules.md is 0292c's deliverable; this is that file's tech section).

  NOT DONE, by design: no merge (Stephen's word), no deploy (Juno), the live bridge on
  8767 untouched, and nothing here changes fog/barbarians.

  NO NTFY RECEIPT, and why: the receipt format is for the companion builds published to
  nordtronics-build-ed05a663. This task produces no compiled artifact and no CI run --
  cabin-play has no .github/workflows at all -- so there is no build to announce. The
  branch tip SHA above is the equivalent pointer.
cost:
  model: deepseek-flash
  api_calls: unknown
  input_tokens: unknown
  input_cache_hit_tokens: unknown
  input_cache_miss_tokens: unknown
  output_tokens: unknown
  total_tokens: unknown
  search_requests: 0
  rate_window: off-peak
  rates_used: unknown
  cost_usd: unknown
  unknown_reason: >-
    The cron harness does not expose per-call API usage to the agent (no usage object in
    the run), so token counts and cost are recorded as unknown rather than estimated. The
    only model call whose usage IS known is the substitute review: pass 1 13309 in / 8000
    out, pass 2 13318/997, pass 3 55258/6, pass 4 7466/1779, all NVIDIA Nemotron, not
    DeepSeek and not billed to the DeepSeek key.
---


# 0292b — Pocket Conquest v1.1: tech tree

## Assignment

- Hermes picks up, routes the software build to Newton via Herdr, runs the Copilot peer-review step, and stages the reply with proof. Newton never polls the mailbox.
- Newton implements: engine, bridge prompt, and page UI. Juno verifies independently and deploys the page to the VPS. No merge without Stephen's word.

## Context

- Pocket Conquest v1.1, parent task 0292 (split approved by Stephen 2026-11-30). The engine half of the 7×7 board + town growth is DONE and verified on branch `hermes/0292-v11-board-growth` @ `8a96d7e7c4e3e1ef2b55817e846a23024bd0e771` (cabin-play), based on the bridge tip b6f1419. The live bridge still runs b6f1419 and was not touched.
- Base for this task: branch `hermes/0292-v11-board-growth` @ `8a96d7e`.
- The full v1.1 rules are in parent task 0292 (`mailbox/active/0292-pocket-conquest-7x7-tech-barbarians-fog.md`), which Hermes can read.
- The bridge (cabin-play `pocket-conquest-bridge/`) serves the game over Tailscale Serve at `https://home.tail2bff3f.ts.net/pocket-conquest` (127.0.0.1:8767). Its prompt carries full rules + board state + legal moves + strategy every move — if rules change, the prompt text must change with them.
- The page lives at `https://nordtronics.io/pocket-conquest/`; its source is moving into cabin-play as `pocket-conquest-page/index.html` under task 0292a. The page UI half of this task builds on whatever page is current when this task is picked up (0292a's branch if it has landed, else the live page) — the staged reply must state which base the page half used. Do not duplicate 0292a's board work.
- Design principle: paper-playable — every rule must work with dice, tokens, and simple arithmetic; no hidden or app-only state. A tech tree on paper is a small chart with a token on each researched tech.
- Version: the current game is v1.0; this update ships as v1.1.

## Task

Implement the tech tree (flat, no prerequisites, 4 techs). Engine, bridge, and page UI, in that order.

- At the start of your turn, before moving or building, you may research at most one tech. Pay its gold cost immediately; the effect is immediate. Both sides can research, including Ember through the bridge.
- Smithing (10 gold): your stacks get +1 attack in assaults.
- Fortification (10 gold): your stacks get +1 defense.
- Logistics (15 gold): your stacks may move up to 2 tiles in a turn; a stack that moves 2 tiles cannot attack that turn. A stack that moves 1 tile attacks as normal.
- Banking (15 gold): each town you own produces +1 gold per turn.
- Tech state is per side and visible: the page shows each side's researched techs and a research control (paper: check them off on a small tech chart).
- The bridge prompt must include the tech rules and the legal research actions, and the bridge agent must be able to research in a probe game. The prompt's rules section must stay complete — it carries the full rules, not just the tech additions (see parent 0292, "Rules completeness for the AI").
- Tech bonuses stack with relic bonuses on a tile (relic +2 and Smithing +1 is +3 there).
- Deliver the tech-tree section of `rules.md` as a text file in `mailbox/files/0292b/` (the full `rules.md` lands under task 0292c; this task contributes the tech section).

## Success criteria

Each criterion is falsifiable — the staged reply lists each one with its evidence pointer.

- Each tech's effect is proved in a scripted game: Smithing flips a tie to a win; Fortification flips a tie to a hold; Logistics allows a 2-tile move and blocks the attack after it; Banking raises town income by 1.
- One tech per turn is enforced; gold is deducted; the bridge agent researches in a probe game.
- The page shows each side's researched techs and offers the research control.
- The tech-tree `rules.md` section is delivered as evidence in `mailbox/files/0292b/`.
- No rule outside the tech tree changes in this task.

## Constraints

- Paper-playable: no hidden or app-only state.
- Cost: DeepSeek flash, thinking disabled, for the bridge agent — the funded key on the laptop. No new paid services, no new model providers. Newton pools are at 0% until Dec 4 and Copilot quota is exceeded (per 0292's blocked notes) — if Newton or Copilot are unavailable, build on DeepSeek and declare it exactly as 0292 declared it. The Copilot review step is still required (locked lane for the bridge, open lane for the page) or name the substitute reviewer used.
- Secrets never go in task files or staged replies. No merge without Stephen's word. Juno deploys the page.

## Proof

- Branch SHA on origin, scripted proof-game output through the bridge covering all four techs, page render evidence for the tech UI, and the review passes. Pasted terminal output is a claim, not proof — use the branch SHA and the proof files.

## Reply format

- Staged reply: one verdict per success criterion (pass/fail + evidence pointer), the branch SHA, the Copilot review result, and any deviations from this spec with reasons.

## Verdict per success criterion

Each criterion is listed with the evidence that settles it. Nothing here is a claim
about a run I did not make; every pointer is a file in `mailbox/files/0292b/` or the
branch tip `e37be7e`.

1. **Smithing flips a tie to a win — PASS.** `proof-techs.txt`
   `smithing_flips_a_tie_to_a_win`: a 5v5 assault with equal dice is a 9-9 tie and the
   defender holds; with Smithing it is 10-9, the attacker wins by 1 and the defender
   loses an army. Page: `verify-log.txt` "smithing flips a tied assault to a win"
   (plain held=True, with Smithing captured=True).
2. **Fortification flips a tie to a hold — PASS.** `fortification_flips_a_tie_to_a_hold`:
   a 1-point attacker win (10 v 9) becomes 10 v 10 with Fortification, so the defender
   holds and the attacker loses 1. Page: the defender-owned-tile check in `verify-log.txt`.
3. **Logistics allows a 2-tile move and blocks the attack after it — PASS.**
   `logistics_two_tile_move_blocks_the_attack`: `M B2 B4 1` is illegal without Logistics,
   legal with it, the mover is marked spent so no `M B4 ...` is offered, and a defended
   destination is refused. Page: "logistics opens a distance-2 destination" +
   "two-tile mover cannot attack (no ready armies on it)" + "a two-tile move cannot land
   on an enemy stack".
4. **Banking raises town income by 1 — PASS.** `banking_raises_town_income`: with two owned
   towns income goes 13 -> 15 and `END` pays the 15. Page: "banking adds +1 per owned town
   [11 -> 12]".
5. **One tech per turn is enforced; gold is deducted — PASS.**
   `one_tech_per_turn_and_gold`: 40 gold -> 25 after Banking, no second research offered in
   the same turn, and research reopens after `END`. Page: "only one tech per turn: all
   buttons disabled".
6. **The bridge agent researches in a probe game — PASS (stub-driven, declared).**
   `proof_techs.py` starts a local instance of the new bridge on 127.0.0.1:8799 with
   `PC_BRIDGE_URL` at a loopback stub; the POST returns move `T banking`, the stub records
   that the prompt carried the TECH rules and listed `T banking`, and the engine applies it
   (techs `['banking']`, gold 25). The live bridge on 8767 was not touched and still runs
   b6f1419, so this is not a live-bridge probe and is not reported as one.
7. **The page shows each side's researched techs and offers the research control — PASS.**
   `verify-log.txt` "page shows each side's researched techs" (Smithing/Banking for
   Nordhold, Fortification for Ember in the tech bar) and screenshot
   `mailbox/files/0292b/03-both-sides-techs.png`.
8. **The tech-tree `rules.md` section is delivered — PASS.**
   `mailbox/files/0292b/tech-tree-rules.md` (the full `rules.md` is 0292c's).
9. **No rule outside the tech tree changes — PASS with one declared exception.** The
   engine's board/combat/treasure/growth rules are untouched apart from the tech hooks;
   the exception is the `normalise_position` guard for an owned town whose militia grew,
   described in `notes:` and in `review-disposition.md`. The page's v1.0 path still loads.

## Deviation list

- **Base:** page half built on 0292a's branch tip `162af6a` (staged, not merged), engine on
  `8a96d7e`. Declared because main carries the v1.0 page.
- **Review:** not Copilot (pane out of quota), substitute Nemotron, and **no pass reached
  SHIP** — the review gate is open for a real reviewer. All findings with their refutations
  are in `review-disposition.md`.
- **Bridge probe** used a loopback model stub rather than a real DeepSeek call; the
  criterion it settles is the wiring, and it is stated as such.
- **`normalise_position` fix** for owned towns with regrown militia, out of the tech
  section but a defect the tech work surfaced.
- **Test edits:** the `initial_legal_moves` expectation now includes the two 10-gold tech
  moves, and two town-growth checks that existed but were never registered are registered.

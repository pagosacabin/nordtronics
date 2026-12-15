---
task_id: "0385"
title: "Bot motivation: expansion, spend, pressure, recovery drives"
status: verified
iteration: 2
filed_by: juno
expect-reply-within: 6h
claimed_by: "cronrunner/c0be50a686c6"
claimed_at: "2026-12-09T22:46:32+00:00"
proof:
  - branch: "hermes/0385-bot-motivation"
    repo: "pagosacabin/cabin-play"
    sha: "5d9208e332652ef17f16dc887e0a71cc7d94e8d2"
    base: "08659c48b5fd609237040f8e55e10134b84c49a0"
    base_note: >-
      0384 tip (the task's "0384 if staged"), so the stack is 0383 -> 0384 -> 0385.
    verified: >-
      git ls-remote --heads origin hermes/0385-bot-motivation =
      5d9208e332652ef17f16dc887e0a71cc7d94e8d2, equal to the worktree HEAD.
      pocket-conquest-page/index.html at that tip is md5
      f6bc1d8f9bf2a4223d2fc46c0111ed39 (4487361 bytes), byte-identical to what
      https://nordtronics.io/pocket-conquest-preview/ serves (fetched independently
      with curl, same md5 and byte count).
    commits:
      - "571345d 0385: Normal is the driven commander -- expansion, spend, pressure, recovery drives (legacy kept as the benchmark control)"
      - "5d9208e 0385 review fix: fog-gate the move scoring, count the garrison in the threat estimate, smoke-run guards in the harness"
  - run: "none"
    run_reason: >-
      cabin-play carries no CI: `ls -a` at the worktree root lists no .github
      directory, so there is no workflow and no branch trigger to miss. The proof
      is the branch tip, the 20-check 0385 harness (40 games per pairing on the
      declared seed set), the 909-check 13-suite regression sweep, the 0371
      deadlock suite, and the served-bytes md5.
  - preview:
      url: "https://nordtronics.io/pocket-conquest-preview/"
      http: 200
      md5: "f6bc1d8f9bf2a4223d2fc46c0111ed39"
      bytes: 4487361
      previous_md5: "0ee401c7fbf049add21c0a78a2630dac"
      previous_bytes: 4475454
      backout_file: "index.html.bak-0385"
      hosted_at: "deploy@89.117.21.105:/var/www/nordtronics/pocket-conquest-preview/index.html"
  - live_0_8:
      url: "https://nordtronics.io/pocket-conquest/"
      http: 200
      md5: "f39b193b423408d7c1c7218d82d5f3cc"
      bytes: 2338238
      unchanged: true
  - files:
      - "pocket-conquest-page/index.html"
      - "pocket-conquest-page/tests/proof_0385_bot.py"
  - tests:
      new: >-
        tests/proof_0385_bot.py -- 20 checks, 0 FAIL. 40 games per pairing on the
        declared seed set (7x7 seeds 8000+/9000+/11000+/13000+/15000+, 8x8 seeds
        17000+/19000+), fog on, ply cap 80.
      existing: >-
        909 checks across 13 suites, 0 FAIL (run_regressions_0384.sh, all 13 rc=0);
        proof_0371_bot_deadlock.py 3 checks, 0 FAIL (10/10 pre-fix stall seeds
        resolve, 0 abandoned stacks).
      suites: >-
        engine 34, undo 47, validation 24, board 50, sheet0380 136, icons 26,
        merge 52, shell0375 32, picks 26, shell0381 98, fullviewport0382 102,
        compact0383 150, frosted0384 132
  - evidence:
      - "mailbox/files/0385/suite-0385-bot.log"
      - "mailbox/files/0385/suite-0371-deadlock.log"
      - "mailbox/files/0385/suite-engine.log + the other 12 suite logs"
      - "mailbox/files/0385/preview-md5.txt"
      - "mailbox/files/0385/served-check.log"
  - peer_review:
      reviewer: "Nova (crew pane t42, copilot)"
      first_pass: "FIX -- 1 BLOCKER (fog leak: neighbour scoring used owner/terrain without isRevealed), 1 MAJOR (emergency builds ignored the garrison) -- both fixed in 5d9208e"
      second_pass: "SHIP -- all three items (BLOCKER, MAJOR, NIT) cleared on the 571345d..5d9208e delta"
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
  rates_used: "not applied: the cron harness does not expose per-call usage objects to the run"
  cost_usd: unknown
notes: >-
  Normal is now the driven commander. Four drives, all measured: expansion (an
  unclaimed revealed town within 7 taxicab tiles is a standing target and the
  nearest stack walks to it), spend (build until gold < 5; the only legal bank is
  the shortfall to the next planned tech when that shortfall is <= one turn of
  income), pressure (attack only with a strict numeric edge, towns/capitals
  weighted), recovery (a stronghold a revealed stack can take next turn is
  garrisoned first; while behind on income, only Banking may hold gold). No
  engine, income, cost or handicap change: the snowball is untouched.
  AUDIT, named rules: the old commander had no expansion term at all -- it moved
  stacks toward the enemy capital and only claimed whatever the funnel crossed.
  It also had no spend policy: builds went to the single site nearest that
  capital, one army per loop. MEASURED CORRECTION, declared: the baselines sims
  (legacy vs legacy, same 40 seeds) do NOT show a standing gold-hoard --
  legacy's median banked gold at turn 8 is 2.0g with 0.5% idle-gold turns, the
  same spend discipline as the driven bot (2.0g, 0.1%). What legacy actually
  loses is tempo: its median tiles at turn 8 are 13.0 against the driven bot's
  16.0 (16.0 vs 13.0 on the same seeds), because every build lands on the one
  site nearest the enemy capital and expansion is a side effect of the funnel.
  Stephen's 25g turn is real but situational: on seed 7101 the legacy seat banks
  13g at t5 and 12g at t8 with only 10 armies, against the driven seat's 4g /
  2g and 32 armies. So the audit names the expansion term -- not the income
  formula and not a hoarding rule -- as the defect, and the drives are justified
  by tiles (13 -> 16), armies, and the mirror (28/40 = 70%; 8x8 32/40 = 80%).
  Medians: tiles at turn 3 driven 5.0 vs legacy 5.0 (opening pace unchanged, as
  designed -- the drives bite once there is surplus to spend). Seat symmetry
  17.0/17 tiles at t8, no seat stalls. Spend bar met at 2g / 0.1% idle.
  Tier separation preserved: Advanced 62.5% over driven Normal, Noob 12.5%,
  Advanced-vs-Advanced seat split 47.5/52.5.
  Targeted fixes, scripted: emergency build at a snipe-able capital (1 -> 2
  armies, no tech bought, 0 gold left on tech); winning-trade assault takes the
  town; tech deferred under threat (armies 3 -> 6, techs 0 -> 0). Fog honesty is
  probed both ways: an unrevealed town is never taken and an unrevealed adjacent
  stack triggers no emergency build, while the revealed cases do both. Nova's
  first pass caught a real fog leak in the new move scoring (fixed with
  isRevealed gates) and an emergency-build loop that ignored the tile's garrison
  (fixed by botHold = armies + town militia); second pass SHIP.
  DEVIATIONS, declared: (1) Noob keeps its pre-0385 body -- it shares the same
  economic primitives at deliberately degraded quality (random build site, 0.5
  wander, attack margin 2), which is what keeps it reading as easy rather than
  broken, and it measures 12.5% against driven Normal; (2) Advanced was NOT
  refactored onto the new helpers: it already carries stronger versions of all
  four drives (strikeCandidate = pressure, townTargets = expansion,
  buildOne/buildRest = spend, homeGuard = recovery), and rewriting 0362/0369's
  calibrated body would have risked the tier separation this task has to
  preserve -- that separation is re-measured instead; (3) the task's "25 gold
  banked at turn 8" was not reproducible as a standing rate in the frontier
  sims: legacy's hoarding is opportunistic (seed 7101's 13g at t5, 12g at t8),
  and the reply states the mechanism rather than the single-game number; (4)
  the harness prints SMOKE RUN and does not judge win-rate bars below n=40 --
  a reviewer's n=10 run had two red bars that were sampling noise, and the
  harness now says so itself; (5) the preview was deployed twice (571345d, then
  the 5d9208e review fix) and the final deploy was re-verified by independent
  curl; (6) pocket-conquest-page/proof-logs is git-ignored, so the raw logs are
  committed under mailbox/files/0385/ in this repo instead.
---

# 0385 — bot motivation: four drives, measured

## What changed

`aiNormalTurn` now dispatches: `NORMAL_LEGACY[side]` plays the pre-0385 body
(kept byte-for-byte as `aiNormalTurnLegacy`, the mirror's control seat), and the
default is `aiNormalDrivenTurn`. The UI never sets the flag.

| drive | rule (declared) |
|---|---|
| expansion | a revealed, unclaimed town within `NRM.expandRange = 7` tiles is a standing target scored `income x 9 - distance x 2`; the nearest stack steps to it and claims the plains it crosses |
| spend | build until gold < `ARMY_COST` (5); the only bank is the shortfall to the next planned tech, held only when it is ≤ one turn of income |
| pressure | attack when `myCount + support + siege > defense + 1`; towns weighted 6, capitals 12, and the weakest defence preferred |
| recovery | `botThreats` compares the strongest revealed adjacent stack against `botHold` (armies + town militia); a threatened stronghold is built at before anything else, and while behind on income only Banking may hold gold |

No engine change: no income, cost, handicap, or assault-rule edit.

## Audit — the rules responsible for the stall

- **Slow opening expansion:** `aiNormalTurnLegacy` has no expansion term. It
  funnels stacks at `foeCapitalKnown(side)` (or explores while the capital is
  fogged) and claims only tiles the funnel happens to cross. On a 7x7 board with
  contact six tiles away that is one claimed tile per stack per turn, at best.
- **Gold hoarding — measured, and narrower than the ticket assumed:** builds go
  one army at a time to `sites.sort(... manhattan(site, goal))`, i.e. always the
  stronghold nearest the enemy capital, so the *income engine* never compounds:
  a town taken late cannot pay for armies that were all placed at home. Over 40
  legacy-vs-legacy games on the declared seeds the median banked gold at turn 8
  is 2.0g (0.5% idle-gold turns), so the old bot is not a systematic hoarder --
  the 25g turn Stephen photographed is situational (seed 7101 reproduces it:
  12g banked at t8 with 10 armies). What the sims do show systematically is the
  tempo cost of the missing expansion term: 13.0 median tiles at turn 8 against
  16.0. The income formula is not implicated (2.3 vs 2.4 gold/tile in Stephen's
  game and the same in the sims).

## Baseline vs new (7x7, fog on, 40 games, declared seeds)

| metric | legacy Normal | driven Normal | bar |
|---|---|---|---|
| median banked gold, turn 8 | 2.0g | **2.0g** | ≤ 10g |
| idle-gold turns | 0.5% | **1 / 1104 = 0.1%** | < 10% |
| median tiles, turn 3 | 5.0 | 5.0 | — |
| median tiles, turn 8 | 13.0 | **16.0** | — |
| tiles at t8 by seat | — | nord 17.0 / ember 17.0 | within 15% |
| competence mirror (driven vs legacy, same seeds, seats alternated) | — | **28/40 = 70%** | ≥ 60% |
| 8x8 mirror | — | **32/40 = 80%** | ≥ 60% |

Exemplar trajectories (seed 7101, driven seat ember):

| turn | driven (t/a/g) | legacy (t/a/g) |
|---|---|---|
| t3 | 6 / 12 / 3g | 4 / 3 / 2g |
| t5 | 11 / 17 / 4g | 8 / 3 / 13g |
| t8 | 22 / 32 / 2g | 9 / 10 / 12g |

The legacy row is Stephen's screenshot shape: expanded a little, banked gold,
built almost nothing.

## Tier separation

| pairing | result | bar |
|---|---|---|
| Advanced vs driven Normal | **62.5%** | ≥ 60% |
| Noob vs driven Normal | **12.5%** | ≤ 40% |
| Advanced vs Advanced seat split | 47.5 / 52.5 | no seat > 65% |
| 8x8 games unfinished at the 80-ply cap | 0 / 40 | none |

## Targeted fixes (scripted, E suite)

| fix | probe | result |
|---|---|---|
| emergency build at a snipe-able capital | capital 1 army, revealed enemy stack 6 adjacent, 12g | capital 1 → 2 armies, 10g spent on armies, no tech |
| winning-trade assault | ember stack 6 next to a nord town at defence 2 | town taken |
| tech deferral under threat | 20g, stronghold threatened | techs 0 → 0, armies 3 → 6, 15g spent |
| fog honesty | unrevealed town / unrevealed adjacent stack | town not taken, no emergency build; both fire when revealed |

## Regressions

13 suites, 909 checks, 0 FAIL (engine 34, undo 47, validation 24, board 50,
sheet0380 136, icons 26, merge 52, shell0375 32, picks 26, shell0381 98,
fullviewport0382 102, compact0383 150, frosted0384 132). 0371 deadlock suite:
3/3 (10/10 pre-fix stall seeds resolve, max 28 plies, 0 abandoned stacks).
Live 0.8 md5 unchanged (`f39b193b…`, 2 338 238 B).

## Peer review (Nova)

First pass: **FIX** — 1 BLOCKER (neighbour scoring used `owner`/`terrain`
without an `isRevealed` gate) and 1 MAJOR (emergency builds ignored the
stronghold's own garrison, so a held town could eat the build budget). Both
fixed in `5d9208e`; the fog gates are now on both the expansion and funnel steps,
and `botHold()` adds armies + town militia to the threat estimate. Second pass
over the delta: **SHIP**, all three items (including the harness NIT) cleared.

Stephen's playtest still gates close — the question this reply answers is
whether the bot plays with intent, not whether it feels right on the phone.

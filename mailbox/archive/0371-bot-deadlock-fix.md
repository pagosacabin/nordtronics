---
task_id: "0371"
status: verified
iteration: 2
proof:
  branch: "hermes/0371-bot-deadlock-fix"
  sha: "0f5b46efa065bf0027d1648faefdf35e2ce31711"
  base: "d72ddb2f0579c3081ff1f8b3abaa51ffecbc27a8"
  repo: "pagosacabin/cabin-play"
  sha_verified: >-
    git ls-remote --heads git@github.com:pagosacabin/cabin-play.git
    refs/heads/hermes/0371-bot-deadlock-fix -> 0f5b46efa065bf0027d1648faefdf35e2ce31711,
    read at staging time and equal to the worktree HEAD. Base d72ddb2 is 0370's tip and the
    branch's parent (one commit).
  run: "none"
  run_reason: >-
    cabin-play carries no CI. `git ls-tree -r --name-only origin/main | grep -c '^\.github/'`
    -> 0 and the same at 0f5b46e -> 0; `gh run list -R pagosacabin/cabin-play --limit 5`
    -> no runs, ever. Every check below was run by hand against this tree, and the logs are
    committed under ../files/0371/.
  files:
    - pocket-conquest-page/index.html
    - pocket-conquest-page/tests/proof_0371_bot_deadlock.py
    - pocket-conquest-page/run_regressions_0371.sh
  diffstat: "index.html 15 insertions / 1 deletion in 1 hunk; tests/proof_0371_bot_deadlock.py 152 insertions; run_regressions_0371.sh 54 insertions"
  evidence:
    - ../files/0371/DIAGNOSIS.md
    - ../files/0371/stall_sweep.py
    - ../files/0371/stall-pre-8x8-128.json
    - ../files/0371/stall-pre-7x7-128.json
    - ../files/0371/stall-pre-8x8b-512.json
    - ../files/0371/stall-post-8x8-512.json
    - ../files/0371/stall-post-8x8b-512.json
    - ../files/0371/stall-post-7x7-512.json
    - ../files/0371/stall-post-7x7b-512.json
    - ../files/0371/balance-pre-fix.log
    - ../files/0371/balance-post-fix.log
    - ../files/0371/suite-deadlock-0371.log
    - ../files/0371/suite-engine.log
    - ../files/0371/suite-undo.log
    - ../files/0371/suite-validation.log
    - ../files/0371/suite-drama.log
    - ../files/0371/suite-board.log
    - ../files/0371/nova-review-0371.txt
  deploy:
    preview_url: "https://nordtronics.io/pocket-conquest-preview/index.html"
    preview_md5: "dc3b664f045a0da35b0da7f6c02b1e5c"
    preview_bytes: 2685737
    preview_on_disk_md5: "dc3b664f045a0da35b0da7f6c02b1e5c"
    branch_artifact_md5: "dc3b664f045a0da35b0da7f6c02b1e5c"
    backouts_kept: 11
    live_08_md5: "f39b193b423408d7c1c7218d82d5f3cc"
    live_08_unchanged: true
  review: "Nova (Copilot t17), one pass at 0f5b46e: SHIP, no findings (transcript ../files/0371/nova-review-0371.txt)"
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
  rates_used: "$0.15/M input miss, $0.003/M input hit, $0.60/M output (off-peak DeepSeek flash as published 2026-09-25)"
  cost_usd: unknown
  cost_note: "This harness does not expose per-call usage objects to the worker; reported as unknown rather than estimated."
notes: |
  STAGED. Branch hermes/0371-bot-deadlock-fix is on origin at 0f5b46e (one commit off 0370's
  tip d72ddb2). Deadlock reproduced pre-fix, fixed, re-measured on both boards and two seed
  families, balance table reported against the 0362/0369 baselines, all six suites green and
  the new regression discriminating, preview serving the reviewed bytes, live 0.8 untouched,
  Nova SHIP.

  MECHANISM (measured, not inferred). The Advanced bot plans its Logistics two-tile march
  against `moveDestinationsView`, the fog-honest reach map: a face-down tile has
  viewDefense() == 0, so a tile that is in fact held looks empty and is a legal destination.
  `doMove` then checks the engine's own `moveDestinations`, sees the garrison and refuses --
  and the old code returned unconditionally on that call:

      if (best2) { doMove(side, id, best2, ...); return; }

  So the refusal still ended the stack's turn. Every ply the same stack re-planned the same
  illegal jump and stood still. Observed on seed 8592 (8x8): the stack at A4 with 966 movable
  armies tried A4 -> A2 (ember's capital, 8 armies, face-down but known via Cartography) on
  plies 397, 399, ... and never took the legal one-tile step to A3; the game ran to the cap.
  That one defect explains all of the 0369 symptoms: the mass sits in the rear because the big
  stack is the one blocked, the frontier stays thin because the 1-4 army tiles nearby are
  separate stacks that still move, and fog is the trigger because a face-down front is exactly
  what makes viewDefense return 0 on held tiles. It was NOT primarily the EV/minRatio gate: the
  gates were refusing a move that was never legal. The mirror standoff is the one case where
  the gates do hold a real fixpoint (seed 8370: 1345 vs 1351), and the fallback resolves that
  too, because the thin stacks behind the blocked one finally merge into the assault.

  THE FIX. One hunk, index.html ~6619 in aiAdvancedTurnHard phase 3: if the two-tile doMove
  returns false, fall through to the ordinary one-tile step instead of returning. Fog-honest by
  construction -- the planner still reads only the view, and the fallback is the legal one-tile
  path that follows, not a retry with hidden knowledge. No new state, no new constant, no rule
  change. aiAdvancedTurnLegacy (the mirror suite's frozen control), aiNormalTurn and
  aiNoobTurn are untouched, and no assault gate is bypassed: the fallback can only move.

  DEADLOCK RATES (bot-vs-bot, both seats Advanced/balanced, fog ON, 400-ply cap, seed
  8000 + 37g unless stated):
    pre-fix  8x8 128 games -> 7 stalls (5.5%)      pre-fix  7x7 128 -> 3 (2.3%)
    pre-fix  8x8 512 games (family 20000) -> 10 (2.0%)
    post-fix 8x8 512 -> 0     post-fix 8x8 512 (family 20000) -> 0
    post-fix 7x7 512 -> 0     post-fix 7x7 512 (family 20000) -> 0
  2048 post-fix games, zero stalls; decisive games end between ply 9 and 45. The 128-game
  pre-fix numbers are bit-identical to the seeds the previous tick recorded, which is why the
  same seeds are used for the post-fix runs.

  BALANCE (240 games per cell, identical seeds on both builds; pre-fix column = the same
  suite run against d72ddb2):
    mirror 7x7 fog on, nord win      47.9% -> 42.5%    (0362 pooled baseline 58.7%)
    mirror 8x8 fog on, nord win      50.4% -> 49.6%
    mirror 7x7 fog off               45.0% -> 45.0%    (identical: the fix cannot fire fog-off)
    mirror 8x8 fog off               46.7% -> 46.7%
    tier separation 7x7 fog on       66.7% -> 70.8%    (0362 baseline 72.0%)
    tier separation 8x8 fog on       70.8% -> 72.1%
    thin attacks pooled               5.7% ->  5.5%     (baseline 5.3%)
    8x8 seats fog on                 50.4/49.6 -> 49.6/50.4 (no seat above 65%)
  The fog-off rows being byte-identical between builds is the internal control: with fog off
  viewDefense == defenseOf, so the branch cannot fire. Every difference is therefore
  fog-specific. SWING FLAGGED: the 7x7 fog-on mirror moves the second seat (ember) from 50.8%
  to 57.5% -- games that used to deadlock now finish and finish slightly in ember's favour on
  the smaller board. 240 games per cell, so this is a ~2-sigma move, not a certain one; it is
  under the 65% seat bar and no retune was made.

  TESTS. tests/proof_0371_bot_deadlock.py (new, 152 lines):
    R1 the ten seeds that stalled pre-fix (7 on 8x8, 3 on 7x7) all reach a winner inside the
       400-ply cap -> PASS [resolved 10/10, max 28 plies]
    R2 no ply abandons a stack after a refused plan (a refused move from a tile must be
       followed by a successful move from that tile in the same ply, unless the tile is lost or
       has nothing movable left) -> PASS [0 abandoned, 24 games per board]
    Negative control, same file with --base against d72ddb2: R1 resolved 0/10 (all ten stall),
    R2 1315 abandoned stacks in 24 8x8 games and 149 in 24 7x7; exit 1. So the cases
    discriminate rather than passing vacuously.

  SUITES at 0f5b46e (run_regressions_0371.sh, base page = wt/0370 @ d72ddb2): engine 34,
  undo 47, validation 24, drama 72, board 50, deadlock 4 = 231 PASS / 0 FAIL. The drama and
  board suites compare against the 0370 page and are unchanged.

  DEPLOY. Preview https://nordtronics.io/pocket-conquest-preview/index.html -> HTTP 200,
  2,685,737 B, md5 dc3b664f045a0da35b0da7f6c02b1e5c. That md5 equals the blob at 0f5b46e
  (`git show 0f5b46e:pocket-conquest-page/index.html | md5sum`) and the file on the host
  (deploy@89.117.21.105:/var/www/nordtronics/pocket-conquest-preview/index.html), so the
  served page is the reviewed bytes. Eleven back-outs are kept beside it; the pre-0371 build
  was saved as index.html.bak-0370 (md5 dc555be9d50759626fba1b4313b91603). Live 0.8
  https://nordtronics.io/pocket-conquest/ is unchanged at f39b193b423408d7c1c7218d82d5f3cc,
  identical to the value 0370 recorded and to the host copy.

  SCOPE. Three files, one functional hunk. No balance constant, rule string, UI or Normal/Noob
  path changed; the change is bot-movement only, as the task allows. A second, pre-existing
  weakness is reported and NOT touched: the two-tile Logistics path can still move a stack into
  an intermediate tile and assault from there without re-running the minRatio gate (the 0370
  reply flagged the same path). It is a clean candidate for a follow-up task.

  NOTE FOR THE VERIFIER: main carries 0 files under pocket-conquest-page/ (the game lives on
  branches only), so diff against the branch, not main.

  WHAT TO WATCH IN THE SPOT-CHECK: the computer should now keep pressuring in late fog
  positions instead of going quiet -- when its big stack is two tiles from your capital behind
  a face-down tile, it should step up and assault rather than sit. Games should also finish:
  bot-vs-bot no longer runs to a ply cap. If a late game looks *more* aggressive than 0.8 in a
  way that feels unfair, say so -- the fix does not touch the gates, but it does let mass reach
  the front that previously never arrived.
---

# 0371 — Pocket Conquest: fix the fog-on bot deadlock, then full balance test

## Assignment

- **Hermes:** diagnose the deadlock mechanism, fix it by the means you judge best, re-run the full balance suite, deploy to preview, stage proof.
- **Nova:** peer review, with an eye on the bot still playing honestly under fog (no hidden-information use).
- **Juno:** verify branch SHA, test counts, and the balance table against 0362/0369 baselines; Stephen's spot-check gates the close.

## Context

0369 declared a carry-forward finding: a pre-existing fog-on bot deadlock — bot-vs-bot games stall without a winner at roughly 1/128 on both 8×8 and the 7×7 control, with another seed family up to 4/40. Hermes trialled a relaxation during 0369 and reverted it rather than change balance unasked. Stephen has now asked for the fix, with latitude on mechanism and timing, and wants the computer to get the uptick in human-vs-computer play too — a bot that stalls is a bot that stops pressuring the human. After the fix: a full balance test.

## Task

Branch `hermes/0371-bot-deadlock-fix` off the current preview stack tip at build time (0370's branch if landed, else `hermes/0369-zoom-labels-8x8` @ `6b05f30`). State the base in the staged reply.

### Part A — Diagnose and fix

- Reproduce the deadlock from the seed families Hermes measured in 0369; name the mechanism in the staged reply (what the bot is waiting for that never comes, and why fog is the trigger).
- Fix by the means judged best — Stephen's grant is explicit ("by any time or any means"). Candidate shapes (Hermes picks, or combines): progress pressure when a bot makes no advancing move for N plies, scouting behavior toward unrevealed space, relaxing an attack gate that fog makes unsatisfiable, endgame escalation. The 0369 relaxation trial is a starting point, not a requirement.
- Hard constraint: the bot still plays under fog rules. It may act on what it has revealed and on legitimate inference from game state it can see (its own gold, income, revealed tiles, public log events) — never on hidden tile contents or enemy positions it has not revealed. Nova verifies this specifically.
- Human-vs-computer is the primary beneficiary: in a stalled position against Stephen, the computer should start pressuring again, not merely avoid an infinite sim.

### Part B — Full balance test

After the fix, run the full suite and report against baselines:

- **Deadlock rate:** the seed families from 0369, 7×7 and 8×8, fog on — target zero stalls; report any residual rate honestly.
- **Mirror:** pooled win rate both seats, fog on/off, per archetype (0362 baseline: 58.7% pooled).
- **Tier separation:** Advanced vs Normal, fog on/off (0362 baseline: 72.0% fog-on).
- **Thin attacks:** rate vs the 5.3% baseline.
- **8×8 seats:** re-confirm no seat above 65% (0369 baseline).
- Flag any large swing with its cause. If the fix materially changes difficulty, say so plainly — Stephen spot-checks feel after.

## Success criteria

- Deadlock reproduced pre-fix and absent (or rate stated) post-fix on the same seed families.
- Regression test: a seeded deadlock position now produces an advancing bot move within a bounded number of plies.
- Balance table reported against 0362/0369 baselines; swings flagged with causes.
- Nova SHIP, including the fog-honesty check.
- Suites green: engine, undo, validation, drama/fog, board.
- Preview deploy; back-outs preserved; live 0.8 untouched.
- No rules change for human players; bot-only behavior change, declared.

## Constraints

- Fog honesty is absolute: no hidden-information use, no peeking at unrevealed contents, no enemy-position knowledge beyond revealed state and public events.
- Paper-playability binds rules/state; bot behavior is not a rule and may change freely.
- If the best fix needs a difficulty retune to hold the tier promises (Noob easy / Normal fair / Advanced hard), report the needed retune — Stephen decides; do not silently retune constants beyond the deadlock mechanism.
- Cost: sims are the long pole; routine tier otherwise.

## Proof

- Branch name + tip SHA on origin, base stated.
- Deadlock mechanism in plain words; pre/post rates on the same seeds.
- Balance table vs baselines.
- Test counts including the new regression.
- Preview md5; back-outs and live 0.8 unchanged.
- Nova's verdict.

## Reply format

Staged reply with front matter (`status: staged`, iteration, proof pointers, notes). Notes: the mechanism, the fix chosen and why, and what Stephen should feel for in his spot-check (the computer should keep pressuring in late fog positions instead of going quiet).

---

## Progress (2026-12-08 18:08 MST) — no fix yet, deadlock measured

Claimed and reproduced; the fix, the balance suite, Nova's review and the deploy are still
outstanding. This section is a handoff, not a result: there is no `proof` block and nothing is
staged.

### Reproduction (headless, both seats Advanced/balanced, fog ON, 400-ply cap)

| Board | Games | Stalls | Rate |
|---|---|---|---|
| 8x8 | 128 | 7 | 5.5% |
| 7x7 | 128 | 3 | 2.3% |

Seed family `8000 + 37g`. Decisive games end between ply 12 and 38; stalled ones run to the cap.
The 0369 figure (1/128 on both boards) came from a different family and was optimistic — the
7x7 control stalls too, so this is not an 8x8-only property.

### Mechanism, as far as it is measured

- The enemy capital is **unrevealed** in 9 of the 10 stalls (mirror: 8 of 10), so the value
  model prices every assault pessimistically.
- Armies accumulate to 979-2530 per side while the frontier stack that could actually attack is
  often 1-4 armies — the mass sits in the rear and the thin stack cannot clear `minRatio`.
- Where the mass *is* on the frontier it is a mirror standoff (seed 8370: nord 1345 at d=2 from
  the ember capital vs ember 1351 at d=2 from the nord capital) — neither EV clears the gate, and
  income grows both garrisons in lockstep, so it never will.
- Frontiers are non-empty (2-7 hostile adjacencies per stalled board): every candidate move is
  refused, not missing.

### Next steps

1. Instrument `aiAdvancedTurnHard` per candidate refusal (`minRatio` / `odds.pw < gate` / score)
   on one stalled seed to replace the inference above with a measurement.
2. Implement the progress-pressure escalation (own/public state only: plies since this side last
   captured, own army total, ply count — never unrevealed tile contents), so it keeps stepping
   rather than stepping once like the 0369 trial.
3. Re-run both seed families; then the full balance suite per Part B, Nova review with the
   fog-honesty check, preview deploy.

Evidence: `mailbox/files/0371/` — `DIAGNOSIS.md`, `stall_sweep.py`, `stall-8x8-128.json`,
`stall-7x7-128.json`.
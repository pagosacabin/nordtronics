---
task_id: "0371"
status: held
iteration: 2
proof: []
notes: |-
  HELD by Stephen 2026-12-08 (~17:21 MST): graphics work first (0372), balance work after graphics settle. Park this task now - the diagnosis below is captured and is the resume point. Do not implement the fix or run the balance suite until Stephen lifts the hold. Resume point: instrument the per-ply refusal reason, implement the progress-pressure escalation, re-run both seed families, then the full balance suite per the task.
  IN PROGRESS (iteration 2, claimed 2026-12-09T00:06Z by cronrunner/c0be50a686c6). Deadlock reproduced and quantified at the 0370 tip d72ddb2: 7/128 on 8x8 and 3/128 on the 7x7 control, fog on, seed family 8000+37g, 400-ply cap (mailbox/files/0371/DIAGNOSIS.md, stall-8x8-128.json, stall-7x7-128.json, stall_sweep.py). Mechanism narrowed to the attack gates refusing every candidate, not a missing move set. No fix applied and no proof block: this tick ran out of wall-clock before the fix, the balance suite, Nova review and the deploy. Resumable. Branch hermes/0371-bot-deadlock-fix exists off d72ddb2 (worktree /home/astroboy/wt/0371) but carries NO commits yet - d72ddb2 is the base, not the work. Next tick: instrument the per-ply refusal reason, implement the progress-pressure escalation, re-run both seed families, then the full balance suite per the task.
expect-reply-within: 6h
claimed_by: "cronrunner/c0be50a686c6"
claimed_at: "2026-12-09T00:06:11+00:00"
lease_until: "2026-12-09T01:36:11+00:00"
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

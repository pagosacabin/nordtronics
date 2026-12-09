---
task_id: "0371"
status: in_progress
iteration: 2
proof: []
notes: "Filed 2026-12-08 at Stephen's direction: the pre-existing fog-on bot deadlock Hermes declared in 0369 deserves a fix. Stephen's words: 'by any time or any means the computer game if it's like human versus computer the computer deserves the uptick on that and then we can do a full test to see how what the balance is after that just for testing purposes.' Latitude on mechanism and timing is his explicit grant."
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

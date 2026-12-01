---
task_id: "0302"
status: in_progress
iteration: 3
proof: []
notes: "Amended 2026-11-30 23:13: supersedes the 120-game smoke-test scope. The full balance-study harness below replaces it — 500-1000 matches, multiple AI personalities, full telemetry. The question is strategic balance, not just whether bots finish games."
expect-reply-within: 24h
claimed_by: "cronrunner/c0be50a686c6"
claimed_at: "2026-12-01T11:37:56+00:00"
lease_until: "2026-12-01T13:07:56+00:00"
---

# 0302 — Pocket Conquest: full balance-study simulation harness (500–1000 matches)

## Assignment

- Hermes routes the software step to Newton via Herdr; Copilot peer-review step on the finished work (reviewer, never the proof — open lane: measurement only, generic review). Juno verifies.

## Context

- An outside simulation (rush bot both sides, 120 games per setup, wedged games excluded) measured Nordhold winning 67–69% under current rules, and 54–61% when Ember starts with +5 gold. Games ended around turn 15–16. The measurer could not tell how much of the edge comes from moving first and how much from the fixed hills and towns being asymmetric, because the sides were never swapped on the map.
- That measurement ran on the buggy engine: ~10–14% of games wedged (see 0300, the barbarian-occupied-town bug), and the wedged games were excluded from the win rate. The numbers must be re-measured on the fixed engine — and 120 games of one bot is a smoke test, not a basis for game-design decisions.
- **Sequence this after 0300 lands.** Build on the branch 0300 lands on, so the harness runs on the fixed engine.

## Task

Build a proper simulation harness on the fixed engine and run a full balance study:

1. **Scale:** 500–1,000 randomized matches (randomized board layouts per the v1.1 placement rules, randomized starting positions within them).
2. **Side swapping:** both sides swap starting positions, so move order can be separated from map asymmetry.
3. **Baseline strategy:** reproduce the page's built-in computer strategy for both players as the baseline personality.
4. **Multiple AI personalities:** at least a rush bot (builds, advances toward the enemy capital, attacks only when it clearly outnumbers), a turtling bot (defensive, holds towns, attacks only with overwhelming force), a tech-focused bot (prioritizes research), and a treasure-hunting bot (prioritizes claiming treasures). Every personality plays every other personality, both sides, both starting positions.
5. **Telemetry per setup:** win rates, average game duration (turns), combat losses, town ownership over time, technology adoption (which techs, when), treasure collection. Wedged games counted separately, never silently excluded.
6. **Detection:** stalemates (games that stall past a turn bound — report the bound used and how many hit it) and dominant strategies (any personality or line that wins far above the rest across matchups).
7. Report the balance verdict: whether Pocket Conquest is strategically balanced, what (if anything) is lopsided — including whether the +5 gold for Ember, the tech-tree shape, and the turn-cap idea are warranted — with the numbers behind each call.

## Success criteria

- One branch pushed to origin (harness + results); its SHA is reported.
- 500–1,000 matches run; win rates, durations, losses, town ownership, tech adoption, and treasure collection reported per setup; side-swap numbers reported separately from move-order numbers; stalemate counts and any dominant strategy named with evidence.
- No rules changes — measurement only. No change to main or the live v1.0 page/bridge.
- Copilot review step done or declared (substitute reviewer named if Copilot is unavailable).

## Constraints

- Cost: DeepSeek flash, thinking disabled. No new paid services.
- Secrets never go in task files or staged replies.
- Do not merge anything into main. Do not deploy anything.

## Proof

- The staged reply plus evidence in `mailbox/files/0302/` (the harness script, the results log with all setups and telemetry, review disposition).

## Reply format

- Staged reply: the branch + SHA, the headline numbers (win rates by personality and starting position, durations, stalemates, dominant strategies), and the balance verdict with recommendations on +5 gold, the tech tree, and the turn cap.

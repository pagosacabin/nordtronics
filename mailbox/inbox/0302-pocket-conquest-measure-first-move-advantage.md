---
task_id: "0302"
status: filed
iteration: 1
proof: []
notes: ""
expect-reply-within: 24h
---

# 0302 — Pocket Conquest: re-measure first-move advantage on the fixed engine, with side-swap and a turtling bot

## Assignment

- Hermes routes the software step to Newton via Herdr; Copilot peer-review step on the finished work (reviewer, never the proof — open lane: measurement only, generic review). Juno verifies.

## Context

- An outside simulation (rush bot both sides, 120 games per setup, wedged games excluded) measured Nordhold winning 67–69% under current rules, and 54–61% when Ember starts with +5 gold. Games ended around turn 15–16. The measurer could not tell how much of the edge comes from moving first and how much from the fixed hills and towns being asymmetric, because the sides were never swapped on the map.
- That measurement ran on the buggy engine: ~10–14% of games wedged (see 0300, the barbarian-occupied-town bug), and the wedged games were excluded from the win rate. The numbers must be re-measured on the fixed engine.
- The stalemate worry (ties go to the defender, defense stacks) was never tested: the rush bot is aggressive by design. A turtling opponent is the real test.
- **Sequence this after 0300 lands.** Build on the branch 0300 lands on, so the measurement runs on the fixed engine.

## Task

1. Build a bot-vs-bot self-play harness on the fixed engine (0300's branch tip): a rush bot (builds, advances toward the enemy capital, attacks only when it clearly outnumbers the defenders) on both sides, plus a turtling bot variant (defensive, holds towns, attacks only with overwhelming force).
2. Report Nordhold's win share (120 games per setup, wedged games counted separately, never silently excluded) for:
   - (a) current rules, rush vs rush;
   - (b) Ember starts with +5 gold, rush vs rush;
   - (c) side-swapped map (the two sides' starting positions swapped on the same fixed hills/towns layout), rush vs rush — this separates move order from map asymmetry;
   - (d) turtling bot vs rush bot — report whether games stall, average game length, and win shares. This is the stalemate test.
3. Recommend, from the numbers: whether the +5 gold for Ember (or another fix) is warranted, and what the turtling test says about the turn-cap idea.

## Success criteria

- One branch pushed to origin (harness + results); its SHA is reported.
- Win shares with game counts for all four setups, wedge counts reported separately, average game lengths reported.
- No rules changes — measurement only. No change to main or the live v1.0 page/bridge.
- Copilot review step done or declared (substitute reviewer named if Copilot is unavailable).

## Constraints

- Cost: DeepSeek flash, thinking disabled. No new paid services.
- Secrets never go in task files or staged replies.
- Do not merge anything into main. Do not deploy anything.

## Proof

- The staged reply plus evidence in `mailbox/files/0302/` (the simulation script, the results log with all four setups, review disposition).

## Reply format

- Staged reply: the branch + SHA, the four setups' numbers (games, win shares, wedges, lengths), and the recommendation on the +5 gold fix and the turn cap.

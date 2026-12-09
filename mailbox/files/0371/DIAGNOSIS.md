# 0371 — the fog-on bot deadlock: measured mechanism, fix, and re-measure

Harness: `stall_sweep.py` (this directory), Playwright/Chromium, page served from the worktree.
Bot-vs-bot, both seats Advanced/balanced, fog ON, seed family `8000 + 37g`, 400-ply cap.

    /usr/bin/python3 stall_sweep.py 8 8 128 400 8000 out.json
    # PAGE_DIR selects the build (default /home/astroboy/wt/0371/pocket-conquest-page)

## Mechanism (measured, not inferred)

The Advanced bot plans its Logistics two-tile march against **`moveDestinationsView`**, the
fog-honest reach map: a face-down tile has `viewDefense() == 0`, so a tile that is in fact held
looks empty and is a legal two-tile destination. `doMove` then checks the engine's own
`moveDestinations`, which does see the garrison, and refuses. The old code was:

    if (best2) { doMove(side, id, best2, ...); return; }

so the refusal still ended the stack's turn. Every ply the same stack re-planned the same
illegal jump and stood still. Observed on seed 8592 (8×8): the stack at A4 with 966 movable
armies tried `A4 → A2` (ember's capital, 8 armies, unrevealed but known via Cartography) on
plies 397, 399, ... — `doMove` returned false, the stack never took the legal one-tile step to
A3, and the game ran to the 400-ply cap. Pre-fix `R2` counts **1315 such abandoned stacks in
24 8×8 games**.

That single defect explains every symptom the 0369 note listed:

- **Mass in the rear, thin frontier** — the big stack is the one that keeps planning the jump;
  the 1–4 army tiles nearby are separate stacks that still move.
- **Unrevealed enemy capital in 9 of 10 stalls** — with the capital face-down the whole front is
  face-down, which is exactly what makes `viewDefense` return 0 on held tiles.
- **Mirror standoff** — both sides block on the same rule; income grows both stacks so nothing
  about the position ever changes.
- **7×7 stalls too** — the bug is not an 8×8 property (the 0369 note's 1/128 was a different,
  optimistic seed family).

It is *not* primarily the EV/`minRatio` gate: the gates were refusing a move that was never
legal in the first place. Where the mass really is adjacent to the enemy capital the gates do
hold a genuine standoff (seed 8370), but after the fallback those positions resolve too, because
the thin stacks behind the blocked one finally merge into the assault.

## Fix

One hunk, `index.html` ~6619, `aiAdvancedTurnHard` phase 3:

    if (best2 && doMove(side, id, best2, ...)) return;
    // refused (a hidden garrison): fall through to the ordinary one-tile path
    t = S.tiles[id]; if (!t || t.owner !== side) return;
    myCount = movable(t); if (myCount <= 0) return;

Fog-honest by construction: the planner still reads only the view, and the fallback is the
ordinary one-tile step that follows — no retry with hidden knowledge, no new state, no rule
change, no new constant. `aiAdvancedTurnLegacy` (the mirror suite's frozen control),
`aiNormalTurn` and `aiNoobTurn` are untouched. No assault gate is bypassed: the fallback can
only move, and it lands in the same step/attack-avoidance logic every other stack uses.

## Rates

| Build | Board | Games | Stalls | Rate |
|---|---|---|---|---|
| pre-fix (d72ddb2) | 8×8 | 128 | 7 | 5.5% |
| pre-fix (d72ddb2) | 7×7 | 128 | 3 | 2.3% |
| pre-fix (d72ddb2) | 8×8 | 512 (family 20000) | 10 | 2.0% |
| **post-fix** | 8×8 | 512 | **0** | 0% |
| **post-fix** | 8×8 | 512 (family 20000) | **0** | 0% |
| **post-fix** | 7×7 | 512 | **0** | 0% |
| **post-fix** | 7×7 | 512 (family 20000) | **0** | 0% |

2048 post-fix games, zero stalls; decisive games end between ply 9 and ply 45. Raw JSON in this
directory (`stall-pre-*`, `stall-post-*`).

## Balance (240 games per config, identical seeds on both builds)

`balance-pre-fix.log` / `balance-post-fix.log`.

| Metric | pre-fix | post-fix | 0362/0369 baseline |
|---|---|---|---|
| Mirror 7×7 fog on (nord win) | 47.9% | 42.5% | 58.7% pooled (0362) |
| Mirror 8×8 fog on (nord win) | 50.4% | 49.6% | — |
| Mirror 7×7 fog off | 45.0% | 45.0% | — |
| Mirror 8×8 fog off | 46.7% | 46.7% | — |
| Tier sep 7×7 fog on | 66.7% | 70.8% | 72.0% |
| Tier sep 8×8 fog on | 70.8% | 72.1% | — |
| Thin attacks (pooled) | 5.7% | 5.5% | 5.3% |
| 8×8 seats (fog on) | 50.4 / 49.6 | 49.6 / 50.4 | no seat > 65% |

The fog-off rows are byte-identical between builds, which is the internal control: with fog off
`viewDefense == defenseOf`, so the fix cannot fire. Every difference is therefore fog-specific.

Swing to flag: 7×7 fog-on mirror moves 2nd-seat (ember) from 50.8% to 57.5%. Direction: games
that used to deadlock now finish, and they finish slightly in ember's favour on the smaller
board. 240 games per cell, so ±3 pts is noise and this is a ~2σ move. No seat exceeds the 65%
bar; no retune was made.

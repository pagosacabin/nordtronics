# 0371 — deadlock reproduction, measured at the 0370 tip (d72ddb2)

Harness: `stall_sweep.py` (this directory). Bot-vs-bot, both seats Advanced/balanced,
fog ON, seed family `8000 + 37g`, 400-ply cap, headless Chromium (Playwright), page served
from `/home/astroboy/wt/0371/pocket-conquest-page`. Reproduce with:

    /usr/bin/python3 stall_sweep.py 8 8 128 400 8000 out.json

## Rates at the pre-fix tip

| Board | Games | Stalls | Rate |
|---|---|---|---|
| 8x8 | 128 | 7 | 5.5% (1 in 18) |
| 7x7 | 128 | 3 | 2.3% (1 in 43) |

Decisive games finish between ply 12 and ply 38 on both boards. Stalled games run to the
400-ply cap with no winner. So the 0369 note ("8x8 1/128, 7x7 control 1/128") was a
different seed family and an optimistic sample; on this family the 8x8 rate is 7/128 and the
7x7 control stalls too — the deadlock is not an 8x8-only property.

## What every stalled position has in common

1. **The enemy capital is unrevealed.** `isRevealed(nord, emberCapital)` was false in 9 of the
   10 stalls (only seed 12329 had it revealed); the mirror is false on the ember side in 8 of 10.
2. **Armies pile up faster than they are spent.** Totals at the cap: 979-2530 per side, while
   the largest stack adjacent to the enemy capital is often 1-4 armies (seeds 8592, 9665,
   10849, 11293, 12255, 12329) — the mass is in the rear and the thin frontier stack cannot
   clear the attack gate.
3. **Where the mass is on the frontier, it is a mirror standoff.** Seed 8370: nord 1345 at H4
   (d=2 from the ember capital) vs ember 1351 at G5 (d=2 from the nord capital). Neither side's
   expected value clears the gate against a garrison of the same size, and income only makes
   both sides bigger, so the gate never clears.
4. **Frontiers exist and are not empty** (2-7 hostile adjacencies per stalled board), so this is
   not "no legal move" — it is every candidate move being refused by the attack gates.

## Inference (not yet proven)

The adaptive funnel (`foeCapitalKnown` + nearest stack within 3) does fire in the mirror cases
(seed 8370: d=2), so the deadlock is not simply "no funnel". The refusal is in the EV /
`minRatio` gates, which cannot be satisfied while the defender's garrison grows at the same
rate as the attacker's stack. Fog is the trigger because the capital's garrison and the tile
contents are unknown, so the value model prices the assault pessimistically and there is no
alternative target worth taking.

Next step (a few minutes of work): instrument `aiAdvancedTurnHard` to log, per ply, the reason
each candidate was refused (`minRatio`, `odds.pw < gate`, `score`), on one stalled seed, to turn
the inference above into a measured statement.

## Candidate fix (not applied)

A **progress-pressure escalation** that reads only own/public state — the side's own ply count,
its own army total, and the plies since it last captured a tile — and, after N plies without a
capture, progressively lowers the ratio gate for targets it can already see (never for
unrevealed tiles). That is fog-honest by construction: no hidden tile contents or enemy
positions enter the decision. The 0369 trial (gate 4 -> 3) is a weaker version of the same idea
and was worth 4 -> 3 stalls on that family; the escalation has to keep moving, not step once.

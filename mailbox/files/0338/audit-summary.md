# 0338 audit summary — fog-off must reproduce the 0332 page

Branch `hermes/0338-fogoff-fix` @ 6c092b9 (one commit on `hermes/0335-capital-fog` @ 89f9781).
Repo `pagosacabin/cabin-play`. One file changed: `pocket-conquest-page/index.html`.

## The defect, as measured (not as specified)

Juno's report was right that fog-off games diverge from the 0332 page, and right that
`isRevealed()` has no fog-off short-circuit. But the short-circuit is **not** the cause:
in a fog-off game `S.fog` is `null`, so `isRevealed()` already answers `true` for every tile.

The cause is the research plan. 0335 inserted `cartography` into every archetype's
`ARCH[*].research` order (second for economist/balanced, third for explorer/conqueror) and
gated the *purchase* in `canResearch()` with `capsFogInPlay()`. `techPriority()` in
`aiAdvancedTurn()` walks that order and returns the first tech the side does not own —
without asking whether it can ever be researched. With fog off, once Banking was owned the
priority became Cartography: `prioReserve`/`noLeapfrog` then held gold for a tech that
`canResearch()` refuses forever, and `researchOne()` returned `false` every turn. Measured
on seed 20261209 (ember Advanced-Economist vs nord Normal): the first divergence is at
ember ply 10 — gold equal at 30/4, but the base page's Ember had Banking **+ Fortification**
and the branch's Ember only Banking, so its stack behaviour and the game length changed
(ply 17 vs 15 in Juno's run; 15 vs 13 in this harness on the same seed).

## The fix

1. `researchPlan()` — the archetype's order filtered by game: `cartography` is dropped when
   `capsFogInPlay()` is false. Used by `techPriority()` and `researchOne()`. With fog off the
   plan is byte-for-byte the 0332 order, so the reserve/no-leapfrog arithmetic is identical.
2. `isRevealed()` short-circuits to `true` when `S.fogOn === false`. This is the invariant
   Juno asked for and 0331 documented; it is defensive (no reachable state currently holds
   sets while the flag is off) and it cannot change fog-ON play.

## Proof

`proof_0338.py` (54 games: 6 seeds × Normal-vs-Normal, Advanced(4 archetypes)-vs-Normal and
Normal-vs-Advanced(4 archetypes), each game played to completion on the fixed page, the 0332
page and the pre-fix tip):

| check | result |
|---|---|
| A1 fog-off play identical to the 0332 page | 54/54 games (winner, ply, and every tile/army/militia/gold field) |
| A2 only encode delta is the additive `techs` field | 54/54 |
| A3 negative control (pre-fix tip 89f9781) fails the same comparison | 34/54 games diverge |
| B1 `fogOn=false` answers `isRevealed` true with sets present | PASS |
| B2 fog-ON control for the same tile | not revealed (not a blanket true) |
| C1–C3 share-code roundtrip: fog-off decodes fog-off, research survives, cartography map survives | PASS |
| D1 no page errors | PASS |

The literal criterion ("encodeState identical") is unattainable and is reported as such:
0335 deliberately added the optional `techs` field so research travels in share codes (Juno
verified that roundtrip as PASS). Decoded state with that one field removed is identical on
all 54 games; the field itself is present on all 54, so the comparison is not vacuous.

Fog-ON regression — `proof_0335.py` re-run against the fixed page: **28/28 PASS**, poison
test 6/6 hidden-identical with the visible control still discriminating, and every audit
headline identical to the staged 0335 run (first-mover 45.0 % / 55.0 %, mean plies 23.0/20.4,
median 23/20, Cartography 100 % at median ply 5–9, discovery median turn 9).

Suites on the fixed page: `verify_taps` 42 PASS, `verify_splash` 27 PASS, `verify_moved`
51 PASS, `verify_personality` 45 PASS; all exit 0.

Copilot (pane t17, diff 89f9781..6c092b9): "No findings." **Verdict: SHIP**.

# 0335 audit summary (2026-12-02)

Branch `hermes/0335-capital-fog` @ 89f9781, base `hermes/0332-research-discipline` @ 3ce0e23.

## Harness

`proof_0335.py` drives the real page in Chromium (Playwright) plus the 0332 page
as a control server. 28 checks, all PASS; full output in `proof-0335-final.log`.

Poison test: with fog ON, six seeds; the foe capital is relocated to A7/G1 and,
separately, a hidden Ember stack is moved between two unrevealed tiles. Bot turn
decision (action log, tile ownership/army snapshots outside the poisoned tiles,
and the side's fog set) is identical in all six seeds. The same capital
relocation with the capital made visible DOES change decisions in 3 of 6 seeds,
so the test discriminates rather than passing vacuously.

## Paired audit (40 games per arm, same 40 seeds, both arms)

Nord = Advanced (archetype cycled economist/explorer/conqueror/balanced),
Ember = Normal. Baseline arm = the same game with both capitals added to both
fog sets (pre-0335 setup), everything else identical.

| metric | capital fog | visible-capital baseline |
|---|---|---|
| first-mover (Nord) win share | 45.0 % | 55.0 % |
| draw rate (ply cap 120) | 0 % | 0 % |
| mean game length (plies) | 23.0 | 20.4 |
| median game length | 23 | 20 |
| Advanced-vs-Normal separation (Nord win) | 45.0 % | 55.0 % |

Per archetype (capital fog arm), Advanced side only:

| archetype | games | Nord win % | Cartography bought | median buy ply | buyer win % |
|---|---|---|---|---|---|
| Economist | 10 | 30 | 100 % | 9 | 30 |
| Explorer | 10 | 70 | 100 % | 9 | 70 |
| Conqueror | 10 | 40 | 100 % | 5 | 40 |
| Balanced | 10 | 40 | 100 % | 9 | 40 |

Discovery (capital fog arm): Advanced median first knowledge of the foe capital
= ply 9 (range 5-19); Normal median = ply 12. Cartography is bought in 40/40
Advanced games and 38/40 Normal games (median ply 12).

## Reading

- First-mover share moves from 55 % to 45 % but stays inside the 45-55 % band;
  game length grows by ~2.6 plies. Both sides are symmetric (each starts
  ignorant of the other's capital), so the shift is small and does not read as a
  first-player advantage change.
- Cartography is close to mandatory at 10 gold: it is the cheapest knowledge
  purchase and both bots take it as soon as their identity tech is paid for.
  That is a balance signal for Juno/Stephen, not a bug -- the spec fixes the
  price at 10 g and the shipping decision is Juno's after Stephen's playtest.
  If preview play shows every game opening with the map, the lever is cost (15 g)
  or a free research slot only every other turn, not the reveal rule itself.
- Normal's fog-off path is untouched: the seeded fog-off share code is
  byte-identical to the 0332 page (check C4), and the existing verify suites
  (taps, splash, moved, personality) are all green on this branch.

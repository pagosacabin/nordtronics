# 0320 — difficulty levels: summary

Repo `pagosacabin/cabin-play`, branch `hermes/0320-difficulty`, base `hermes/0319-agent-fog-honesty`
@ `3ab23c2`, tip `ab13913`. One file changed: `pocket-conquest-page/index.html`.

## The setting

Settings → "Difficulty — vs Computer": Noob / Normal / Advanced buttons (`data-diff`,
`aria-pressed`), persisted under `pc-difficulty` in localStorage, default **Normal**.
`botDifficulty()` is read at the start of every bot turn, so a mid-game change lands on
the bot's next move. The Play screen's vs Computer card shows "Difficulty: <level>".
vs Juno, vs Agent and vs Friend are untouched.

## Levers

| Level | Lever | Constant |
|---|---|---|
| Noob | builds at a random owned stronghold | `NOOB_BUILD_RANDOM` |
| Noob | attacks only with a clear margin | `NOOB_ATTACK_MARGIN = 2` |
| Noob | wanders to a random legal neighbour half the time | `NOOB_WANDER = 0.5` |
| Normal | `aiNormalTurn` — the pre-0320 body, unedited | — |
| Advanced | weigh an owned town as a build site | `ADV_BUILD_TOWN_BONUS = 2` |
| Advanced | attacks at parity when support commits | `ADV_PARITY_ATTACK` |
| Advanced | prefers a winnable town/capital over a weaker plain | `ADV_ATTACK_TOWN_BONUS = 2` |
| Advanced | defends a threatened capital/owned town first | `ADV_DEFEND` |
| Advanced | claims an adjacent revealed treasure | `ADV_TREASURE` |
| Advanced | two-tile Logistics march to close distance | `ADV_LOGISTICS_TWO` |

No stat cheats: no level gets gold, armies, extra tech or better dice. Every target,
treasure and threat look is gated by `isRevealed` (the review pass closed three that
were not — see below).

## Results (from page-proofs.txt, 23 checks, RESULT: PASS)

- Noob random builds: over 40 seeded turns it built at 3 different sites; Normal built
  at the closest site in 10/10.
- Noob declines a 5-vs-4 assault (margin 1); Normal takes it.
- Advanced claims an adjacent revealed gold tile; Normal walks past it.
- Advanced marches two tiles (C4 → B3) with Logistics; Normal moves one tile (B4).
- Advanced reinforces a threatened town (G3) that Normal leaves for the funnel.
- Fog: none of the three levels attacks a face-down camp; Advanced does not treat a
  face-down enemy stack as a threat to its town.
- **Separation**: 100 headless matches, Advanced vs Noob, sides alternating —
  **Advanced won 77, draws 0**, average 24 plies. A 200-match run of the same policy
  gave 150/200 (75 %) — command in `sim200.py`.
- **Normal regression**: 20 seeded turns on this branch vs the pre-change page
  (`hermes/0319` tip `3ab23c2`) produce **byte-identical** board/gold/tech/winner JSON,
  20/20.
- Page suites `verify_splash`, `verify_moved`, `verify_personality`, `verify_taps`:
  all exit 0 on the branch page.

## Review

Copilot pane t17 (Copilot Fusion → MAI Code 2 Flash):
- pass 1 on `3ab23c2..d120b17`: **1 MAJOR** — Advanced defense and two-tile Logistics
  read unrevealed tile contents (threat scan, interpose step, destination filter).
  Verdict: FIX.
- fix commit `ab13913` gates all three on `isRevealed` (and adds
  `ADV_ATTACK_TOWN_BONUS`).
- pass 2 on `d120b17..ab13913`: all three confirmed gated, bonus confirmed. **Verdict: SHIP.**
  Transcripts in `copilot-review-t17.txt`.

## Named plainly

- Difficulty is vs Computer only, by design; the agent and bridge opponents are
  unchanged (the bridge/engine files are not in the diff).
- The separation run measures the policies headlessly with the page's own functions;
  it is not a human playtest, and the win rate moved from 74 % to 64 % to 77 % across
  the review iterations as fog gates were added — it is a real measurement of the
  shipped policy, not a tuned-for-the-number one.
- `aiTakeTurn(side, level)` gained parameters for the harness; `runComputerTurn` now
  passes `S.turn`. Live play always resolves the level from the persisted setting.

# 0319 — fog honesty: summary of what changed and how it was proved

Repo: `pagosacabin/cabin-play` (the game lives only on branches; `nordtronics` main
carries no `pocket-conquest-page/`), branch `hermes/0319-agent-fog-honesty`,
base `hermes/0315-splash-home` @ `2b1617d`, tip `3ab23c2`.

## The change (one file: `pocket-conquest-page/index.html`, +53/−10)

1. **Custom-agent payload masking.** `runAgentTurn()` now POSTs
   `statePayload("ember", { mask: true })`. `viewTile()` builds every unrevealed,
   non-own tile as the map draws it for that side:
   - `terrain` and `name` preserved (capitals/hills/plains are face-up per rules.md);
   - `treasure: null`, `camp: false`, `barbarians: 0`, `militia: 0`, `armies: 0`,
     `immobile/spent/ready/defenders: 0`, `owner: null`, plus `unrevealed: true`;
   - every revealed tile and every own tile travels complete.
   `statePayload(side)` with **no options is unchanged**, so the Juno bridge create
   (`statePayload("nord")`) and move (`statePayload("ember")`) payloads are
   byte-identical to the base revision.

2. **Legal list in view mode.** With `mask`, `legal.moves[].attack` is true only for
   revealed targets, and two-tile reach (Logistics) treats a face-down tile as
   passable/unknown (`moveDestinationsView`/`viewDefense`) instead of using its true
   defender to block the path. Without `mask`, `legalSummary` behaves exactly as
   before.

3. **Bot movement gate.** In `aiTakeTurn()`'s funnel the defender-avoidance early
   return is now `isAttackTarget(nt, side) && isRevealed(side, n)`. Attack selection
   (which already required `isRevealed`) and support logic are untouched.

4. **Docs.** Play → Agent pane and Settings → Custom agent now say the page POSTs
   *Ember's view of the game state, with fog applied*. The Docs screen carried no
   "full game state" claim (searched; the only two were these), so it needed no edit.

## Proofs (all re-runnable)

- `page-proofs.txt` — `proof_0319_page.py` output, **RESULT: PASS** (24 checks):
  - P1/P2: hidden camp+treasure, hidden enemy stack, revealed relic tile, own stack;
    legal `attack` flags; the true state still holds the camp.
  - P3: bridge create and move payloads **byte-identical** to base (`len 11583` and
    `11382` on both revisions).
  - B1: base revision never touches the unrevealed camp (it walks to F5 instead);
    new revision steps onto E6 and the assault resolves ("takes E6 with 20 armies").
  - B2: a revealed 40-stack is still avoided at both revisions.
  - B3: a revealed 1-stack is still attacked at both revisions.
  - D1: new wording present, "full game state" absent; base carried it twice.
  - R1: live Juno-mode roundtrip against the preview bridge (`/pocket-conquest-preview`):
    create → id, move → `T smithing`, `state.turn = "nord"`.
- `verify_*.log` — the four page suites (`verify_splash`, `verify_moved`,
  `verify_personality`, `verify_taps`) run against the branch page: all exit 0.
- `copilot-review-t17.txt` — Copilot review of `2b1617d..3ab23c2`: finding 1 "none",
  **Verdict: SHIP**.

## Named plainly

- The mask also clears `owner` on an unrevealed tile. The task lists contents and
  enemy army information; ownership of a face-down tile is information a player on
  that side does not have (the page draws only the coordinate), so it is masked too.
- In view mode a two-tile move over a hidden defender is *offered* by the legal list
  (the side cannot see the block) and the engine refuses it on apply — an honest
  attempt, not a silent advantage. It can cost the agent that action for the turn.
- The human page's own reach highlight still uses the true-state `moveDestinations`,
  so the *page* can still show a human a shorter two-tile reach around a hidden camp.
  Out of scope for 0319 (AI opponents) and left untouched.
- The payload still carries both gold totals and both tech lists: the page's
  scoreboard and tech bar show those to the human, so they are part of that side's
  view (and the docs say so).

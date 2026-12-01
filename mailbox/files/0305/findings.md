# 0305 — findings staged (engine + page), evidence

Two defects were found while verifying criterion 6 / criterion 3. Both are **pre-existing**:
the base revision `2269c82` shows them too. Neither is caused by the 0305 fix, and neither
was fixed here (the card scopes this task to the tap gate + the engine check; a behaviour
fix would be a rules change).

## F1 — engine: your OWN militia town is a fight target

`pocket_conquest._is_attack_target()` returns True for any town with `militia > 0`
regardless of owner, so:

- range 1: `M A1 A2 1` onto your own militia town is **legal** and `apply_move` resolves an
  **assault against your own militia** — the stack never reinforces, and the attacker takes
  losses in place.
  Evidence: `evidence-engine.log` — `is_legal=True, after apply A2 armies=0, A1 armies
  stays at the source`.
- range 2 (Logistics): the same tile is **excluded from `move_destinations`**, so an own
  town is not even offered as a two-tile reinforcement.

The page disagrees and behaves per the natural reading of the rules: `moveDestinations()`
allows an own town (`defenseOf(dt) > 0 && dt.owner !== side` is false for your own tile) and
`doMove` reinforces it. `verify_taps.py` case 9 proves the page path:
A1 (2 armies) → A3 own town (militia 2) leaves `A3 = {owner: nord, armies: 2, militia: 2}`
and no attack panel.

rules.md says a town "fights with its militia, not with the owner's stack" and that a
captured town "regrows under town growth" — so owned towns do carry militia, and the engine's
predicate will bite any stack sent to reinforce one.
Proposed follow-up: teach `_is_attack_target` that militia only defend against a side other
than the owner, and let an own town accept a reinforcing move at range 1 and 2.

## F2 — page: one stack can move twice in a single turn (pre-existing, exposed at range 2)

`doMove()` marks only the *destination's* armies immobile (`to.immobile += count`) and the
page keeps no per-tile `moved` flag, so the armies left at the source stay movable and
`onTileTap` re-selects the source. The docs on the page itself say "A stack that has moved or
fought cannot move again that turn" (index.html line 657) and the engine enforces it
(`apply_move` sets `moved: True`, proved in `proof_two_tile_moves.py`).

Proof on the **base** revision (range 1 only, so this is not a 0305 behaviour):

```
BASE-2269c82: after 1st move {'A1': 2, 'A2': 1, 'sel': 'A1'};
              after 2nd move {'A1': 1, 'B1': 1, 'sel': 'A1', 'log': 2}
```

(`probe_repeat_neighbour.py` against `http://127.0.0.1:8978/index.html`, the 2269c82 copy.)

The fix widens the reach of this pre-existing path: the same stack can now move twice with
the second hop at range 2 (probe `probe_repeat_move.py`, FIXED run: `A1 2 → A1 1, A3 1,
log 2`). Declared here in case the reviewer reads the widened reach as new behaviour — the
rule was already broken at range 1 before this branch existed.
Proposed follow-up: add the per-tile `moved` flag to the page model (and its render/serialise
paths) so a stack is spent after one move, matching the engine and the page's own Docs text.

## Not a finding (review pass 2, candidate #4)

The pass-2 reviewer suggested `count` is now computed earlier "and used differently". It is
not: `var count = Math.min(ui.moveCount, movable(S.tiles[ui.sel]));` sits on the same line
order as before, immediately inside the destination branch, and the attack branch still
consumes it exactly as it did. The diff moves only the *condition*.

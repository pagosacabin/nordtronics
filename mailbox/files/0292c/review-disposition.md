# 0292c review disposition

Reviewer: NVIDIA `nvidia/nemotron-3.5-lightning-30b-a3b` (substitute — Copilot pane
`t17` has been `status: error` since 0283, monthly quota exceeded; re-checked this
session with `hc ls`). **This is not a Copilot review, and the verdict it returned
was `Verdict: FIX`**, so the review gate stays OPEN for a real reviewer. What
follows answers every finding against the code and the executed proofs; no finding
required a code change.

Input: `git diff e37be7e..HEAD` of `pocket-conquest-bridge/` and
`pocket-conquest-page/` (82,682 bytes) plus the task's rule text.
Usage: 25,759 in / 873 out.

## FINDING 1 — NIT: "barbarians may coexist with an owner"

Refuted. `_normalise_tile` raises before the tile is accepted:

```python
if barbarians > 0:
    if owner is not None:
        raise ValueError(f"Tile {name} carries barbarians and cannot have an owner")
```
`proof_v11_fog.py` exercises the normalise path on every position it builds.

## FINDING 2 — NIT: `_capital_ring` may duplicate or miss tiles

Refuted. `_capital_ring` collects into a list with a membership check, then returns
`[n for n in board_names(grid) if n in out]` — board order, no duplicates. The
setup-fog proof asserts `set(pos["fog"]["S"]) == cap_ring` and that the ring holds
both capitals and their neighbours. `CAMP_TILES` is a fixed placement by design
(the v1.1 board is fixed; the page randomises its own camps).

## FINDING 3 — NIT: a move adjacent to a camp may not flip it until next turn

Refuted by execution. `apply_move` calls `reveal_for(pos, side)` after the
non-combat move branch, after the assault branch and at `END`; the proof
`test_reveal_on_adjacency` moves B2→B3 and asserts `A3` (hidden before) is in
`fog["S"]` in the returned position. The page does the same in `doMove`.

## FINDING 4 — NIT: `_step_toward` cannot break a tie

Refuted as a logic impossibility: the tie-break key is `(distance, tile name)` and
two different neighbours cannot share a tile name. The tie is real and tested —
`test_barbarian_march_and_tiebreak` puts a stack at B2 targeting C3, where B3 and
C2 are both one step nearer, and asserts the stack lands on **B3** (the lower
name). A stack that cannot get closer stays put (`dst is None` → no event).

## FINDING 5 — NIT: `_barbarians_attack` may exit with 0 defenders and not move in

Refuted. The loop breaks on `defenders == 0` immediately after the round resolves
(`if defenders == 0: break` inside the attacker-won branch), and the capture block
after the loop fires on `if defenders == 0 and atk > 0`. The town-occupation proof
drives that path end to end: Northford is occupied (owner `None`, militia 0,
barbarians > 0) and then retaken by a 20-army stack, which clears the barbarians
and leaves the town with 0 militia.

## Pre-commit defects caught and fixed (declared)

- The page camp placement could put two camps adjacent (F4/G4 in one run); it now
  keeps camps at least two tiles apart, which also removes the "two stacks never
  fight each other" ambiguity from the march order.
- `barbarian_turn` could process a stack twice in one phase when a stack had just
  arrived on a tile later in the iteration order; it now tracks `arrived` and
  moves each stack at most once.
- The page harness's "hidden town not drawn" check was written against fixed town
  names, which flakes on 0292a's randomised layout (a capital ring can reveal a
  town legitimately). It now hides one named town and asserts it, so the check
  cannot pass vacuously.

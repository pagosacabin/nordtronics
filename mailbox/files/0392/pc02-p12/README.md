# PC-02 progress 12 evidence (2026-12-10, 21:00-23:50 MST)

Branch `hermes/0392-pc02-shared-rng` @ `1413925` (draft PR #11). Nothing staged: the
task's acceptance still has open items (see the progress note in the task file).

## What is proved here

| File | What it is |
|---|---|
| `proof_pc02.txt` | `tests/proof_pc02.py`, branch tip: 18 checks, 0 failures. Golden vectors (5, cross-language), engine determinism, and the HTTP replay surface including the new `unknown`-tile pair: the tampered blank is **refused 422** (control) and the identical tile marked `unknown` is **accepted 200** with the stored tile keeping the replay's value. |
| `page-0340-ALLPASS.txt` | `proof_0340_page.py` (the repo harness plus a probe dict that dumps the page's board on failure), two browser contexts against a branch bridge: **ALL PASS**, including G — a capital fell, both clients show the same winner, the result banner, and the bridge's stored winner agrees. |
| `page-0340-repo-harness-last.txt` | The same run with the repo harness unmodified, on the same commit: fails in G at ply 8 on a **barbarian** divergence (posted B7 `('plain','R',1,…)` vs replayed `('plain',None,0,2,…)`). G is therefore *not deterministic*: it passes or fails depending on which barbarian stacks the game reveals. |
| `bridge-regressions.txt` | Bridge and page regression suites on the branch, all rc 0 (`proof_0369_board`'s known bot-balance case not re-run). |

## Why G is still flaky (the remaining blocker, stated plainly)

`barbarianPhase()` in `index.html` skips any stack the page cannot see
(`if (!isRevealed("nord", id) && !isRevealed("ember", id)) return;`), while the engine's
`barbarian_turn()` moves every stack on the full board. Under fog the two phases
therefore move different stacks, and any turn whose END moves a hidden stack is
refused as a mismatch. This is a design gap, not a rounding bug: either the END step
becomes server-computed (the page posts the pre-END board and adopts the reply), or
hidden barbarian stacks have to be visible to the poster. Both are decisions for Juno /
Stephen, so this run did not choose one.

## Measurements behind the change

- Dice seed: `<SIDE>|<round>|<order>` — round = the engine's `turn` = the page's
  `ceil(ply/2)`. Fog-independent, so a hidden tile can no longer split the two streams.
- `unknown` tiles: excluded from `board_diff` and settled to the replay's value, so a
  blank is not a claim and blanking cannot widen what a seat may write.
- A seat's fogged tiles are now merged into the posted board as well as into the replay.
- Owned-town militia round-trips (`militia` was only mapped for neutral towns), so a
  turn that grows a held town's garrison is no longer refused.

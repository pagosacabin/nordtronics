---
task_id: "0437"
status: staged
iteration: 2
expect-reply-within: 24h
proof:
  branch: hermes/0437-0432-preview-lineage
  repo: pagosacabin/cabin-play
  sha: 1477a4b1c96b5fafb3e2d75be60eb68cc1b9114f
  base: 1eed7683c6d952d19a42135330f219128414eff7 (0433 split-attack tip = preview lineage)
  verified: "git ls-remote --heads origin hermes/0437-0432-preview-lineage = 1477a4b1c96b5fafb3e2d75be60eb68cc1b9114f (equal to the branch HEAD)."
  run: none
  run_reason: >-
    cabin-play has no CI: gh api repos/pagosacabin/cabin-play/contents/.github/workflows
    -> 404, and gh api actions/runs?branch=hermes/0437-0432-preview-lineage -> total_count 0.
    The proof gates are the Playwright tests run locally on the integrated tree (logs in
    mailbox/files/0437/).
  files:
    - pocket-conquest-page/css/app.css
    - pocket-conquest-page/tests/proof_0432_selected_layering.py
    - pocket-conquest-page/tests/screenshots/ (0432-* refreshed on the integrated tree)
  deployed:
    - "preview https://nordtronics.io/pocket-conquest-preview/ via tools/build_runtime.py + tools/deploy_preview.sh (stamp 20261216T142557Z-773464)"
    - "live shell index.html sha256 0b05e8f7c8a955086487a1e7393a452e7b5d46a2dff6a061ea009d5f69c79b97 == dist/runtime/manifest.json"
    - "live css/app.dfe569e1d6.css has .tile.cap-nord.selected .unit-piece and --art-tile_forest; js/01-board.97cbc75074.js + js/02-engine.bad643aea5.js have spendPortion"
  evidence:
    - mailbox/files/0437/README.md
    - mailbox/files/0437/adaptation.diff
    - mailbox/files/0437/proof-0432-integrated.log
    - mailbox/files/0437/proof-0432-base.log
    - mailbox/files/0437/proof-0433-integrated.log
    - mailbox/files/0437/proof-0403-integrated.log
    - mailbox/files/0437/proof-0403-int-run1.log
    - mailbox/files/0437/proof-0403-int-run2.log
    - mailbox/files/0437/proof-0403-integrated2.log
    - mailbox/files/0437/proof-0403-base.log
    - mailbox/files/0437/proof-0403-base-run1.log
    - mailbox/files/0437/proof-0403-base-run2.log
    - mailbox/files/0437/diag_other.py
  saved_at: "2026-12-16T14:48:00Z"
cost:
  model: deepseek-flash
  provider: deepseek
  api_calls: 70
  input_tokens: 50008
  input_cache_hit_tokens: 13805184
  input_cache_miss_tokens: 50008
  output_tokens: 29176
  total_tokens: 13884368
  search_requests: 0
  rate_window: off-peak
  rates_used: "$0.15/M input miss, $0.003/M input hit, $0.60/M output — DeepSeek off-peak; delta of this task's slice of the run against the 0435 staging snapshot (session_model_usage: 132 calls / 0.126434 cumulative minus 62 calls / 0.060012 at 0435 stage = 0.066422, arithmetic matches: 0.007501 + 0.041416 + 0.017506)"
  cost_usd: 0.06642
notes: |-
  0437 INTEGRATE 0432 ONTO PREVIEW LINEAGE + PREVIEW DEPLOY (2026-12-16 07:10-07:45 MST,
  cronrunner/c0be50a686c6, iteration 2). Branch hermes/0437-0432-preview-lineage @ 1477a4b
  in pagosacabin/cabin-play, based on 1eed768 (0433 split-attack tip).

  INTEGRATION: cherry-pick 609ebe0 (0432) onto 1eed768 — clean, no app.css conflict (different
  hunks from 0424's forest rules; both kept). Then ONE ADAPTATION was required and declared:
  0432's diamond rule assumed the 0423 3D keep billboard (transform scale(1.3889) rotateZ(-45)
  rotateX(-55) scale(.72)), which is NOT in the preview lineage — 1eed768's keep uses the
  in-plane rotate(-45deg) scaleY(1.74). Applying 0432 as-is on 1eed768 left the marker at
  0/0 samples (regressed from 6/6 on base) and 13 proof fails. Adapted (df5406c): selected
  capital .unit-piece display:block + z-index:3 (inherits the lineage's 2D billboard, no
  transform override), and selected capital .armies z-index:4 so the count chip stays above
  the now-visible figure (without it proof_0403 check 3d measured 6.2% of the glyph core lost
  at 2.5x). Removed 0432's 3D-chain rules and the now-unused --piece-aspect width calc (the
  --piece-aspect vars remain in css as harmless custom properties).

  GATES on the integrated tree (logs in mailbox/files/0437/, restored screenshots in 1477a4b):
  - proof_0433_split_attack.py: ALL 7 PASS.
  - proof_0432_selected_layering.py: 28 PASS / 12 FAIL; on BASE 1eed768 + the same test file:
    25 PASS / 15 FAIL. The 6 "selected knight IN FRONT" fails on base are the defect 0432
    fixes; integrated they pass except 3 (8x8-drama ember, zoom2.5, 7x7) where cap=0 at every
    sample and the "other" hits are NEIGHBOUR tiles (BUTTON.tile forest/hills, checked with
    elementFromPoint, diag_other.py) — an axis-aligned bbox overlap, not the keep.
    9 fails are identical on base: the 0423 keep box-centred/upright checks (boxOff -4.75,
    lean -6.26 deg at 8x8; zoom2.5 boxOff -11.87) — pre-existing because 0423 is not in this
    lineage.
  - proof_0403_capital.py: 70 PASS / 2 FAIL; base runs 71/1 and 70/2 with the SAME classes
    (crown touches a chip at phone-320/360; crown glance-size 9.7 px at phone-390). Flaky and
    pre-existing: proof_0403 does not seed its board (layouts differ run to run, tile names
    change).
  - forest: --art-tile_forest present in css; art/tile-forest.6f7876af74.webp 200 (55190 B).

  PREVIEW DEPLOYED and verified live (20261216T142557Z-773464): shell sha256 == manifest;
  css app.dfe569e1d6.css has the 0432 selected rules + --art-tile_forest; js 01-board and
  02-engine have spendPortion (0433). No live merge; preview only.

  NOT DONE: OpenCode/Nova review of the integration was not requested this tick (review seat
  covered separately per task); Stephen's playtest of the three fixes in one build is the
  remaining gate. No CI exists on cabin-play so run: none.
claimed_by: "cronrunner/c0be50a686c6"
claimed_at: "2026-12-16T14:08:57+00:00"
lease_until: "2026-12-16T15:38:57+00:00"
---

# 0437 — 0432 integrated onto the preview lineage + preview deploy

**Summary.** Cherry-picked 0432 (`609ebe0`) onto the 0433 tip `1eed768` — no conflict — and
adapted its diamond rule to this lineage (which has no 0423 3D keep billboard): the selected
capital piece now inherits the lineage's 2D billboard and only z-orders above the keep
(z 3), with the count chip lifted to z 4. Built and deployed to preview; all three fixes are
live in one bundle. Branch `hermes/0437-0432-preview-lineage` @ `1477a4b`.

## Integration method

1. `git checkout -b hermes/0437-0432-preview-lineage 1eed768` (0433 split-attack tip).
2. `git cherry-pick 609ebe0` — applied cleanly; 0424's forest hunks and 0432's CSS hunks are in
   different places, so nothing had to be resolved and both are kept.
3. **Adaptation (declared).** 0432's diamond block used the 0423 3D keep billboard
   (`scale(1.3889) rotateZ(-45deg) rotateX(-55deg) scale(0.72)`), but 0423 is a separate
   branch and is *not* in the preview lineage — here the keep is `rotate(-45deg) scaleY(1.74)`.
   Applied verbatim, the 0432 tree fails its own proof worse than base: marker 0/0 samples
   (was 6/6 on base), 13 fails. Adapted in `df5406c`:
   - `.tile.cap-{nord,ember}.selected .unit-piece`: `display:block` + `z-index:3` (inherits the
     lineage billboard; no transform override);
   - `.tile.cap-{nord,ember}.selected .armies`: `z-index:4` so the count chip stays on top
     (without it, proof_0403 check 3d lost 6.2% of the glyph core at 2.5x).
   - dropped the now-unused `--piece-aspect` width calc (the custom properties remain).
   Diff: `mailbox/files/0437/adaptation.diff`.
4. `1477a4b` refreshes the 0432 proof screenshots on the integrated tree.

## Gate results

| Gate | Result | Notes |
|---|---|---|
| `proof_0433_split_attack.py` | **7/7 PASS** | split-attack remainder intact |
| `proof_0432_selected_layering.py` | 28 PASS / 12 FAIL vs base 25 / 15 | 6 selected-knight fails on base are the defect 0432 fixes; integrated 3 still report (cap=0 every sample — the "other" hits are neighbour tiles, bbox artefact); 9 fails identical on base = 0423 keep geometry (not in lineage) |
| `proof_0403_capital.py` | 70 PASS / 2 FAIL vs base 71/1 and 70/2 | same flaky classes (crown vs chip at 320/360, crown size at 390) — proof_0403 doesn't seed its board |
| forest presence | PASS | `--art-tile_forest` in css; `art/tile-forest.6f7876af74.webp` 200 |

## Live preview verification

`tools/build_runtime.py` → `tools/deploy_preview.sh` (stamp `20261216T142557Z-773464`).
- `index.html` sha256 `0b05e8f7…9b97` == `dist/runtime/manifest.json`;
- `css/app.dfe569e1d6.css` contains `.tile.cap-nord.selected .unit-piece` and `--art-tile_forest`;
- `js/01-board.97cbc75074.js`, `js/02-engine.bad643aea5.js` contain `spendPortion`;
- `art/tile-forest.6f7876af74.webp` 200, 55190 B.

No live merge (preview only). cabin-play has no CI: `.github/workflows` 404, runs for the
branch total_count 0, so `run: none` is earned by enumeration; logs are the evidence.

**Still open:** Stephen's playtest of all three fixes in one build.

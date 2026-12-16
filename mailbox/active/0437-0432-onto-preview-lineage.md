---
task_id: "0437"
status: in_progress
iteration: 2
proof: []
expect-reply-within: 24h
notes: ""
claimed_by: "cronrunner/c0be50a686c6"
claimed_at: "2026-12-16T14:08:57+00:00"
lease_until: "2026-12-16T15:38:57+00:00"
---

# 0437 — Integrate 0432 layering onto current preview lineage, deploy to preview

## Assignment
- Hermes: integrate + deploy + stage proof.
- Reviewer: OpenCode covers review seat.
- Juno: independent verification of preview bundle; Stephen playtest gates close.

## Context
0432 (selected unit in front of capital keep, chip in front, capital centered) is staged:
branch `hermes/0432-selected-unit-layering` @ `609ebe0` in pagosacabin/cabin-play,
based on 0423 tip `2ac6e1d`, CSS-only (`pocket-conquest-page/css/app.css`), 40/40 proof
checks pass. Preview deploy was explicitly not performed — "part of Juno's gate."

Current preview lineage is different: 0424 painted forest @ `5f0c076`
(`hermes/0424-forest-tile`, also touches `css/app.css`) → 0433 split-attack remainder
@ `1eed768` (`hermes/0433-split-attack-remainder`, preview bundle verified live
containing `spendPortion`). Deploying the 0432 branch wholesale would regress the
forest tile and the split-attack fix on preview.

## Task
1. Integrate the 0432 CSS change onto the 0433 tip (`1eed768`) — cherry-pick or
   re-apply, resolving any `app.css` conflict with 0424's forest rules by keeping both.
2. Re-run proof gates on the integrated tree: 0432 proof (40 checks), 0423 capital
   gate, 0433 split-attack proof, and a forest-tile presence check.
3. Deploy integrated build to preview only
   (https://nordtronics.io/pocket-conquest-preview/). No live merge.
4. Verify live preview bundle contains all three: 0432 selected-piece rules,
   0424 forest art/CSS, 0433 `spendPortion`.

## Success criteria
- Preview shows selected unit + chip in front of capital keep, painted forest tile
  intact, split-attack remainder keeps its move. All proof gates pass on the
  integrated tree (pre-existing failures proven pre-existing, as 0432 did for 0403).
- Stephen can playtest all three fixes in one build.

## Constraints
- Preview only; no live merge until Stephen playtests. Standard cost tier.
- File with `status: inbox` (pickup gate). One deliverable: integrated preview deploy.

## Proof
- Integrated branch + SHA on origin, proof logs, live preview bundle identifiers
  showing all three fixes present, cost line.

## Reply format
Staged reply: integration method, conflict resolution if any, gate results,
preview verification pointers.

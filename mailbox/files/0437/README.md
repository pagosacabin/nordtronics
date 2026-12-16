# 0437 evidence — integrate 0432 onto preview lineage (0433 tip) + preview deploy

Branch `hermes/0437-0432-preview-lineage` @ 1477a4b (tip), repo pagosacabin/cabin-play
base 1eed768 (0433 split-attack tip of the preview lineage).

Commits:
- ff8e15a  cherry-pick of 609ebe0 (0432 selected-capital layering) onto 1eed768 — clean, no conflict
- df5406c  adaptation: 0432's diamond rule depended on the 0423 3D keep billboard, which is NOT
           in the preview lineage (its keep is rotate(-45deg) scaleY(1.74)). Replaced with:
           selected capital .unit-piece display:block + z-index:3 (inherits the lineage's 2D
           billboard), and selected capital .armies z-index:4 so the marker stays above the figure.
- 1477a4b  refreshed 0432 proof screenshots on the integrated tree

Gates (logs beside this file):
- proof_0433_split_attack.py  all 7 checks PASS                       (proof-0433-integrated.log)
- proof_0432_selected_layering.py  integrated 28 PASS / 12 FAIL
  base 1eed768 + test file        25 PASS / 15 FAIL                    (proof-0432-base.log)
  9 of the 12 fails are identical on base: 0423's keep box centred/upright checks (0423 absent
  from this lineage; boxOff -4.75, lean -6.26 at 8x8; zoom2.5 boxOff -11.87).
  The other 3 (selected knight IN FRONT at 8x8-drama-ember, zoom2.5, 7x7) report cap=0 in every
  sample — the "other" hits are NEIGHBOUR tiles (elementFromPoint returned BUTTON.tile forest /
  hills), an axis-aligned bounding-box overlap, not the keep (diagnosed with diag_other.py).
- proof_0403_capital.py  integrated 70 PASS / 2 FAIL; base runs 71/1 and 70/2 with the same
  classes (crown touches a chip at phone-320/360, crown glance-size at phone-390). Flaky /
  pre-existing: proof_0403 does not seed its board, so layouts differ per run.

Deploy: tools/build_runtime.py -> tools/deploy_preview.sh (20261216T142557Z-773464).
Live verification (https://nordtronics.io/pocket-conquest-preview/):
- index.html sha256 0b05e8f7c8a955086487a1e7393a452e7b5d46a2dff6a061ea009d5f69c79b97 == manifest
- css/app.dfe569e1d6.css holds `.tile.cap-nord.selected .unit-piece` and `--art-tile_forest`
- js/01-board.97cbc75074.js + js/02-engine.bad643aea5.js hold spendPortion (0433)
- art/tile-forest.6f7876af74.webp 200, 55190 bytes

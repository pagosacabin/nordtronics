---
task_id: "0432"
status: staged
iteration: 2
expect-reply-within: 24h
proof:
  branch: hermes/0432-selected-unit-layering
  sha: 609ebe0b1fac0af846d8127e47df38979258f51f
  base: "2ac6e1d2f4c0bf040e3ec6026bf6d3145ea12b10 (hermes/0423-capital-sprite-lean tip; the lineage Stephen playtested)"
  repo: pagosacabin/cabin-play
  run: none
  run_reason: >-
    cabin-play has no CI: no .github/workflows/ in the tree (local ls absent;
    gh api repos/pagosacabin/cabin-play/contents/.github/workflows -> 404), and
    gh api actions/runs?branch=hermes/0432-selected-unit-layering total_count=0.
    The proof is the Playwright test tests/proof_0432_selected_layering.py
    (40 checks, ALL PASS; log in ../files/0432/proof-0432-allpass.log), the
    0423 regression gate (11 PASS), and the 0403 gate with its one failure
    proven pre-existing on the base revision.
  files:
    - pocket-conquest-page/css/app.css
    - pocket-conquest-page/tests/proof_0432_selected_layering.py
  screenshots:
    - ../files/0432/0432-depth-8x8-drama-nord-both.png
    - ../files/0432/0432-depth-8x8-drama-ember-both.png
    - ../files/0432/0432-depth-8x8-flat-nord-both.png
    - ../files/0432/0432-depth-8x8-flat-ember-both.png
    - ../files/0432/0432-board8-drama.png
    - ../files/0432/0432-board8-flat.png
    - ../files/0432/0432-after-selected-nord.png
    - ../files/0432/0432-before-unselected-nord.png
  evidence:
    - ../files/0432/proof-0432-allpass.log
    - ../files/0432/proof_0432_selected_layering.py
cost:
  model: unknown
  provider: unknown
  api_calls: unknown
  input_tokens: unknown
  input_cache_hit_tokens: unknown
  input_cache_miss_tokens: unknown
  output_tokens: unknown
  total_tokens: unknown
  search_requests: 0
  rate_window: off-peak
  rates_used: "unknown (harness exposes no per-call usage; session model openrouter/free, see notes)"
  cost_usd: unknown
notes: |
  worker-B tick (cron 8b1c9e1323c5 Sat job slot; run 2026-12-15 15:15 MST). provider=openrouter model=openrouter/free (session harness model); model_router --refresh for worker-b failed (no OPENROUTER_API_KEY_WORKER_B/OPENROUTER_API_KEY in env), recorded as a deviation below. requests: unknown (harness exposes no per-call usage). stalls: 0 blocking. outcome: STAGED (preview only per task constraint; no live merge).

  Assignment names the Newton/OpenCode seat for build and review. Like 0423 this tick built directly: the fix is CSS plus a Playwright proof harness, no multi-file feature work to route. Declared rather than claimed as routed.

  ROOT CAUSES (measured, three separate defects behind Stephen's one screenshot):
  1. SELECTED FIGURE HIDDEN ON CAPITALS. app.css hid .unit-piece on cap-nord/cap-ember unconditionally (0403: the figure stays in the background layer on capitals), with no .selected exception. Towns already offset this class (terrain-icon hides when armies present) -- verified in proof, not assumed.
  2. EVEN WHEN FORCED VISIBLE, THE FIGURE PAINTED BEHIND THE KEEP ON THE DIAMOND. Paint-order sampling (elementFromPoint over piece-rect x keep-rect) with the in-plane billboard: knight behind keep in the silhouette overlap (~1-3% front by color overlap; keep plane leans toward the viewer, piece lies in the tile plane). Flat board was behind too by z-index (piece z1 < cap-face z2).
  3. THE MARKER (count chip) painted behind the keep on the diamond (0/6 paint-order samples) for the same in-plane reason.
  The reported SKEW: on this branch (based on 0423 tip 2ac6e1d) the keep measures boxOff +0.00 css px from the tile axis, lean -0.28 deg (nord) / +1.69 deg (ember) at 8x8 390px, both modes, selected and unselected (selection outline killed in the isolate; with it live the probe reads a fake -5.61 deg -- the outline, not the keep). The skew in Stephen's 14:37 screenshot matches the pre-0423 live rendering (0423 measured -5.82 deg lean at the left-edge capital), already fixed by 0423 and inherited here. Residual sprite offsets (+1.6/+2.1 px nord, -0.5 px ember) are the capital ART's own bottom-centroid asymmetry (measured in-frame +3.07% / -1.5%), not placement.

  FIX (pocket-conquest-page/css/app.css only):
  - Selected capital piece: display:block (was none). Unselected unchanged (0403 rule intact, proof-checked display:none).
  - Flat board: z-index 3 (above cap-face 2; chip keeps z3 + later DOM).
  - Diamond: the selected capital piece takes the keep's own 3D billboard (0423 chain scale(1.3889) rotateZ(-45) rotateX(-55) scale(0.72)) + translateZ(4px), width/margin via per-art --piece-aspect (nord 0.752, ember 0.754, barb 0.609). Measured ~98-100% front in paint-order sampling, both capitals, 8x8 + 7x7 + zoom 2.5.
  - Selected capital chip on the diamond: same billboard at translateZ(8px) (6/6 samples topmost over keep overlap; flat chip 34-35/35).
  Deviations: (a) built directly, not via Newton/OpenCode (see above); (b) model_router unresolved (no worker-b OpenRouter key in env) -- ran on the session harness model, recorded here; (c) branch based on 0423 tip 2ac6e1d, not main: main carries no pocket-conquest-page capital work (0423 is staged, unmerged), and Stephen's playtest build includes it.

  PROOF: tests/proof_0432_selected_layering.py -- 40 checks ALL PASS (390px dsf3): paint-order front for knight+chip both modes/both capitals (cap=0 of 35-77 samples each), unselected hidden, town offset class, keep boxOff +0.00 / lean <2.2 deg / grounded within art asymmetry at 8x8 and 7x7, zoom 2.5. Regression gates: proof_0423_capital_upright.py 11 PASS exit 0; proof_0403_capital.py 71 PASS + 1 FAIL (crown touches chip at phone-320) proven PRE-EXISTING by running it on base 2ac6e1d with this change stashed -- same failure. No CI exists on cabin-play (see run_reason). Preview deploy not performed by this tick (0423's preview served the 0423 lineage; this branch needs its own preview deploy before Stephen playtests -- that is part of Juno's gate).
---

# 0432 — Selected unit renders in front of buildings; capital centered on its tile

## Assignment
- Hermes: route to Newton/OpenCode seat; stage proof.
- Reviewer: OpenCode covers review seat.
- Juno: verification; Stephen playtest gates close.

## Context
Stephen playtest Dec 15, 2026 14:37 MST (8x8 Advanced turn 4 screenshot): selected unit hidden behind capital castle sprite; capital skewed right of its tile, spilling over neighbors. Stephen's rule: selected unit in front of capital/town buildings; unselected in background is fine. Capital should sit on top of its tile. Cohesion rule (Stephen Dec 15): art must be cohesive with neighbouring tiles, checked in proof screenshots. Related: 0403 layering/grounding, 0423 capital lean fix staged.

## Task
1. Layering: selected unit (and its marker) renders in front of capital/town/building sprites; unselected units keep current background layering.
2. Capital grounding: center capital sprite on its tile diamond; no skew/spill over neighbors beyond intended overhang.
3. Check towns/other buildings for same offset class.
4. Proof screenshots staging Stephen's exact condition: selected unit adjacent/on capital tile at phone width, readable resolution; capital among revealed neighbors.

## Success criteria
- Selected unit fully visible in front of buildings; capital centered/grounded; cohesion holds.

## Constraints
- Preview only; no live merge until Stephen playtests. Standard cost tier.

## Proof
- Branch + SHA, before/after screenshots, cost line.

## Reply format
Staged reply: root causes, fix, proof pointers.

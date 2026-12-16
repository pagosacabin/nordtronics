---
task_id: "0443"
status: staged
iteration: 2
proof:
  branch: none
  sha: none
  run: none
  run_reason: >-
    Host-level seat install (graphics profile, Herdr pane t4d) plus a preview-only
    art smoke run driven from a scratch copy of the 0440 graphics-layer tree
    (hermes/0440-graphics-layer @ 679f95d); no repository file changed, so no
    branch and no CI run. Evidence committed under mailbox/files/0443/smoke/.
  files: []
  files_reason: no repository file changed (host profile + preview-only scratch render)
  evidence:
    - mailbox/files/0443/smoke/report.md
    - mailbox/files/0443/smoke/families-small.png
    - mailbox/files/0443/smoke/families-phone.png
    - mailbox/files/0443/smoke/families-desktop.png
    - mailbox/files/0443/smoke/board-before-after-small.png
    - mailbox/files/0443/smoke/board-before-after-phone.png
    - mailbox/files/0443/smoke/board-before-after-desktop.png
    - mailbox/files/0443/smoke/tile-forest-v2.webp
    - mailbox/files/0443/smoke/cohesion-stats.json
    - mailbox/files/0443/smoke/smoke.py
    - mailbox/files/0443/smoke/tiles.py
    - mailbox/files/0443/smoke/build.js
    - mailbox/files/0443/smoke/seat-smoke.txt
    - mailbox/files/0443/smoke/seat-usage2.json
  seat_pane: "herdr t4d — crew / Graphics (profile graphics, hermes)"
  cost_usd: 0.0
cost:
  model: nvidia/nemotron-3.5-lightning:free (openrouter, free tier)
  api_calls: 1
  input_tokens: 10218
  input_cache_hit_tokens: 8448
  input_cache_miss_tokens: 1770
  output_tokens: 342
  total_tokens: 10560
  search_requests: 0
  rate_window: off-peak
  rates_used: "$0.00 (free OpenRouter model; DeepSeek fallback unused)"
  cost_usd: 0.0
expect-reply-within: 24h
claimed_by: "cronrunner/c0be50a686c6"
claimed_at: "2026-12-16T17:46:55+00:00"
lease_until: "2026-12-16T19:16:55+00:00"
notes: >-
  PROGRESS 1 (2026-12-16 11:08 MST, cronrunner/c0be50a686c6): installed the three approved skills into a new graphics profile (ui-ux-pro-max @ 4c3e245b, drawio-skill @ 29d31383, pixel-art bundled; plus p5js/popular-web-designs/design-md copies); hermes -p graphics skills list -> 7 enabled (1 builtin + 6 local). Profile ~/.hermes/profiles/graphics: model.default nvidia/nemotron-3.5-lightning:free provider openrouter, fallback_providers [deepseek/deepseek-flash] only (no paid OpenRouter), approvals smart, wrapper ~/.local/bin/graphics; SOUL.md write is harness-blocked so the standing brief (cohesion rule, preview-only, no mechanics, no paid art, brief pointer) landed as skills/graphics/graphics-seat-brief/SKILL.md. Herdr pane: crew space, tab Graphics (tbb1b7ac…), terminal t4d (first tab.new opened zsh, closed and remade with argv [graphics wrapper]); hc get t4d = live hermes, where 'crew / Graphics'; banner shows Profile: graphics, nemotron-3.5-lightning:free, 8 skills. Smoke: graphics -z -> SEAT_OK (free model, api_calls 1, 10,913 in / 46 out, estimated $0.00); pane question loaded graphics-seat-brief + 0442 brief then the free model stream stalled (63s no first chunk, 8 min, 510 out) — interrupted, pane idle. NOT DONE yet: step 4 tile-family smoke run + cohesion proof screenshot vs hills (preview only) — resume next tick with a tighter prompt. No paid spend ($0.00). Default profile untouched. Evidence mailbox/files/0443/. PROGRESS 2 — COMPLETE (2026-12-16 13:05 MST, cronrunner/c0be50a686c6): step 4 smoke run done. Tile-family test run = FOREST ground candidate (tile-forest-v2.webp, procedural luminance/texture normalisation of the current forest ground toward the hills+plains block-mean lighting field, chroma preserved; no paid image service, no new art asset). Rendered on the seeded 8x8 board in a scratch copy of the 0440 graphics-layer tree (679f95d) with only --art-tile_forest overridden: corner/centre lighting ratio (the family's outlier) 0.481-0.505 -> 0.817-0.877 against hills 0.897-0.944 / plains 0.789-0.829; texture std 0.151-0.154 -> 0.124-0.127 vs hills 0.119-0.122; |d corner/centre| to hills 0.393-0.456 -> 0.067-0.112. Board pixel diff is 9 tile-sized clusters at each width (the 9 forest tiles); all other 55 tiles pixel-identical. Side-by-side proof screenshots at small 320 / phone 390 / desktop 1280 in mailbox/files/0443/smoke/ (families-*.png, board-before-after-*.png). Seat smoke: pane t4d (crew / Graphics, profile graphics) live; one-shot turn 6.7 s, 1 API call, 10,218 in / 342 out, $0.00, answered the cohesion metric (edge-adjacency SSD); a turn that must READ A FILE stalls the free model (timed out at 300 s, reproducing progress 1's 441 s stall). DECLARED: the seat did not write the artifact — Hermes drove the render with the seat brief as the spec, and measured luminance band + texture + lighting frame instead of literal edge-SSD (no touching edges in the board DOM — 5 px grid gap). No repo tree change, no deploy, live 0.8 untouched; no human eyes yet (Stephen's playtest gate). Evidence mailbox/files/0443/smoke/.
---

# 0443 — Install graphics skills, stand up Graphics seat

## Assignment
- Hermes: install approved skills, create seat profile + labeled Herdr pane, smoke test, stage proof.
- Juno: verify pane live + smoke output.
- Stephen: playtest/eyes gate on test runs.

## Approval
Stephen approved Dec 16, 2026 09:16 MST: install ui-ux-pro-max, drawio-skill, pixel-art (0434 picks). Already installed p5js, popular-web-designs, design-md remain.

## Task
1. Install the three approved skills only. No paid-API activation; flag any key/cost requirement instead of enabling.
2. Graphics seat profile: narrow skill set (installed graphics skills + cohesion rule + overhaul brief mailbox/files/0442/), free model primary, DeepSeek-flash fallback, no paid fallback.
3. Labeled Herdr pane in crew space, tab named Graphics, stays alive (standing rule Dec 15).
4. Smoke test: one tile-family test run against overhaul brief + reference diorama direction, cohesion proof screenshot vs mountains/hills. Preview only, no live change.
5. Report cost, pane address, smoke output pointers.

## Success criteria
- Skills installed and listed; seat pane live and talkable; smoke artifact staged.
- Zero paid spend beyond DeepSeek-flash fallback if used, reported.

## Proof
- Evidence mailbox/files/0443/, pane transcript excerpt.

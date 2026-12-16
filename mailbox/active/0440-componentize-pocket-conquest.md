---
task_id: "0440"
status: in_progress
iteration: 2
proof: []
expect-reply-within: 24h
notes: "PROGRESS 1 (2026-12-16 09:05 MST, cronrunner/c0be50a686c6): resumed after staging 0434; empty-runtime stop. Inventory started: preview lineage = hermes/0437-0432-preview-lineage @ 1477a4b1c96b5fafb3e2d75be60eb68cc1b9114f (base 1eed768 = 0433 split-attack tip); pocket-conquest-page has 126 files / 12,082,415 B: root index.html 54,040 + README 5,499 + .gitignore 9; css/app.css 159,682 (1 file); js/ 10 files 371,038 (01-board 41,537; 02-engine 22,806; 03-view 116,968; 04-interaction 5,765; 05-ai 86,204; 06-agent 9,905; 07-juno 37,862; 08-friend 11,731; 09-turn 1,293; 10-wireup 36,967); art/ 26 webp 3,519,230; tests/ 66 files 7,909,168; tools/ 9 files 33,705; run_regressions_*.sh 11 files 30,044. Full map: mailbox/files/0440/file-map-before.tsv. No refactor started; no branch created yet. Next tick: coupling analysis + graphics layer break-out on a new branch off 1477a4b, gates before/after, deploy preview."
claimed_by: "cronrunner/c0be50a686c6"
claimed_at: "2026-12-16T16:01:46+00:00"
lease_until: "2026-12-16T17:31:46+00:00"
---

# 0440 — Componentize Pocket Conquest: break out graphics layer, modular files

## Assignment
- Hermes: refactor on preview lineage, stage proof. Newton software via Hermes; OpenCode review.
- Juno: verify preview bundle + gates.
- Stephen: playtest gates close (behavior unchanged).

## Context
Stephen (Dec 16, 2026): graphics overhaul coming with art seat; mechanics work continues meanwhile. JS already split (js/01-board.js, js/02-engine.js etc.) but graphics/CSS tangled with layout — 0424 forest and 0432 layering collided in same CSS file. Goal: componentize so layers interchange cleanly; graphics layer swappable without touching engine/board.

## Task
1. Inventory current file structure on preview lineage (0437 tip): every file, size, responsibility, coupling points.
2. Break out graphics layer: rendering/CSS/sprites/tiles into dedicated module(s) with a clean interface to board/engine state. No visual change — pixel-identical output is the bar.
3. Componentize other tangled areas found in inventory where interchangeability clearly improves (map generation, unit definitions, AI, UI panels) — propose list in staged reply if scope grows beyond graphics+one more.
4. Keep mechanics untouched: fog rule, forest hard stop, split remainder, snowballing all as-is.
5. Deploy preview only. Live 0.8 untouched.

## Success criteria
- Before/after file map with sizes.
- All existing gates pass (split 7/7, layering, capital, fog) or pre-existing fails declared with base comparison.
- Proof screenshots phone/desktop identical-or-better vs current preview.
- Stephen playtest: game plays identically.

## Constraints
- Refactor only, zero behavior/visual change. Any unavoidable change declared in staged notes.
- Preview only; merge needs Stephen word.

## Proof
- Branch + tip SHA (cabin-play), gate results, screenshots in mailbox/files/0440/.

## Reply format
Staged: file map before/after, interface description, gate results, preview deploy stamp, cost.

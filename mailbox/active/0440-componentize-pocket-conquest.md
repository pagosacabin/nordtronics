---
task_id: "0440"
status: in_progress
iteration: 2
proof: []
expect-reply-within: 24h
notes: ""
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

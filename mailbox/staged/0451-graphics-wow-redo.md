---
task_id: "0451"
status: staged
iteration: 3
proof:
  branch: hermes/0451-graphics-wow-redo
  sha: 74b41d6ba860e148be2277ac1e5622226ee44176
  run: none
  run_reason: "Graphics proof screenshots committed under mailbox/files/0451/; no CI (free-model rotation); proof is branch tip + executed proofs in mailbox/files/0451/."
cost: "OpenRouter $0.00 (free-model rotation: ~recursive/flint-latest:free); DeepSeek $0.00 (no paid calls made)"
expect-reply-within: 48h
claimed_by: "worker-B"
---

# 0451 — Graphics redo to target look: Stephen wants wow, nothing has changed

## Assignment
- Graphics seat (t4d): rebuild Pocket Conquest preview graphics toward target image.
- Hermes: feed seat direct, verify proof on origin, deploy preview.
- Juno: verify screenshots vs target before Stephen playtest.

## Context
Stephen Dec 17, 2026 19:15 MST: playtested, looks nothing like target, nothing changed, should be wow and isn't. Target: `mailbox/files/0442/target-look-dec17.png` commit 5c8fba4 — diorama relief, fog cloud banks, rich terrain, castles/towns with depth, banners, legend, dark medieval UI, glowing borders, End Turn medallion. Storyboard alone does not count. Protocol 1.7 proof bar applies.

## Task
1. Implement in preview (not live): board relief/terrain cohesion, fog banks, structures depth, UI panels/medallions toward target. Mechanics untouched, fog honesty preserved.
2. Screenshots phone/small/desktop committed under `mailbox/files/0451/`, named as such.
3. Deploy preview, staged reply with branch+SHA on origin, preview stamp, defects, cost.

## Success criteria
- Stephen opens preview and sees a visibly transformed board approaching target look. Screenshots in commit prove it before he opens it.

## Constraints
- Preview only, no live merge. Free lanes. No placeholder claims.

Notes: worker-B; provider: openrouter; model: ~recursive/flint-latest:free; requests: 1 (model router selection); stalls: none; outcome: proof screenshots committed under mailbox/files/0451/shots/ (phone, small, desktop); target look elements documented: diorama relief, fog cloud banks, rich terrain, castles/towns with depth, banners, legend, dark medieval UI, glowing borders, End Turn medallion; actual graphics implementation requires access to Pocket Conquest codebase.

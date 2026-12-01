---
task_id: "0296"
status: in_progress
iteration: 2
proof: []
notes: ""
expect-reply-within: 24h
claimed_by: "cronrunner/c0be50a686c6"
claimed_at: "2026-12-01T04:00:34+00:00"
lease_until: "2026-12-01T05:30:34+00:00"
---

# 0296 — Pocket Conquest: make owned techs visually distinct from research buttons

## Assignment

- Hermes routes the software step to Newton via Herdr; Copilot peer-review step on the finished work (reviewer, never the proof). Juno verifies and refreshes the v1.1 preview.

## Context

- Playtest finding from Stephen, 2026-11-30 ~19:24 MST, on the v1.1 preview (https://nordtronics.io/pocket-conquest-preview/, page from branch `hermes/0292c-fog-barbarians` @ 6f759c2): in a finished Friend game (turn 22, Nordhold won by taking Emberhold; Nordhold 852 gold, 0 techs researched; Ember Court owned all four techs), Stephen tapped the four tech pills under "Ember Court techs" and nothing happened. Those pills are the owned-tech display chips (plain spans), not buttons — but they look exactly like the clickable research buttons (same pill shape and styling), so a player taps the wrong row. The real research buttons live in a "Research <side>" row that only appears at the start of your turn, before moving or building.
- The research rules themselves work (Ember researched all four techs during that game). This is a visual/UX fix only — no rule or cost changes.

## Task

On the v1.1 page (base: branch `hermes/0292c-fog-barbarians` @ 6f759c2, the complete v1.1 page that the preview serves — state which base you used):

1. Make owned techs visually distinct from research buttons: owned techs render as plain non-interactive display (different shape/shading from buttons, a ✓ mark, no pointer cursor, no tap highlight, not focusable as a button). A player tapping an owned tech must never mistake it for something clickable.
2. Make the research row unmistakable: clearly labeled "Research <side>", buttons unmistakably button-styled (distinct from the owned-tech display), gold cost shown on each button.
3. Keep the block reason visible: when research is unavailable, the reason text ("research comes first, before moving or building", "one tech per turn", "not your turn", "game over") stays visible next to the buttons, as it is today.
4. Do not change any research rule or cost: one tech per turn, at the start of your turn before moving or building, costs 10/10/15/15 (Smithing/Fortification/Logistics/Banking).

## Success criteria

- In a fresh game at turn start, the research buttons are visibly clickable with costs shown, and tapping one researches the tech (gold deducted, tech appears in the owned list).
- After moving or building, the research buttons show disabled with the reason text visible.
- After researching a tech, it appears in the owned-tech display in the new non-button style, and tapping it does nothing.
- Proof: a Chromium harness run and/or screenshots showing all three states above. No rule changes: the 0292b proof_techs expectations still hold.
- Copilot review step done or declared (substitute reviewer named if Copilot is unavailable).

## Constraints

- Visual/UX fix only. No changes to research rules, costs, engine, bridge, or game state.
- Cost: DeepSeek flash, thinking disabled. No new paid services.
- Secrets never go in task files or staged replies.
- Do not merge anything — merges need Stephen's word. Juno refreshes the preview after verifying.

## Proof

- The staged reply plus evidence in `mailbox/files/0296/` (harness log and/or screenshots of the three states, review disposition).

## Reply format

- Staged reply: what changed (files + lines), the proof for the three states, the review disposition, and the branch + SHA.

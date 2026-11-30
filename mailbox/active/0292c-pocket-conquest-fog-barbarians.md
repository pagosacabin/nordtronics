---
task_id: "0292c"
status: in_progress
iteration: 2
proof: []
notes: ""
expect-reply-within: 24h
claimed_by: "cronrunner/c0be50a686c6"
claimed_at: "2026-11-30T22:46:03+00:00"
lease_until: "2026-12-01T00:16:03+00:00"
---

# 0292c — Pocket Conquest v1.1: fog of war + barbarians, full rules.md, live proof, review

## Assignment

- Hermes picks up, routes the software build to Newton via Herdr, runs the Copilot peer-review step, and stages the reply with proof. Newton never polls the mailbox.
- Newton implements: engine, bridge prompt, and page UI. Juno verifies independently and deploys the page to the VPS. No merge without Stephen's word.
- This task completes v1.1's proof. After it stages, the v1.1 branches merge into one branch on Stephen's word (his plan, stated 2026-11-30) — the merge itself is NOT part of this task.

## Context

- Pocket Conquest v1.1, parent task 0292 (split approved by Stephen 2026-11-30). The engine half of the 7×7 board + town growth is DONE and verified on branch `hermes/0292-v11-board-growth` @ `8a96d7e7c4e3e1ef2b55817e846a23024bd0e771` (cabin-play), based on the bridge tip b6f1419. The live bridge still runs b6f1419 and was not touched.
- Base for this task: branch `hermes/0292-v11-board-growth` @ `8a96d7e`.
- The full v1.1 rules are in parent task 0292 (`mailbox/active/0292-pocket-conquest-7x7-tech-barbarians-fog.md`), which Hermes can read. Fog and barbarians go together: barbarian camps are hidden by the fog.
- The bridge (cabin-play `pocket-conquest-bridge/`) serves the game over Tailscale Serve at `https://home.tail2bff3f.ts.net/pocket-conquest` (127.0.0.1:8767). Its prompt carries full rules + board state + legal moves + strategy every move — if rules change, the prompt text must change with them.
- The page lives at `https://nordtronics.io/pocket-conquest/`; its source is moving into cabin-play as `pocket-conquest-page/index.html` under task 0292a. The page UI half of this task (fog reveal UI, barbarian rendering) builds on whatever page is current when this task is picked up (0292a's branch if it has landed, else the live page) — the staged reply must state which base the page half used.
- Design principle: paper-playable — every rule must work with dice, tokens, and simple arithmetic; no hidden or app-only state. Fog of war on paper is face-down tiles: shuffle the hidden contents pre-game, place them down, flip a tile when you explore it.
- Version: the current game is v1.0; this update ships as v1.1.

## Task

Implement fog of war and barbarians, then finish v1.1: the full rules, the version line, the live proof, and the review.

### Fog of war

- Camps, treasures, and towns start hidden (face-down). Capitals, hills, and plains are visible from the start.
- Hidden contents are randomised pre-game (the app randomises; on paper, shuffle and place face-down).
- Reveal rule: when a player stack moves adjacent to a hidden tile, flip it. A revealed tile stays revealed. A tile with a player stack on it is revealed.
- At setup, tiles adjacent to each capital are revealed, so neither side starts blind.
- Hidden contents are never shown to the other side until revealed. The bridge must enforce this in the state it serves each side (the page only renders what the state says is revealed).

### Barbarians

- 3 barbarian camps, hidden in the fog. Each camp starts with 2 barbarian armies.
- A camp is revealed when a player stack moves adjacent to its tile. A revealed camp and its stack are visible from then on.
- After each player's turn ends, each revealed barbarian stack moves 1 tile toward the nearest player stack or town (orthogonal; if two targets are equally near, move toward the lowest tile name, e.g. A1 before A2 — deterministic and paper-computable). If it enters a tile with a player stack, it attacks under the assault rules as the attacker. If it enters a town, it attacks the town's militia the same way.
- If barbarians defeat a town's militia, they occupy the town: it produces no income for anyone until a player stack defeats the occupying barbarians, at which point the town returns to normal with 0 militia and regrows under town growth.
- Defeating a camp's stack clears the camp; the tile becomes an ordinary plain, claimed by walking in under the normal empty-tile rule.
- Barbarian stacks never build, never research, never claim income, and never move onto a capital tile.

### Finish v1.1

- Full `rules.md`: the complete v1.1 rules (board, income, build, move, combat, treasures, tech, barbarians, fog, town growth, plus the version line), landing in cabin-play at `pocket-conquest-bridge/rules.md` on the branch, with the same file in `mailbox/files/0292c/` as evidence. Write it from the v1.1 spec text in parent 0292 (which contains all five features' rules) plus 0292b's tech section — do not invent rules beyond the spec.
- `/health` version: the bridge health response reports version 1.1.
- AI rules completeness: the bridge prompt carries the complete v1.1 rules, checked against `rules.md`. If a rule is in `rules.md` but not in the prompt, the AI plays a different game — that is a fail.
- Live proof: a scripted game through the Tailscale bridge URL covering fog + barbarians (and the board + growth from increment 1), with page render evidence for the fog UI and barbarian rendering.

## Success criteria

Each criterion is falsifiable — the staged reply lists each one with its evidence pointer.

- Fog: hidden tiles conceal camps, treasures, and towns until adjacent; capital-adjacent tiles are revealed at setup; revealed tiles stay revealed; the served state never leaks hidden contents to the other side.
- Barbarians: camps stay hidden until a stack moves adjacent; a revealed camp shows its 2-army stack; after a player's turn, barbarian stacks move toward the nearest target; clearing a camp leaves a plain; barbarians occupying a town stop its income until retaken.
- Full `rules.md` lands at `pocket-conquest-bridge/rules.md` and matches the prompt; a copy is in `mailbox/files/0292c/`.
- `/health` reports version 1.1.
- AI rules completeness: the bridge prompt contains the full v1.1 rules, checked against `rules.md`; the proof game shows the bridge agent using the new systems (reveals a fog tile by moving adjacent, responds to a revealed barbarian camp).
- Live proof runs through the Tailscale bridge URL; page render evidence shows the fog UI and barbarians.
- Copilot locked-lane review for the bridge passes (or the substitute reviewer is named).

## Constraints

- Paper-playable: no hidden or app-only state; every new rule must be playable with dice, tokens, and arithmetic.
- Cost: DeepSeek flash, thinking disabled, for the bridge agent — the funded key on the laptop. No new paid services, no new model providers. Newton pools are at 0% until Dec 4 and Copilot quota is exceeded (per 0292's blocked notes) — if Newton or Copilot are unavailable, build on DeepSeek and declare it exactly as 0292 declared it. The Copilot review step is still required (locked lane for the bridge, open lane for the page) or name the substitute reviewer used.
- Secrets never go in task files or staged replies. No merge without Stephen's word — the merge into one v1.1 branch is a separate step on his word, not part of this task. Juno deploys the page.

## Proof

- Branch SHA on origin, scripted proof-game output through the Tailscale bridge URL, page render evidence, the `rules.md` file in `mailbox/files/0292c/`, and the review passes. Pasted terminal output is a claim, not proof — use the branch SHA and the proof files.

## Reply format

- Staged reply: one verdict per success criterion (pass/fail + evidence pointer), the branch SHA, the Copilot review result, and any deviations from this spec with reasons.

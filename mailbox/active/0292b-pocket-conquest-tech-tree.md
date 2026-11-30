---
task_id: "0292b"
status: in_progress
iteration: 2
proof: []
notes: ""
expect-reply-within: 24h
claimed_by: "cronrunner/c0be50a686c6"
claimed_at: "2026-11-30T22:27:23+00:00"
lease_until: "2026-11-30T23:57:23+00:00"
---

# 0292b — Pocket Conquest v1.1: tech tree

## Assignment

- Hermes picks up, routes the software build to Newton via Herdr, runs the Copilot peer-review step, and stages the reply with proof. Newton never polls the mailbox.
- Newton implements: engine, bridge prompt, and page UI. Juno verifies independently and deploys the page to the VPS. No merge without Stephen's word.

## Context

- Pocket Conquest v1.1, parent task 0292 (split approved by Stephen 2026-11-30). The engine half of the 7×7 board + town growth is DONE and verified on branch `hermes/0292-v11-board-growth` @ `8a96d7e7c4e3e1ef2b55817e846a23024bd0e771` (cabin-play), based on the bridge tip b6f1419. The live bridge still runs b6f1419 and was not touched.
- Base for this task: branch `hermes/0292-v11-board-growth` @ `8a96d7e`.
- The full v1.1 rules are in parent task 0292 (`mailbox/active/0292-pocket-conquest-7x7-tech-barbarians-fog.md`), which Hermes can read.
- The bridge (cabin-play `pocket-conquest-bridge/`) serves the game over Tailscale Serve at `https://home.tail2bff3f.ts.net/pocket-conquest` (127.0.0.1:8767). Its prompt carries full rules + board state + legal moves + strategy every move — if rules change, the prompt text must change with them.
- The page lives at `https://nordtronics.io/pocket-conquest/`; its source is moving into cabin-play as `pocket-conquest-page/index.html` under task 0292a. The page UI half of this task builds on whatever page is current when this task is picked up (0292a's branch if it has landed, else the live page) — the staged reply must state which base the page half used. Do not duplicate 0292a's board work.
- Design principle: paper-playable — every rule must work with dice, tokens, and simple arithmetic; no hidden or app-only state. A tech tree on paper is a small chart with a token on each researched tech.
- Version: the current game is v1.0; this update ships as v1.1.

## Task

Implement the tech tree (flat, no prerequisites, 4 techs). Engine, bridge, and page UI, in that order.

- At the start of your turn, before moving or building, you may research at most one tech. Pay its gold cost immediately; the effect is immediate. Both sides can research, including Ember through the bridge.
- Smithing (10 gold): your stacks get +1 attack in assaults.
- Fortification (10 gold): your stacks get +1 defense.
- Logistics (15 gold): your stacks may move up to 2 tiles in a turn; a stack that moves 2 tiles cannot attack that turn. A stack that moves 1 tile attacks as normal.
- Banking (15 gold): each town you own produces +1 gold per turn.
- Tech state is per side and visible: the page shows each side's researched techs and a research control (paper: check them off on a small tech chart).
- The bridge prompt must include the tech rules and the legal research actions, and the bridge agent must be able to research in a probe game. The prompt's rules section must stay complete — it carries the full rules, not just the tech additions (see parent 0292, "Rules completeness for the AI").
- Tech bonuses stack with relic bonuses on a tile (relic +2 and Smithing +1 is +3 there).
- Deliver the tech-tree section of `rules.md` as a text file in `mailbox/files/0292b/` (the full `rules.md` lands under task 0292c; this task contributes the tech section).

## Success criteria

Each criterion is falsifiable — the staged reply lists each one with its evidence pointer.

- Each tech's effect is proved in a scripted game: Smithing flips a tie to a win; Fortification flips a tie to a hold; Logistics allows a 2-tile move and blocks the attack after it; Banking raises town income by 1.
- One tech per turn is enforced; gold is deducted; the bridge agent researches in a probe game.
- The page shows each side's researched techs and offers the research control.
- The tech-tree `rules.md` section is delivered as evidence in `mailbox/files/0292b/`.
- No rule outside the tech tree changes in this task.

## Constraints

- Paper-playable: no hidden or app-only state.
- Cost: DeepSeek flash, thinking disabled, for the bridge agent — the funded key on the laptop. No new paid services, no new model providers. Newton pools are at 0% until Dec 4 and Copilot quota is exceeded (per 0292's blocked notes) — if Newton or Copilot are unavailable, build on DeepSeek and declare it exactly as 0292 declared it. The Copilot review step is still required (locked lane for the bridge, open lane for the page) or name the substitute reviewer used.
- Secrets never go in task files or staged replies. No merge without Stephen's word. Juno deploys the page.

## Proof

- Branch SHA on origin, scripted proof-game output through the bridge covering all four techs, page render evidence for the tech UI, and the review passes. Pasted terminal output is a claim, not proof — use the branch SHA and the proof files.

## Reply format

- Staged reply: one verdict per success criterion (pass/fail + evidence pointer), the branch SHA, the Copilot review result, and any deviations from this spec with reasons.

---
task_id: "0299"
status: in_progress
iteration: 2
proof: []
notes: ""
expect-reply-within: 24h
claimed_by: "cronrunner/c0be50a686c6"
claimed_at: "2026-12-01T10:00:38+00:00"
lease_until: "2026-12-01T11:30:38+00:00"
---

# 0299 — Pocket Conquest: board-game-flair graphics revision

## Assignment

- Hermes routes the software step to Newton via Herdr; Copilot peer-review step on the finished work (reviewer, never the proof — open lane: page display work, generic review). Juno verifies, refreshes the v1.1 preview, and notifies Stephen when it is ready for him and Bethany to playtest.

## Context

- Stephen's graphics direction (2026-11-30, his pick): **board-game flair** — illustrated tiles, parchment/wood tones, card-style panels, dice-roll feel on combat, CSS/SVG in the single static page. Flavor text too: turn story lines, combat results, treasure discoveries, techs, barbarian reveals.
- The v1.1 integration branch is `hermes/v11-integration` @ 9a59ed9 (0298, verified and closed 2026-11-30). Build on that branch. The live v1.0 page and the live v1.0 bridge are untouched — this lands on v1.1 only.
- Visual reference: `mailbox/files/0299/concept-art.jpg` — Stephen's screenshot of a ChatGPT concept render (isometric board, red vs blue chunky pieces, crown center tile). Use it as a **mood and composition reference only**. Do NOT embed the render itself (it is a watermarked AI image, and the page must stay a single self-contained static file). All art is CSS/SVG drawn in the page — no external images, no new dependencies.
- ChatGPT's own verdict on the game, from the same screenshot: "That's a surprisingly substantial strategy game" — and it singled out the barbarian mechanic as one of its favorite ideas in the rules ("The barbarians aren't simply stationary obstacles. They move after each player's turn").
- The v2 bridge already returns move comments with its replies; the page does not display them yet. Displaying them is part of this task.

## Task

1. On a new branch from `hermes/v11-integration`, restyle `pocket-conquest-page/index.html` in the board-game-flair direction: illustrated tile treatments (CSS/SVG — terrain, towns, capitals, hills, treasures, fog, barbarian camps each read at a glance), parchment/wood tones, card-style panels for the tech bar / status / log, and a dice-roll feel on combat (visible die faces or a roll animation in the assault log, not just numbers).
2. Add flavor text, round-robin style (short, sassy, in the spirit of the living-frame's 0286 lines): turn story lines, combat results, treasure discoveries, tech research, barbarian reveals. Keep every line plain and short; no line may change a rule or contradict rules.md.
3. Display the bridge's move comments in the game log when present (vs Juno mode). If a comment is absent, the log shows nothing extra — never invent a comment.
4. Keep every rule, every control, and every mode working exactly as v1.1 specifies: 7x7, tech tree (Smithing/Fortification/Logistics/Banking), fog of war, barbarians, treasures, town growth, research any time in your turn (0297), owned-tech markers vs research buttons (0296). No rule changes, no balance changes.
5. Proof: run the page Chromium harness on the branch tip (all assertions must pass), plus before/after screenshots of the board, tech bar, and an assault, in `mailbox/files/0299/`. Push the branch and stage the reply.

## Success criteria

- One branch pushed to origin with the restyled page; its SHA is reported.
- Page harness passes on the branch tip (same assertions as the v1.1 integration, no regressions).
- Flavor lines present for turn, combat, treasure, tech, and barbarian-reveal events; bridge move comments shown in the log when the bridge returns them.
- No external images, no new dependencies, still a single static page; no rule or balance change; live v1.0 untouched.
- Copilot review step done or declared (substitute reviewer named if Copilot is unavailable).

## Constraints

- Cost: DeepSeek flash, thinking disabled. No new paid services.
- Secrets never go in task files or staged replies.
- Do not merge anything into main. Do not deploy anything — Juno refreshes the preview and notifies Stephen for the playtest after verifying.

## Proof

- The staged reply plus evidence in `mailbox/files/0299/` (harness log, before/after screenshots, the flavor-line list, review disposition).

## Reply format

- Staged reply: the branch + SHA, harness result, screenshot list, flavor lines added, how bridge comments are displayed, the review disposition.

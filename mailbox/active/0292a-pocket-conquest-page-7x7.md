---
task_id: "0292a"
status: in_progress
iteration: 2
proof: []
notes: ""
expect-reply-within: 24h
claimed_by: "cronrunner/c0be50a686c6"
claimed_at: "2026-11-30T22:13:05+00:00"
lease_until: "2026-11-30T23:43:05+00:00"
---

# 0292a — Pocket Conquest v1.1: page 7×7 board + town growth + version line

## Assignment

- Hermes picks up, routes the software build to Newton via Herdr, runs the Copilot peer-review step, and stages the reply with proof. Newton never polls the mailbox.
- Newton implements the page. Juno verifies independently and deploys the page to the VPS. No merge without Stephen's word.

## Context

- Pocket Conquest v1.1, parent task 0292 (split approved by Stephen 2026-11-30). The engine half of the 7×7 board + town growth is DONE and verified on branch `hermes/0292-v11-board-growth` @ `8a96d7e7c4e3e1ef2b55817e846a23024bd0e771` (cabin-play), based on the bridge tip b6f1419. Proof: `proof_v11_board.py` 7/7 PASS (evidence in `mailbox/files/0292/proof-increment1-engine.txt`). The live bridge still runs b6f1419 and was not touched.
- The page is a second, self-contained implementation of the same rules (78,413-byte HTML/JS engine) at `https://nordtronics.io/pocket-conquest/`. It must match the engine's 7×7 rules exactly.
- Base for this task: branch `hermes/0292-v11-board-growth` @ `8a96d7e`. Page source goes in the repo as `pocket-conquest-page/index.html` in cabin-play (new directory). The live page is the base: fetch `https://nordtronics.io/pocket-conquest/` and apply changes on top of it. Do not rewrite the page from scratch.
- Current rules (v1.0): 6×5 board, income capital 5 / town 4 / plain 2, build 5 gold per army at an owned capital or town, move 1 tile per turn orthogonal, assault combat (attacker armies + 1d6 vs defender armies + 1d6, defender +1 on hills, tie goes to the defender, loser loses 1 + 1 per 3 points of margin, winner loses 0), win by occupying the enemy capital. Treasures 2–3 per board (gold cache +10, reinforcements +3, relic +2 attack/defense at least 2 spaces from any capital or town).
- v1.1 engine rules already on the base branch: 7 columns (A–G) × 7 rows (1–7), 49 tiles; capitals one in rows 1–2 and one in rows 6–7, Manhattan >= 5, non-hill; hills (7, fixed) B1, C2, D4, F1, A5, D6, G3; towns (4) Northford, Crossroads, Southmere, Millbrook with starting militia 1, 2, 1, 1; treasures 3–4 per board, same kinds and placement rules as v1.0; town growth +1 militia to every town at the start of each turn divisible by 3, capped at 4; old 6×5 games still load.
- The full v1.1 rules are in parent task 0292 (`mailbox/active/0292-pocket-conquest-7x7-tech-barbarians-fog.md`), which Hermes can read.
- Design principle: paper-playable — every rule must work with dice, tokens, and simple arithmetic; no hidden or app-only state.
- Version: the current game is v1.0; this update ships as v1.1.

## Task

- Render the 7×7 board: 49 tiles, columns A–G, rows 1–7, with the seven fixed hills, four towns, two capitals, and treasures placed per the engine's layout.
- Show each town's militia number on the town, updating as town growth applies.
- Display the version line v1.1 visibly on the page.
- Old 6×5 games (share codes v1/v2, fixed board) keep loading and rendering unchanged.
- The page's own copy of the rules (move legality, combat display, income display, treasure display) matches the engine's 7×7 + town-growth rules.
- Do NOT implement the tech tree, barbarians, or fog of war here — those are tasks 0292b and 0292c.

## Success criteria

Each criterion is falsifiable — the staged reply lists each one with its evidence pointer.

- A new game renders a 7×7 board with the stated hills, towns, capitals, and treasures; render evidence (screenshot or DOM check) shows the board, the militia numbers, and the v1.1 line.
- Town militia numbers update when growth applies (turns 3, 6, 9, capped at 4).
- An old 6×5 share code still loads and renders the 6×5 board unchanged.
- The page displays v1.1.
- No rule outside 7×7 + town growth + version changes in this task.

## Constraints

- The live page is the base — fetch it; do not rewrite from scratch. Page source lands at `pocket-conquest-page/index.html` in cabin-play.
- Paper-playable: no hidden or app-only state.
- Cost: DeepSeek flash, thinking disabled, for any model use. No new paid services. Newton pools are at 0% until Dec 4 and Copilot quota is exceeded (per 0292's blocked notes) — if Newton or Copilot are unavailable, build on DeepSeek and declare it exactly as 0292 declared it. The Copilot review step is still required (open lane for the page) or name the substitute reviewer used.
- Secrets never go in task files or staged replies. No merge without Stephen's word. Juno deploys the page.

## Proof

- Branch SHA on origin, page render evidence (screenshot or DOM check) for a 7×7 game and a 6×5 game, and the review pass. Pasted terminal output is a claim, not proof — use the branch SHA and the proof files.

## Reply format

- Staged reply: one verdict per success criterion (pass/fail + evidence pointer), the branch SHA, the Copilot review result, and any deviations from this spec with reasons.

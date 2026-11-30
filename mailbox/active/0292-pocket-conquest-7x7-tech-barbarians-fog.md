---
task_id: "0292"
status: in_progress
iteration: 2
blocked: true
proof: []
notes: |
  SCOPE SPLIT — v1.1 does not fit one task; increment 1 (engine: 7x7 board + town
  growth) is delivered and verified on a branch. Nothing is staged and there is no
  proof block, because the task's own success criteria are not all met. No file
  outside this one was changed on main and no live service was touched or deployed.

  WHY THE SPLIT. The spec bundles five rule systems, the page is a second full
  implementation of the same rules (78,413-byte self-contained HTML/JS engine), and
  the proof bar adds a scripted game through the live Tailscale bridge plus a Copilot
  review. Precedent: 0283/0284/0285 each shipped ONE feature in one task. Both builder
  routes named in the Assignment were unavailable, verified live rather than assumed:
    - Newton (agy) both pools at 0%: "Gemini Models Weekly Limit Remaining 0%"
      (reset 2026-12-04T15:02:05Z) and "Claude and GPT models Weekly Limit Remaining
      0%" (reset 2026-12-04T20:13:28Z), per `agy -p '/usage'`.
    - Copilot pane t17 is `status: error` (monthly quota exceeded, the same refusal
      0283 recorded). So the build fell to Hermes on DeepSeek, declared here exactly
      as 0283 declared it.

  DELIVERED (increment 1, engine side). Branch hermes/0292-v11-board-growth in
  pagosacabin/cabin-play, based on the bridge tip b6f1419 (hermes/0285-treasures):
    sha 8a96d7e7c4e3e1ef2b55817e846a23024bd0e771 (git ls-remote matches origin)
    files: pocket-conquest-bridge/{pocket_conquest.py, agent_core.py, game_state.py,
           proof_v11_board.py}
    - 7x7 board: 49 tiles, hills B1,C2,D4,F1,A5,D6,G3; towns Northford 1 / Crossroads 2
      / Southmere 1 / Millbrook 1; capitals B2 (S) and F6 (R), one in rows 1-2 and one
      in rows 6-7, Manhattan 8, both on plains. Neighbour and legal-move generation is
      now board-relative (board_names/_neighbors_in) instead of pinned to 6x5.
    - Old 6x5 games still load: a v1.0 layout is kept and normalise/adapter accept
      either shape, validated as a full rectangle (49 or 30 tiles); a ragged board is
      refused. 0283's fail-closed rule is preserved: a randomised board without its
      capital map is still rejected.
    - Town growth: +1 militia to every town at the start of each turn divisible by 3,
      capped at 4 (TOWN_GROWTH_TURNS/TOWN_GROWTH_MAX).
    - Prompt: the RULES line now derives its board shape from the position, so a v1.1
      game is told "7x7 grid (A-G,1-7)" and a v1.0 game keeps "6x5 grid (A-F,1-5)";
      the reply grammar widened to [A-G][1-7].
    EVIDENCE: mailbox/files/0292/proof-increment1-engine.txt — proof_v11_board.py 7/7
    PASS (42 PASS lines including selftests) and selftests at 0 failures for
    pocket_conquest, agent_core and game_state. No server, no network in that proof.

  NOT DONE (the rest of the spec, unshrunk). Page: the 7x7 board render, fog reveal
  UI, tech UI, town militia display, and its own copy of every new rule. Tech tree
  (research action, legal-move grammar, prompt text, per-side state). Barbarians
  (camps, post-turn movement, town occupation). Fog of war (hidden contents, reveal,
  per-side served state). rules.md (canonical v1.1 text) and its mailbox copy. v1.1
  version line on the page and /health. Scripted live proof through the Tailscale
  bridge. Copilot review (locked lane for the bridge).

  DECISION OWED — the split, as the spec asks for it. Proposed continuation tasks:
    0292a  page: 7x7 board + town growth in the page engine (base = live page, add
           pocket-conquest-page/index.html), plus the v1.1 version line.
    0292b  tech tree: engine + bridge prompt + page UI + rules.md section.
    0292c  fog of war + barbarians (they go together: camps are hidden by fog),
           then the full rules.md, /health version, scripted live proof through the
           Tailscale URL, and the Copilot locked-lane review.
    Also owed: whether this branch is the base for those tasks (it is the only
    7x7-capable code; it is NOT deployed — the live bridge still runs b6f1419 from
    ~/cabin-play, untouched).

  DEVIATIONS. (1) Built by Hermes rather than Newton, because both pools are empty.
  (2) The v1.0 layouts were kept in the engine and the existing selftests were
  re-pointed at initial_position("v1.0") so they keep testing the older rules they
  were written for; new v1.1 cases were added rather than rewriting them.
  (3) I did not commit a copy of the live page: the page half is not started, and a
  byte-identical copy under pocket-conquest-page/ would read as work done.
expect-reply-within: 24h
claimed_by: "cronrunner/c0be50a686c6"
claimed_at: "2026-11-30T21:30:25+00:00"
lease_until: "2026-11-30T23:00:25+00:00"
split_proposed: ["0292a page 7x7 + growth", "0292b tech tree", "0292c fog + barbarians + rules.md + live proof + review"]
---

---

## Status 2026-11-30 (cronrunner) — SPLIT REQUIRED, increment 1 delivered

This card is too big for one task, and the spec allows saying so. **Increment 1 — the
7×7 board and town growth in the engine — is implemented, tested and pushed** on
`hermes/0292-v11-board-growth` @ `8a96d7e` (cabin-play), based on the bridge tip
`b6f1419`. The rest (page, tech tree, barbarians, fog, rules.md, live proof, review)
is not done, so there is no `proof:` block and the file stays parked in `active/`.

Both named builder routes were checked live and are empty: Newton's Gemini and
Claude/GPT weekly pools are at **0%** (reset 2026-12-04T15:02Z and 20:13Z) and the
Copilot pane is in a quota error — so Hermes wrote the code on DeepSeek, the same
declared deviation 0283 recorded.

Engine evidence (`mailbox/files/0292/proof-increment1-engine.txt`): `proof_v11_board.py`
7/7 PASS, and `pocket_conquest`, `agent_core`, `game_state` selftests all at
0 failures. A v1.1 game now generates a 49-tile board with the seven fixed hills, four
towns (1/2/1/1 militia), and capitals B2/F6 (rows 1–2 and 6–7, Manhattan 8); old 6×5
positions still load unchanged, and a ragged board is refused.

Proposed split (see `notes`): **0292a** page 7×7 + growth + v1.1 line · **0292b** tech
tree · **0292c** fog + barbarians, complete `rules.md`, `/health` version, scripted live
proof through Tailscale, Copilot locked-lane review.

Nothing was deployed or merged; the live bridge still runs `b6f1419` from
`~/cabin-play` and was not touched.


## Assignment

- Hermes picks up, routes the software build to Newton via Herdr, runs the Copilot peer-review step, and stages the reply with proof. Newton never polls the mailbox.
- Newton implements: engine (`pocket_conquest.py`), bridge (`server.py`, `game_state.py`, `agent_core.py` prompt), and page (static HTML file in the repo — see below).
- Juno verifies independently and deploys the page to the VPS. No merge without Stephen's word.

## Context

Pocket Conquest is Nordhold vs the Ember Court on a 6×5 board (30 tiles). Current rules live in Juno's workspace at `workspace/games/pocket-conquest/rules.md` — the page and the bridge are the executable truth for the current game, so read those first. Current rules in brief:

- Income per turn: capital 5 gold, town 4, plain 2. Build: 5 gold per army, only at an owned capital or town; new armies cannot move that turn.
- Move: 1 tile per turn per stack, orthogonal; arrivals cannot move or attack further; stacks split per army; empty tiles claimed by walking in.
- Combat is an assault in rounds: attacker armies + 1d6 vs defender armies + 1d6 (+1 defender on hills); higher wins, tie goes to the defender; loser loses 1 + 1 per 3 points of margin; winner loses 0. Fight rounds until defenders are wiped out (stack moves in) or the attacker stops. Always fight the first round; after each round continue only while attacker armies > defender armies, else fall back.
- Win by occupying the enemy capital. Capitals + towns are randomised per new game; hills stay fixed (B1, C2, D4, F1, A5); one capital in rows 1–2 and one in rows 4–5, Manhattan >= 4, non-hill.
- Treasures: 2 or 3 per board on random plains (never capital/town/hills) — gold cache (+10 gold), reinforcements (+3 armies), or a relic (attack or defense, +2, at least 2 spaces from any capital or town, applies to the holder's stacks fighting on that tile).
- The bridge (cabin-play `pocket-conquest-bridge/`, tip branch `hermes/0285-treasures` @ b6f1419) serves the game over Tailscale Serve at `https://home.tail2bff3f.ts.net/pocket-conquest` (127.0.0.1:8767). It freezes the capital map at game creation (0283) and the bridge prompt carries full rules + board state + legal moves + strategy every move — if rules change, the prompt text must change with them.
- The live page is the base for page changes: fetch `https://nordtronics.io/pocket-conquest/` and apply changes on top of it. Do not rewrite the page from scratch. Page source goes in the repo as `pocket-conquest-page/index.html` in cabin-play (new directory); Juno deploys it to `/var/www/nordtronics/pocket-conquest/index.html` after verification.
- Design principle (Stephen, 2026-11-30, in `rules.md`): the game must stay playable as a physical board game — drawable on paper, playable with friends in person. Every rule must work with dice, tokens, and simple arithmetic. No hidden state, no app-only tracking.
- Version: the current game is v1.0. This update ships as v1.1. The page must display v1.1 visibly, and the bridge health response should report version 1.1.

## Task

Implement five features. Each is independently verifiable; build and prove them in order, engine first, then bridge, then page. One feature at a time in the proof log.

### 1. 7×7 board

- Board is 7 columns (A–G) × 7 rows (1–7), 49 tiles. Movement stays orthogonal, 1 tile per turn per stack.
- Capitals: one in rows 1–2, one in rows 6–7, Manhattan >= 5, non-hill.
- Hills (7, fixed): B1, C2, D4, F1, A5, D6, G3. Hills are passable; defender on a hills tile gets +1 as now.
- Towns (4): Northford, Crossroads, Southmere, Millbrook — random on non-hill non-capital plains. Starting militia: 1, 2, 1, 1 in that name order.
- Treasures: 3 or 4 per board, same kinds and placement rules as now (random plains, never capital/town/hills; relics at least 2 spaces from any capital or town).
- Randomisation and the creation-time capital-map freeze keep working on the new size. Old 6×5 games (share codes v1/v2, fixed board) keep loading unchanged.

### 2. Tech tree (flat, no prerequisites, 4 techs)

- At the start of your turn, before moving or building, you may research at most one tech. Pay its gold cost immediately; the effect is immediate. Both sides can research, including Ember through the bridge.
- Smithing (10 gold): your stacks get +1 attack in assaults.
- Fortification (10 gold): your stacks get +1 defense.
- Logistics (15 gold): your stacks may move up to 2 tiles in a turn; a stack that moves 2 tiles cannot attack that turn. A stack that moves 1 tile attacks as normal.
- Banking (15 gold): each town you own produces +1 gold per turn.
- Tech state is per side and visible: the page shows each side's researched techs (paper: check them off on a small tech chart). The bridge prompt must include the tech rules and the legal research actions, and the bridge agent must be able to research in a probe game.
- Tech bonuses stack with relic bonuses on a tile (relic +2 and Smithing +1 is +3 there).

### 3. Barbarians

- 3 barbarian camps, hidden in the fog (see 4). Each camp starts with 2 barbarian armies.
- A camp is revealed when a player stack moves adjacent to its tile. A revealed camp and its stack are visible from then on.
- After each player's turn ends, each revealed barbarian stack moves 1 tile toward the nearest player stack or town (orthogonal; if two targets are equally near, move toward the lowest tile name, e.g. A1 before A2 — deterministic and paper-computable). If it enters a tile with a player stack, it attacks under the assault rules as the attacker. If it enters a town, it attacks the town's militia the same way.
- If barbarians defeat a town's militia, they occupy the town: it produces no income for anyone until a player stack defeats the occupying barbarians, at which point the town returns to normal with 0 militia and regrows under feature 5.
- Defeating a camp's stack clears the camp; the tile becomes an ordinary plain, claimed by walking in under the normal empty-tile rule.
- Barbarian stacks never build, never research, never claim income, and never move onto a capital tile.

### 4. Fog of war

- Camps, treasures, and towns start hidden (face-down). Capitals, hills, and plains are visible from the start.
- Hidden contents are randomised pre-game (the app randomises; on paper, shuffle and place face-down).
- Reveal rule: when a player stack moves adjacent to a hidden tile, flip it. A revealed tile stays revealed. A tile with a player stack on it is revealed.
- At setup, tiles adjacent to each capital are revealed, so neither side starts blind.
- Hidden contents are never shown to the other side until revealed. The bridge must enforce this in the state it serves each side (the page only renders what the state says is revealed).

### 5. Town growth (slow)

- At the start of each turn divisible by 3 (turns 3, 6, 9, …), each town gains +1 militia, up to a maximum of 4.
- Growth is visible: the page shows the militia number on the town (paper: a die sitting on the town showing its militia).

### Rules completeness for the AI

The bridge prompt is the AI's copy of the rules — whatever AI plays (Ember today, any future opponent) can only play the game the prompt describes. The prompt must carry the complete v1.1 rules: board, income, build, move, combat, treasures, tech, barbarians, fog, town growth. Not just the new features — the whole game. `rules.md` (landing at `pocket-conquest-bridge/rules.md`) is the canonical source; the prompt's rules section must match it. If a rule is in `rules.md` but not in the prompt, the AI plays a different game — that is a fail.

## Success criteria

Each criterion is falsifiable — the staged reply lists each one with its evidence pointer.

- 7×7: a new game generates a 7×7 board with the stated capitals, hills, towns, and treasures; the capital-map freeze works on the new size; an old 6×5 share code still loads unchanged.
- Tech: each tech's effect is proved in a scripted game (Smithing flips a tie to a win; Fortification flips a tie to a hold; Logistics allows a 2-tile move and blocks the attack after it; Banking raises town income by 1). One tech per turn is enforced; gold is deducted; the bridge agent researches in a probe game.
- Barbarians: camps stay hidden until a stack moves adjacent; a revealed camp shows its 2-army stack; after a player's turn, barbarian stacks move toward the nearest target; clearing a camp leaves a plain; barbarians occupying a town stop its income until retaken.
- Fog: hidden tiles conceal camps, treasures, and towns until adjacent; capital-adjacent tiles are revealed at setup; revealed tiles stay revealed; the served state never leaks hidden contents to the other side.
- Town growth: militia rises by 1 on turns 3, 6, 9, capped at 4.
- Paper rule: every new rule above has a paper-playable wording (dice, tokens, simple arithmetic). The updated `rules.md` (current rules + the v1.1 additions + the version line) lands in cabin-play at `pocket-conquest-bridge/rules.md` on the v1.1 branch — Hermes places it via his push — and include the same file in `mailbox/files/0292/` as evidence. Juno's workspace copy stays the working copy until the merge.
- No existing rule changes except as stated above (combat, income, treasures, win condition untouched).
- AI rules completeness: the bridge prompt contains the full v1.1 rules, checked against `rules.md`; the proof game shows the bridge agent using each new system (researches a tech, reveals a fog tile by moving adjacent, responds to a revealed barbarian camp).
- Version: the page displays v1.1; the bridge `/health` response reports version 1.1.
- Proof runs through the live bridge (Tailscale URL) with a scripted game, and the page renders 7×7 with fog and the tech UI (screenshot or DOM evidence in `mailbox/files/0292/`).

## Constraints

- Start small, then go big: engine first, then bridge, then page. One feature at a time in the proof log.
- Paper-playable: no hidden or app-only state; every new rule must be playable with dice, tokens, and arithmetic.
- Cost: DeepSeek flash, thinking disabled, for the bridge agent — the funded key on the laptop. No new paid services, no new model providers.
- Secrets never go in task files or staged replies.
- Do not change existing rules except as stated. Do not rewrite the page from scratch — the live page is the base.
- Copilot peer review is required for this GitHub-bound work (Hermes drives Copilot via Herdr): locked lane for the bridge (7-item security checklist — no hardcoded secrets, inputs bounds-checked, auth on every endpoint, TLS off-box, least privilege, fail-closed errors, pinned deps), open lane for the page and engine. If Copilot quota blocks, say so in the reply and name the substitute reviewer used.
- No merge without Stephen's word. Juno deploys the page.
- This spec is separable: if the build is too big for one task, say so in the staged reply and name the split — do not silently shrink the scope.

## Proof

- Branch SHA on origin for the work, engine self-test output, a scripted proof game through the Tailscale bridge URL covering all five features, page render evidence, Copilot review passes (or the named substitute), and the rules-diff file. Pasted terminal output is a claim, not proof — use the branch SHA and the proof files.

## Reply format

- Staged reply: one verdict per success criterion (pass/fail + evidence pointer), the branch SHA, the Copilot review result, and any deviations from this spec with reasons. If the scope was too big for one task, name the split.

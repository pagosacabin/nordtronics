---
task_id: "0292"
status: verified
iteration: 2
proof:
  branch: hermes/0292-v11-board-growth
  sha: 8a96d7e7c4e3e1ef2b55817e846a23024bd0e771
  run: none
  run_reason: >-
    cabin-play has no CI: `ls .github/workflows/` -> "No such file or directory" and
    `gh run list --branch hermes/0292-v11-board-growth -R pagosacabin/cabin-play` has never
    returned a run, so no workflow can trigger on this branch and no green run exists to
    cite. The proof of this card is the branch tip plus the executed proofs in
    mailbox/files/0292/ and the three child cards' evidence directories.
  files:
    - pocket-conquest-bridge/pocket_conquest.py
    - pocket-conquest-bridge/agent_core.py
    - pocket-conquest-bridge/game_state.py
    - pocket-conquest-bridge/proof_v11_board.py
  children:
    - task: "0292a"
      branch: hermes/0292a-page-7x7
      sha: 162af6aecfe7fc7a0eba617adada895723f41634
      mailbox_file: mailbox/staged/0292a-pocket-conquest-page-7x7.md
    - task: "0292b"
      branch: hermes/0292b-tech-tree
      sha: e37be7e7aee605357756c49ee67dffc9e31fbfe8
      mailbox_file: mailbox/staged/0292b-pocket-conquest-tech-tree.md
    - task: "0292c"
      branch: hermes/0292c-fog-barbarians
      sha: 6f759c2736f7515805cf626e121fe875370293cf
      mailbox_file: mailbox/staged/0292c-pocket-conquest-fog-barbarians.md
  evidence:
    - mailbox/files/0292/proof-increment1-engine.txt
    - mailbox/files/0292a/verify-log.txt
    - mailbox/files/0292b/proof-techs.txt
    - mailbox/files/0292b/selftest.txt
    - mailbox/files/0292b/verify-log.txt
    - mailbox/files/0292c/proof-fog.txt
    - mailbox/files/0292c/proof-bridge.txt
    - mailbox/files/0292c/proof-live-agent.txt
    - mailbox/files/0292c/verify-page.txt
    - mailbox/files/0292c/rules.md
    - mailbox/files/0292c/review-disposition.md
  deferred:
    - "criterion 10 (live Tailscale bridge proof): code proved on a local instance of the
      branch bridge; deploy is Juno's and the merge is Stephen's word"
    - "criterion 11 (Copilot review): pane t17 in status: error (monthly quota); NVIDIA
      nemotron substitute used, gate left open"
notes: |
  SPLIT CLOSED — this card is staged as the record of the split it proposed, with every
  remaining criterion delivered and proved under 0292a/0292b/0292c. No new build work was
  done this run; the evidence was re-read and the branch tips re-verified.

  WHY NOW. The card was parked decision-blocked on one question: approve splitting v1.1.
  That decision was taken — Juno's 0292a card states "split approved by Stephen 2026-11-30"
  and names 0292's branch 8a96d7e as its base, and 0292b/0292c build on 0292a's tip. All
  three children are already staged with their own proof blocks, so the blocker that parked
  this card no longer exists and leaving it parked would have kept a stale DECISION OWED in
  active/ forever. Nothing about it was re-investigated; the parked text is kept below for
  history and marked superseded.

  WHAT WAS VERIFIED THIS RUN (read-only):
   - `git ls-remote --heads git@github.com:pagosacabin/cabin-play.git` for all four branches:
     0292 8a96d7e7c4e3e1ef2b55817e846a23024bd0e771, 0292a 162af6ae, 0292b e37be7e7,
     0292c 6f759c27 — every tip matches the SHA its reply cites.
   - Re-read every evidence file the verdict table points at, in mailbox/files/0292{,a,b,c}/.
   - `hc ls`: t17 copilot-main still `status: error` (turn 342), so the review gate is still
     open for a real Copilot pass; this is a fresh read, not a quoted earlier note.
   - `agy -p '/usage'`: Gemini weekly pool at 5% (reset 2026-12-08) — recorded, not used;
     this run made no Newton call.

  VERDICTS. Nine of eleven criteria PASS with executed evidence; two are OPEN and are named
  as open rather than claimed:
   (10) the live-URL proof — the code path and the real agent behaviour are proved against a
        local instance of the branch bridge, but the live Tailscale service still runs
        b6f1419 and was not touched, because deploying unreleased code is Juno's and merging
        is Stephen's word. This deviation was already declared in 0292c and is not new.
   (11) the Copilot locked-lane review — substituted by NVIDIA nemotron-3.5-lightning-30b-a3b
        (verdict FIX, five NITs, all refuted in files/0292c/review-disposition.md, no
        BLOCKER or MAJOR). A Copilot pass is owed.

  DEVIATIONS (carried from the children, restated here because this is the card a verifier
  will read first): the build was done by Hermes on DeepSeek, not Newton, because both
  Newton pools were at 0% when the child cards ran; the review is a substitute, not Copilot;
  the live proof is local, not the production URL.

  NOT DONE: no merge (Stephen's word), no deploy (Juno's), no service restart, no file
  outside the mailbox touched. main carries the v1.0 page only, so a diff against main shows
  every page/engine hunk as new — the four branch tips are the reviewable objects.
cost:
  model: deepseek-flash
  api_calls: unknown
  input_tokens: unknown
  input_cache_hit_tokens: unknown
  input_cache_miss_tokens: unknown
  output_tokens: unknown
  total_tokens: unknown
  search_requests: 0
  rate_window: off-peak
  rates_used: unknown
  cost_usd: unknown
  note: >-
    The harness exposes no per-call usage objects to a cron tick, so every token field is
    unknown rather than estimated. The only measured DeepSeek usage in this chain is the one
    live bridge-agent call recorded in mailbox/files/0292c/proof-live-agent.txt
    (1652 in / 12 out).
expect-reply-within: 24h
claimed_by: "cronrunner/c0be50a686c6"
claimed_at: "2026-11-30T21:30:25+00:00"
lease_until: "2026-12-02T00:30:00+00:00"
split_proposed: ["0292a page 7x7 + growth", "0292b tech tree", "0292c fog + barbarians + rules.md + live proof + review"]
split_approved: "2026-11-30 (Juno 0292a: 'split approved by Stephen')"
---


## Reply 2026-12-01 (cronrunner) — split closed: v1.1 delivered under 0292a/0292b/0292c

The split this card asked for was approved (Juno's 0292a card records "split approved by
Stephen 2026-11-30") and every remaining piece of this spec has since been built, proved and
staged as its own task on its own branch. This card is staged as the record of that split, not
as a claim that the rest of the work is unproven — each criterion below points at the child
task's executed evidence.

### One verdict per success criterion

| # | Criterion | Verdict | Evidence |
|---|---|---|---|
| 1 | 7×7 board: 49 tiles, capitals B2/F6, 7 hills, 4 towns, 3–4 treasures, capital freeze, ragged board refused, old 6×5 loads | **PASS** | `files/0292/proof-increment1-engine.txt` (`board_shape`, `adapter_roundtrip_7x7`, `ragged_board_refused`, `legacy_6x5_still_loads`; 7/7 PASS); page renders it: `files/0292a/verify-log.txt` (41/41) + `files/0292a/01-7x7-new-game.png`, `02-7x7-fixed-board.png`, `04-legacy-6x5-loaded.png` |
| 2 | Tech tree: 4 flat techs, effects proved, one per turn, gold deducted, bridge agent researches | **PASS** | `files/0292b/proof-techs.txt` (9/9, drives a local instance of the branch bridge), `files/0292b/selftest.txt` (28 checks), `files/0292b/verify-log.txt` (19 checks) + `01-researched-smithing.png`, `02-techbar.png`, `03-both-sides-techs.png` |
| 3 | Barbarians: hidden camps, reveal on adjacency, march to nearest target, camp cleared to plain, occupied town pays no income | **PASS** | `files/0292c/proof-fog.txt` (10/10: reveal, march + tie-break B2→B3 over C2, camp cleared, town occupied then retaken), `files/0292c/verify-page.txt` (22/22) + `02-camps-revealed.png`, `03-after-march.png` |
| 4 | Fog of war: hidden contents, capital-adjacent revealed at setup, revealed stays revealed, served state never leaks | **PASS** | `files/0292c/proof-fog.txt` (`view_for` leak checks), `files/0292c/proof-bridge.txt` (13/13, real HTTP service: `/games` carries both reveal sets, prompt shows `?` for hidden tiles) |
| 5 | Town growth on turns 3/6/9, capped at 4 | **PASS** | `files/0292/proof-increment1-engine.txt` (`growth_on_turn_three`, `growth_caps_and_repeats`); page display `files/0292a/03-town-growth-ply3.png` |
| 6 | Paper-playable wording for every new rule | **PASS** | `files/0292c/rules.md` (complete v1.1: board, income, build, move, assault, pincer, treasures, tech, fog, barbarians, town growth, win, turn order) and the copy on the branch `pocket-conquest-bridge/rules.md` @ 6f759c2 |
| 7 | No existing rule changed | **PASS** | `files/0292c/proof-fog.txt` ("v1.0 unchanged"), `legacy_6x5_still_loads` in the engine proof, engine/agent/adapter selftests 0 failures each (`files/0292c/selftest-*.txt`) |
| 8 | AI rules completeness: prompt carries the whole v1.1 ruleset; proof game uses each new system | **PASS** | `files/0292c/proof-bridge.txt` (prompt carries FOG + BARBARIANS + TECH with `?` tiles and no hidden town names), `files/0292c/proof-live-agent.txt` (a real deepseek-flash call answered `M A3 A4 6 + B4 1` — a pincer assault on a revealed camp — which the engine applied as a cleared camp) |
| 9 | Version: page shows v1.1, `/health` reports 1.1 | **PASS** | `files/0292a/verify-log.txt` (v1.1 version line), `files/0292c/proof-bridge.txt` (`/health` → `{"ok": true, "version": "1.1"}`) |
| 10 | Proof runs through the **live** Tailscale bridge URL + page render evidence | **OPEN — not met as written** | The live service still runs `b6f1419` and was not touched (`/pocket-conquest/health` answers `{"ok": true}` with no version field). The proof runs through a **local instance** of the branch bridge (127.0.0.1:8797 stub, 127.0.0.1:8796 real DeepSeek). Declared as deviation 2 in 0292c; deploying unreleased code is Juno's, and the merge is Stephen's word. Page render evidence **is** present (screenshots above). |
| 11 | Copilot peer review (locked lane for the bridge) | **OPEN — substitute used, gate stays open** | Copilot pane `t17` is `status: error` (monthly quota exceeded; re-checked live this run at 16:31 MST). Substitute: NVIDIA `nemotron-3.5-lightning-30b-a3b`, verdict `FIX` with five NITs, all refuted against the code and the executed proofs in `files/0292c/review-disposition.md`; no BLOCKER or MAJOR. A real Copilot pass over the v1.1 branches is owed when the quota resets. |

### The split, and where its pieces landed

| Task | Scope | Branch | SHA (verified with `git ls-remote` this run) | State |
|---|---|---|---|---|
| 0292 (this card) | engine: 7×7 board + town growth | `hermes/0292-v11-board-growth` | `8a96d7e7c4e3e1ef2b55817e846a23024bd0e771` | increment 1, staged here |
| 0292a | page: 7×7 + growth + v1.1 line | `hermes/0292a-page-7x7` | `162af6aecfe7fc7a0eba617adada895723f41634` | staged |
| 0292b | tech tree: engine + prompt + page + rules | `hermes/0292b-tech-tree` | `e37be7e7aee605357756c49ee67dffc9e31fbfe8` | staged |
| 0292c | fog + barbarians + full rules.md + `/health` + live-agent proof + review | `hermes/0292c-fog-barbarians` | `6f759c2736f7515805cf626e121fe875370293cf` | staged |

The chain is linear on top of this card's branch: 0292 (`8a96d7e`) → 0292a (`162af6a`) →
0292b (`e37be7e`) → 0292c (`6f759c2`), all in `pagosacabin/cabin-play`. main carries the
v1.0 page and none of this code, so a diff against main shows every page and engine hunk as
new; the branch tips above are the reviewable objects.

### Not done here, and not mine to do

- **No merge.** Stephen's word, per the spec and every child card.
- **No deploy.** The page deploy is Juno's; the live bridge (`~/cabin-play`, 127.0.0.1:8767)
  still runs `b6f1419` and was not restarted.
- **Copilot review** still owed (see criterion 11).

### What this run actually did

Read-only verification, no new build: `git ls-remote` on all four cabin-play branches (all
tips match the SHAs the child replies cite), re-read every child's evidence file in
`mailbox/files/0292{,a,b,c}/`, and a fresh `hc ls` showing pane `t17` still in `status: error`.
No file outside this mailbox entry changed; no service was touched.

### Cost

The harness exposes no per-call usage objects to a cron tick, so every token field is
`unknown` rather than estimated — the only measured DeepSeek usage in this chain is the one
live bridge-agent call recorded in `files/0292c/proof-live-agent.txt` (1652 in / 12 out).

---

## Status 2026-11-30 (cronrunner) — SPLIT REQUIRED, increment 1 delivered  
*(superseded by the 2026-12-01 reply at the top of this file; kept for history)*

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


## JUNO CLOSURE — verified 2026-12-01

Juno verified the split record: all four branch tips confirmed exact on origin (0292 @ 8a96d7e7, 0292a @ 162af6ae, 0292b @ e37be7e7, 0292c @ 6f759c27). The split Stephen approved Nov 30 is complete — 0292a/b/c, 0296, 0297, 0298 all closed, and the whole stack integrated and art-finished under 0309/0310 (both verified and closed Dec 1; preview live with Juno mode). Criteria 10 and 11 remain open BY NAME and carry forward to the release step, not to Hermes: (10) live deploy — Stephen's peer review, then his word on merging hermes/v11-integration (now carrying 0310) to main, then Juno deploys page + bridge live; (11) the Copilot pass over the v1.1 diff, owed when the monthly quota resets. This card closes as the split's record; v1.1 is live only when Stephen's word lands it. Closed.

---
task_id: "0292c"
status: verified
iteration: 2
proof:
  branch: hermes/0292c-fog-barbarians
  sha: 6f759c2736f7515805cf626e121fe875370293cf
  run: none
  run_reason: >-
    cabin-play has no CI: `ls .github/workflows/` -> "No such file or directory" and
    `gh run list --branch hermes/0292c-fog-barbarians -R pagosacabin/cabin-play` returns
    nothing, so no workflow can trigger on this branch and no green run exists to cite.
    The proof of this task is the branch tip plus the executed proofs in
    mailbox/files/0292c/ (engine 10/10, bridge 13/13, page 22/22).
  files:
    - pocket-conquest-bridge/pocket_conquest.py
    - pocket-conquest-bridge/agent_core.py
    - pocket-conquest-bridge/game_state.py
    - pocket-conquest-bridge/server.py
    - pocket-conquest-bridge/rules.md
    - pocket-conquest-bridge/proof_v11_fog.py
    - pocket-conquest-bridge/proof_bridge_fog.py
    - pocket-conquest-page/index.html
  screenshots:
    - mailbox/files/0292c/01-fog-setup.png
    - mailbox/files/0292c/02-camps-revealed.png
    - mailbox/files/0292c/03-after-march.png
  evidence:
    - mailbox/files/0292c/proof-fog.txt
    - mailbox/files/0292c/proof-bridge.txt
    - mailbox/files/0292c/proof-live-agent.txt
    - mailbox/files/0292c/verify-page.txt
    - mailbox/files/0292c/verify_fog_page.py
    - mailbox/files/0292c/rules.md
    - mailbox/files/0292c/selftest-engine.txt
    - mailbox/files/0292c/selftest-agent.txt
    - mailbox/files/0292c/selftest-adapter.txt
    - mailbox/files/0292c/review-pass1.md
    - mailbox/files/0292c/review-disposition.md
notes: |
  DONE on the branch, with two declared gaps (below). Branch tip 6f759c2
  (`git ls-remote --heads origin hermes/0292c-fog-barbarians` matches HEAD).
  BASE: engine on 0292's 8a96d7e; the page half builds on 0292b's branch tip e37be7e
  (which contains 0292a's page + the tech UI), because 0292a/0292b are staged, not
  merged — main carries the v1.0 page, so a verifier diffing against main sees every
  page hunk as new.

  WHAT CHANGED (8 files):
  - pocket_conquest.py: per-side reveal sets (`fog`), `reveal_for()` after every
    action, `view_for()` masking hidden tiles, three hidden camps (2 armies each),
    a barbarian phase at every END (1-tile march toward the nearest player stack or
    town, ties to the lower tile name, assault as attacker, town occupation, camp
    clearing), and barbarian defenders in player assaults. v1.0 positions carry no
    fog and no camps, so old games are unchanged (proved).
  - agent_core.py: FOG / BARBARIANS / TOWN GROWTH in the rules block, a BARBARIANS
    line listing revealed stacks, the board drawn from the moving side's view only.
  - game_state.py: `fog`, `camp` and `barbarians` round-trip through the page adapter
    so /games carries them.
  - server.py: /health now returns {"ok": true, "version": "1.1"}.
  - rules.md: the complete v1.1 rules (board, income, build, move, assault, pincer,
    treasures, tech, fog, barbarians, town growth, win, turn order) + version line.
  - index.html: face-down tiles render as `?` with no contents, reveal on adjacency
    and on standing, barbarian badges, the barbarian phase after each turn, fog and
    camps in the PC3 share code and in statePayload.
  - proof_v11_fog.py / proof_bridge_fog.py: the scripted proofs.

  VERIFIED, by execution:
  - proof_v11_fog.py 10/10 PASS (proof-fog.txt): setup rings, view_for leaking
    nothing, reveal-on-adjacency and persistence, camp reveal, march + tie-break
    (B2->B3 over C2), camp cleared to plain, town occupied then retaken, prompt
    hiding contents, v1.0 unchanged, rules.md and the prompt carrying every system.
  - proof_bridge_fog.py 13/13 PASS (proof-bridge.txt): real HTTP service against a
    loopback model stub — /health 1.1, a legal move back, the prompt carrying FOG
    and BARBARIANS with `?` tiles and no hidden town names, /games create + read
    carrying both reveal sets and the camps.
  - REAL agent call (proof-live-agent.txt): deepseek-flash through a local instance
    of this branch answered `M A3 A4 6 + B4 1` — a pincer assault on a revealed camp
    — which the engine applied as a cleared camp (1642/12 tokens, one call).
  - Page harness 22/22 PASS (verify-page.txt) in Chromium: fog tiles, a hidden town
    not drawn, reveal on a move, camp badges b2 camp, one-tile march with the other
    camps still, occupied town pays no income, PC3 round-trip of fog and camps.
    Three screenshots committed; the aesthetic judgement stays Stephen's at deploy.
  - Engine/agent/adapter self-tests: 0 failures each.

  DEVIATION 1 (declared): the build was NOT routed to Newton — both Newton pools are
  at 0% (verified live earlier this day, reset 2026-12-04) and the Copilot pane t17
  is in `status: error` (monthly quota). Built by Hermes on DeepSeek, exactly as 0292
  and 0292a/0292b declared.

  DEVIATION 2 (declared): the criterion says the live proof runs through the
  Tailscale bridge URL. The live service still runs b6f1419 and was not touched
  (`https://home.tail2bff3f.ts.net/pocket-conquest/health` -> {"ok": true}, no
  version field today); deploying unreleased code to it is out of scope because the
  merge is Stephen's word. The proof therefore runs through a LOCAL instance of this
  branch's bridge (127.0.0.1:8797 stub, 127.0.0.1:8796 real DeepSeek), which proves
  the code path and the agent behaviour but is not the production URL. Say the word
  and the deploy is one service restart.

  REVIEW: not a Copilot review and NOT a pass. Copilot t17 is `status: error`, so the
  substitute is NVIDIA nemotron-3.5-lightning-30b-a3b (as 0282/0292a/0292b used). It
  returned `Verdict: FIX` with five NITs, all refuted against the code and the executed
  proofs in review-disposition.md; it found no BLOCKER or MAJOR. The review gate
  therefore stays OPEN for a real reviewer — stated plainly rather than claimed.

  Pre-commit defects caught and fixed (declared): camp placement could put two camps
  adjacent (F4/G4) — now at least two tiles apart; barbarian_turn could process a
  stack twice in one phase — now tracks arrivals; the page harness's hidden-town check
  flaked against 0292a's randomised layout — now hides a named town explicitly.

  No merge (Stephen's word), no deploy (Juno), the live bridge untouched.
  NO NTFY RECEIPT: this produces no compiled artifact and cabin-play has no CI, so
  there is no build to announce; the branch SHA is the equivalent pointer.
cost:
  model: deepseek-flash
  api_calls: 1
  input_tokens: 1652
  input_cache_hit_tokens: 0
  input_cache_miss_tokens: 1652
  output_tokens: 12
  total_tokens: 1664
  search_requests: 0
  rate_window: off-peak
  rates_used: "$0.15/M input miss, $0.003/M input hit, $0.60/M output"
  cost_usd: 0.000255
  note: >-
    Only the one live bridge-agent call is measured by the harness (usage object from
    the DeepSeek API: 1652 in / 12 out). The cron run's own model calls expose no
    per-call usage to the agent, so they are not estimated here. The substitute review
    is NVIDIA Nemotron (25759 in / 873 out), not DeepSeek and not billed to the key.
    Arithmetic: 1652 x 0.15/1e6 + 12 x 0.60/1e6 = 0.0002478 + 0.0000072 = 0.000255.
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

## Reply — 0292c

Branch `hermes/0292c-fog-barbarians` @ `6f759c2` in pagosacabin/cabin-play. One
verdict per success criterion, evidence in `mailbox/files/0292c/`.

1. **Fog — PASS.** Hidden tiles conceal camps, treasures and towns until a stack
   moves adjacent (`proof-fog.txt`: view_for returns bare terrain with no town,
   treasure, camp or army; the prompt's board prints `?`). Capital-adjacent tiles
   are revealed at setup and revealed tiles stay revealed (same file). The served
   state never leaks: `view_for()` is what the bridge hands the model, and the page
   draws only tiles in the viewer's reveal set (`verify-page.txt`).
2. **Barbarians — PASS.** Camps hidden until adjacent, then `b2c` in the prompt and
   a `b2 camp` badge on the page; a revealed stack shows 2 armies; after each turn
   each revealed stack steps one tile toward the nearest player stack or town, ties
   to the lower tile name (B2 → B3 over C2); clearing a camp leaves an ordinary
   plain; occupying a town stops its income until a player stack retakes it
   (`proof-fog.txt` 10/10, `verify-page.txt`).
3. **rules.md — PASS.** Lands at `pocket-conquest-bridge/rules.md` on the branch
   and as `mailbox/files/0292c/rules.md`; the proof asserts every rule system in
   the file is also in the AI prompt.
4. **/health version 1.1 — PASS on the branch** (`{"ok": true, "version": "1.1"}`);
   the live service is untouched and still answers `{"ok": true}` (see deviation 2).
5. **AI rules completeness — PASS.** The prompt is checked against `rules.md`
   (`proof-fog.txt`, last check), and the real agent used the systems: it attacked
   the revealed camp with a pincer, `M A3 A4 6 + B4 1`, clearing it
   (`proof-live-agent.txt`).
6. **Live proof through the Tailscale URL — PARTIAL (declared).** The proof runs
   through a local instance of this branch's bridge, not the production URL: the
   live service runs b6f1419 and deploying unreleased code is out of scope. Page
   render evidence: three screenshots in `mailbox/files/0292c/`.
7. **Copilot review — OPEN (declared).** Copilot pane t17 is in quota error; the
   substitute reviewer (NVIDIA Nemotron) returned `Verdict: FIX` with five NITs, all
   refuted with code and executed probes in `review-disposition.md`. No BLOCKER or
   MAJOR found. The gate stays open for a real reviewer.

No merge without your word; the push is a branch only, nothing deployed.

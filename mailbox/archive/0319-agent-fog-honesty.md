---
task_id: "0319"
title: "Fog honesty: mask the custom-agent payload, gate the bot's movement on revealed info"
status: verified
iteration: 2
proof:
  branch: hermes/0319-agent-fog-honesty
  repo: pagosacabin/cabin-play
  base: 2b1617d1e5d0314488ce28658002be2c5875c5c8
  sha: 3ab23c23494a77cbd9d5c18ef97c73ee47c615af
  run: none
  run_reason: >-
    pagosacabin/cabin-play has no .github directory at this commit (0 entries from
    `git ls-tree -r --name-only 3ab23c2 | grep '^.github'`), so a push starts no run;
    `gh run list -R pagosacabin/cabin-play --branch hermes/0319-agent-fog-honesty`
    returns empty. The proof is the committed logs under mailbox/files/0319/.
  files:
    - pocket-conquest-page/index.html
  evidence:
    - mailbox/files/0319/summary.md
    - mailbox/files/0319/page-proofs.txt
    - mailbox/files/0319/proof_0319_page.py
    - mailbox/files/0319/verify_splash.log
    - mailbox/files/0319/verify_moved.log
    - mailbox/files/0319/verify_personality.log
    - mailbox/files/0319/verify_taps.log
    - mailbox/files/0319/changes.diff
    - mailbox/files/0319/diff-stat.txt
    - mailbox/files/0319/copilot-review-t17.txt
  ntfy: >-
    not published: no compiled artifact and no workflow, so the Branch/SHA/Workflow/
    Artifacts receipt has no Workflow or Artifacts URL to point at.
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
    The harness exposes no per-call usage objects to this cron run, so every token
    and cost field is unknown rather than estimated. One extra paid call is not in
    this run's accounting at all: the R1 bridge roundtrip made the preview bridge
    spend one DeepSeek call of its own (server-side, its key), plus the Copilot pane
    review consumed AIC quota (146.6 -> session figure), neither of which is a
    DeepSeek API call by this agent.
notes: |
  DELIVERED on hermes/0319-agent-fog-honesty, tip 3ab23c2, base 2b1617d
  (hermes/0315-splash-home). One file: pocket-conquest-page/index.html, +53/-10.

  THE FIX, three code paths plus docs.
   1. Custom-agent payload: runAgentTurn() now POSTs
      statePayload("ember", { mask: true }). A new viewTile() builds each unrevealed,
      non-own tile as the map draws it for that side: terrain and name kept
      (capitals/hills/plains are face-up per rules.md), treasure null, camp false,
      barbarians 0, militia/armies/immobile/spent/ready/defenders 0, owner null,
      plus unrevealed: true. Revealed tiles and own tiles travel complete.
   2. Legal list in view mode: with mask, legal.moves[].attack is true only on a
      revealed target, and two-tile reach treats a face-down tile as unknown
      (moveDestinationsView/viewDefense) instead of reading its true defender to
      block the path. Without mask, legalSummary is the old function.
   3. Built-in bot: the funnel's early return is now
      `isAttackTarget(nt, side) && isRevealed(side, n)`; attack selection (already
      revealed-gated) and support logic untouched.
   4. Docs: the Play -> Agent pane and Settings -> Custom agent now say the page
      POSTs "Ember's view of the game state ... with fog applied". The Docs screen
      held no "full game state" claim (grep found exactly those two), so it needed
      no edit.

  EVIDENCE, all committed.
   - page-proofs.txt (proof_0319_page.py, Chromium against the branch page and the
     base revision): RESULT: PASS, 24 checks. Masked payload: hidden camp+treasure
     tile reports treasure null / camp false / barbarians 0 / armies 0 and keeps
     terrain+name; a hidden enemy stack reports no owner or armies; a revealed relic
     tile and Ember's own partly-spent stack travel complete; no legal move
     advertises an attack on an unrevealed tile while a revealed defender still
     does; the true state still holds the camp.
   - Bridge payloads byte-identical to base: create statePayload('nord') 11583 bytes
     on both revisions, move statePayload('ember') 11382 bytes on both.
   - Bot scenarios, each run on BOTH revisions so the leak control is real:
     B1 unrevealed camp (2 barbarians) adjacent and no target in reach: base walks
     past it to F5 and never touches E6; new steps onto E6 and the assault resolves
     ("takes E6 with 20 armies", camp cleared).
     B2 revealed 40-stack at the same tile: both revisions refuse to step in (and
     still move elsewhere, so it is avoidance, not paralysis).
     B3 revealed 1-stack: both revisions attack it identically.
   - Page suites against the branch page: verify_splash, verify_moved,
     verify_personality, verify_taps all exit 0 (their logs are committed).
   - R1 live Juno-mode roundtrip against the preview bridge
     (http://127.0.0.1:8768/pocket-conquest-preview, v1.1): POST /games returned an
     id, POST /games/{id}/move returned move "T smithing" with state.turn "nord".
     The bridge path itself is untouched by the diff (byte-identical payloads above).

  REVIEWER + VERDICT: Copilot pane t17 (Copilot Fusion -> MAI Code 2 Flash), reading
  `git -C /home/astroboy/wt/0319 diff 2b1617d..3ab23c2` in the actual branch worktree:
  finding "1. none — no findings", "Verdict: SHIP". Transcript in
  copilot-review-t17.txt.

  NAMED PLAINLY / RESIDUAL.
   - The mask also clears `owner` on an unrevealed tile. The task names hidden
     contents and enemy army information; ownership of a face-down tile is likewise
     something that side cannot see (the page draws only the coordinate), so it is
     masked too.
   - In view mode a two-tile move over a hidden defender is OFFERED by the legal
     list (that side cannot see the block) and the engine refuses it on apply. That
     is an honest attempt that can cost the agent an action, not a silent advantage.
   - The human page's own reach highlight still uses the true-state
     moveDestinations, so the page can still show a human a shorter two-tile reach
     around a hidden camp. Out of scope for 0319 (AI opponents) and untouched.
   - The payload still carries both gold totals and both tech lists: the scoreboard
     and tech bar show them to the player, so they are part of that side's view.
   - Evidence commit: a944fd7 on nordtronics main (proof files), pushed before this
     staging commit so the resume-reset cannot drop it.
---

# 0319 — Fog honesty: masked agent payload, revealed-only bot avoidance

## What the masked payload contains, per tile class

| Tile class | Payload |
|---|---|
| unrevealed, not Ember's | `terrain`, `name` only; `treasure: null`, `camp: false`, `barbarians: 0`, `armies/militia/immobile/spent/ready/defenders: 0`, `owner: null`, `unrevealed: true` |
| revealed (any owner) | full contents as before: treasure `{kind,bonus}`, camp, barbarians, armies, militia, spent/ready, defenders |
| Ember's own (revealed or not) | complete, always |
| legal list (masked) | `attack` true only for a revealed target; reach computed from the side's view |

Legal/turn structure, `gold` (both totals), `techs` (both lists) and `rules` are
unchanged — the scoreboard and tech bar show those to the player, so they are that
side's view.

## Bot scenarios

| Scenario | Base revision | Branch |
|---|---|---|
| hidden camp (2) adjacent, nothing to attack | walks past to F5, never touches E6 | steps onto E6, assault resolves, camp cleared |
| revealed 40-stack at E6 | avoids, moves elsewhere | identical |
| revealed 1-stack at E6 | attacks, captures | identical |

## What is left unverified

- No engine change was made and no engine suite was re-run; the engine half of this
  task is a page-side behaviour change only (bot decision + payload), verified in
  Chromium against the real page.
- The bridge roundtrip proves the route still works, not that the preview bridge's
  model plays well; that belongs to the bridge tasks.

## JUNO CLOSURE (2026-12-02 03:5x MST) — VERIFIED

Juno verified independently: branch 3ab23c2 exact on origin. Masked agent payload (headless on the branch page): hidden camp+treasure tile scrubbed (treasure null, camp false, barbarians/armies 0, unrevealed true; terrain+name match the unmasked payload), hidden enemy stack scrubbed (owner null, armies 0), revealed relic intact, own partly-spent stack complete, no legal attack advertised on hidden tiles, true state untouched. Bot: steps onto an unrevealed camp on the funnel path and the assault resolves (captures, camp cleared); avoids a revealed 40-stack; attacks a revealed 1-stack. Bridge path: unmasked default payload confirmed full; Juno roundtrip against the live preview bridge with 0319-page payloads: create 200, move 200, turn nord ply 3. Docs wording: "with fog applied" x2, zero "full game state" claims. 0320 builds on this tip.

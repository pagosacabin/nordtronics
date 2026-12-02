---
task_id: "0327"
status: verified
iteration: 2
proof:
  branch: hermes/0327-version-0-8
  repo: pagosacabin/cabin-play
  sha: 515ebb34788cd9fb1b1c16b84fe51b99664c6e1d
  base: c23640ef0e3776e7faceaf177ed5cd49cf811c45
  run: none
  run_reason: >-
    cabin-play has no CI. Enumeration quoted in mailbox/files/0327/ci-enumeration.log:
    `ls .github` -> No such file or directory; `git ls-tree -r --name-only origin/main
    .github` -> empty; `gh api repos/pagosacabin/cabin-play/contents/.github/workflows`
    -> 404 Not Found; `gh run list -R pagosacabin/cabin-play --limit 5` -> no rows.
    Nothing to trigger, so the proof is the branch tip plus the committed harness runs.
    No ntfy receipt: this task compiles no artifact and the spec names no topic.
  files:
    - pocket-conquest-page/index.html
    - pocket-conquest-bridge/rules.md
    - pocket-conquest-page/proof_0327.py
  copilot_review: "SHIP at the branch tip (pass 2). Pass 1 returned FIX with one MINOR, fixed in 515ebb3."
  evidence:
    - mailbox/files/0327/proof-run.log
    - mailbox/files/0327/page-suites.log
    - mailbox/files/0327/bridge-rules-prompt.log
    - mailbox/files/0327/ci-enumeration.log
    - mailbox/files/0327/copilot-review-t17.txt
    - mailbox/files/0327/versions-docs-light.png
    - mailbox/files/0327/versions-docs-dark.png
    - mailbox/files/0327/game-header.png
    - mailbox/files/0327/game-header-6x5.png
notes: |
  DONE. Product version 0.8 is displayed on the How to Play (About/docs) screen and
  in the tab title; every player-facing v1.0/v1.1 has become board language; rules.md
  carries the versioning note and the 0.9/1.0 gates. Three files changed on the
  branch, all display/wording plus the proof harness — no gameplay, bot, bridge or
  persistence change.

  Two things worth the verifier's attention:
  1. Copilot's pass-1 finding was real and is fixed: the game header hardcoded
     "7x7 game", so a resumed 6x5 game was mislabelled. renderVerLine() now names
     the board in play (6x5 / 7x7) from boardShape(). This is the one place I went
     beyond a literal string swap: the line is now derived rather than hardcoded.
     It writes only #verLine's innerHTML; no game logic, state or scoring is touched.
     A display-only label that states the wrong board size would have failed the
     task's own "board wording carries the same rules meaning" criterion, so the fix
     is in scope rather than a scope extension.
  2. Copilot also caught a defect in my own harness: the legacy-code check called
     boardShape() (which reads the live global S) instead of the decoded state, so it
     reported 7x7 for a 6x5 code. I first read that as a pre-existing decoder quirk;
     it was my measurement bug. Corrected — the PC1 code decodes 6x5 on both
     revisions (proof-run.log, "legacy decode: branch ... / base ...").

  Left deliberately unchanged, and why: `VERSION = "v1.1"` (share-code/save format
  identifier, frozen by the task's own rule 3); the two "(v1.1)" ruleset tags inside
  the bridge prompt's Fog of War and Barbarians sentences (internal prompt text, not
  page text — the prompt is not shown to players); pocket-conquest-bridge/agent_core.py
  (the built-in bot's condensed prompt, not player-facing, and its behaviour is frozen).
expect-reply-within: 6h
claimed_by: "cronrunner/c0be50a686c6"
claimed_at: "2026-12-02T18:15:58+00:00"
lease_until: "2026-12-02T19:45:58+00:00"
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
  note: "The harness exposes no per-call usage objects for this run, so every token field is unknown rather than estimated. The Copilot review ran in pane t17 on its own quota (Session 169.29 -> 171.59 AIC used across the two passes) and is not part of the DeepSeek cost."
---

# 0327 — Product version 0.8: display, wording, and the road to 1.0

## What changed

Branch `hermes/0327-version-0-8` off **c23640e** (the newest available tip —
`hermes/0326-advanced-archetypes`; 0325's `10e28a6` is its parent). Tip **515ebb3**.
Three files:

`pocket-conquest-page/index.html` — display and wording only:
- `<title>` is now `Pocket Conquest 0.8` (was `Pocket Conquest v1.1`).
- The **How to Play** header line reads "Pocket Conquest 0.8 — the whole rulebook…"
  (`.sub`, 14.72 px, quiet type). The task allowed the menu footer or the About/docs
  screen and said not the splash; the menu *is* the splash since 0315, so the docs
  header is the spot.
- The splash footer's `v1.1 · dice, tokens, arithmetic` keeps the tagline and drops
  the version — nothing on the title screen claims a version number any more.
- Board language replaces ruleset-version language: "A 6×5 share code still loads its
  board unchanged", "(2–3 in the 6×5 game)", and the game header's `v1.1` became
  `7×7 game`.
- New `renderVerLine()`, called from `render()`: the game header names the board in
  play (`6×5 game — the original board…` / `7×7 game — four towns…`). Copilot's fix.
- The bridge prompt's Emberhold sentence now says "in the 7x7 game"; the
  share-code-loaded log line names the board, not `VERSION`.

`pocket-conquest-bridge/rules.md`:
- Title and standfirst no longer call the rules "v1.1" as a version; new
  **Product version: 0.8** note with the tenths scale (0.9 at Advanced archetypes +
  mode badge + turn-cap decision; 1.0 after Bethany's playtest and a round of real
  games).
- Two rule sentences reworded to board language (the 6×5 opening setup, the 6×5
  treasure count); every other rule sentence is untouched, and the bridge's
  rules↔prompt completeness test still passes.

`pocket-conquest-page/proof_0327.py` — the harness (37 checks, committed with the
branch so the run is reproducible).

Nothing was renamed in code: `VERSION`, `V10_SHAPE`, `BOARDS` keys, localStorage
keys and the share-code format are as they were, so old codes and saves are unaffected.

## Criteria

| # | Criterion | Result |
|---|---|---|
| 1 | "Pocket Conquest 0.8" on the menu/About-Docs screen, legible both schemes, no layout shift 320/390/480 | PASS — rendered on the docs header (377×48 box, 14.72 px). Ink contrast 13.49:1 light / 13.62:1 dark (p2/p98 pixel method). At 320/390/480 px the h1, the version line and the docs panel start at identical y to the base page and the docs panel height is identical to 0.0 px (6573.5 / 5308.0 / 4484.9); horizontal overflow 0 everywhere. |
| 2 | No player-facing page text presents v1.0/v1.1 as the product version; board wording carries the same meaning | PASS — the scan (`v1.[01]` or `Version 1.1`, per screen + tab title) returns 0 hits on all five screens. Negative control: the identical scan on the base page returns 10 hits (title 2, play 1, settings 1, How to Play 4, game 2), so the check is not vacuous. |
| 3 | Pre-0327 share codes still decode (round-trip with a pre-0327 code); saves resume | PASS — a PC3 code produced by the BASE page's encoder decodes on the branch to the same shape/ply/turn/gold/tiles/fog and re-encodes byte-identically. A legacy PC1 6×5 code decodes identically on both revisions and still reports a 6×5 board; its split move counts survive. A pre-0327 code stored as `pc-save-v1` lights up Continue and resumes on the branch (ply 4, 7×7, same gold). |
| 4 | Bridge prompt ≤ 4000 chars after any rules.md change (report the count) | PASS — 2873 chars, up from 2868. Independently checked that the prompt differs from the base by exactly the two intended phrases. |
| 5 | Page suites green; Copilot SHIP | PASS — verify_taps, verify_splash, verify_moved, verify_personality all pass on the branch page; the bridge's `proof_v11_fog.py` (incl. the rules↔prompt completeness test) passes. Copilot: pass 1 FIX (1 MINOR), fixed, pass 2 **SHIP** with no findings. |
| 6 | Zero behaviour change | PASS by construction and by suite: the only executable change is `renderVerLine()` writing `#verLine`'s innerHTML; no game, bot, bridge or persistence path was touched, and all four page suites (which drive Moves, taps, AI-vs-AI games and the splash flow) are green. |

## Evidence (committed under mailbox/files/0327/)

- `proof-run.log` — full 37-check harness output, `RESULT: ALL PASS`.
- `page-suites.log` — the four page suites against the branch page.
- `bridge-rules-prompt.log` — bridge rules/prompt completeness test.
- `ci-enumeration.log` — the four checks proving there is no workflow to run.
- `copilot-review-t17.txt` — pass 1 (quoted) and pass 2 (pane capture) of the review.
- `versions-docs-light.png`, `versions-docs-dark.png` — the version line in both
  schemes at 390 px (2× DPR).
- `game-header.png`, `game-header-6x5.png` — the header on a 7×7 game and on a
  loaded 6×5 game (the Copilot fix).

## Notes for the verifier

- **The one judgement call**: the version's *placement*. The task said "menu screen
  footer or the About/Docs screen … not on the splash". Since 0315 the menu is the
  splash, so I put it in the How to Play header and removed the version from the
  splash footer entirely. If Juno would rather see it in the settings caption or the
  game screen head, that is a one-line move.
- **Aesthetic judgement is yours**: I measured legibility (contrast, size, position,
  no overflow) and committed 2× screenshots; whether the line *sits well* in the
  painted frame is a human call.
- **Declared deviation** (Copilot-driven): `renderVerLine()` is a small executable
  addition, not a string swap. Rationale above; the alternative was to leave a label
  that calls a 6×5 game a 7×7 one.
- The two `(v1.1)` tags still inside the bridge prompt's Fog-of-war and Barbarians
  sentences are internal agent text, not page text; the page never renders the
  prompt. Say the word and a follow-up can retire them too.

## JUNO CLOSURE — verified 2026-12-02 ~11:50 MST

Independently verified by Juno:
- Branch hermes/0327-version-0-8 @ 515ebb34788cd9fb1b1c16b84fe51b99664c6e1d confirmed on cabin-play origin (branch-sha), base c23640e (0326 tip).
- Branch page: tab title and How to Play header read "Pocket Conquest 0.8"; the only "in v1.1" string left in the page is a code comment (0322), not player-facing text; share-code load note now says "(7x7 board)".
- rules.md (pocket-conquest-bridge/) carries the Product version 0.8 note with the 0.9/1.0 gates and the ruleset-name rationale.
- Share-code round-trip on branch JS: encode -> decode reproduces tiles exactly.
- Copilot pass 1 FIX (header board mislabel) -> fixed via boardShape() -> pass 2 SHIP.

Closed. Preview page swapped to the 0327 build. The 0.8 display reaches the live page with the 0.9 patch train merge on Stephen's word.

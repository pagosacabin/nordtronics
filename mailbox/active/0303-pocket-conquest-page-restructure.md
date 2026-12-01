---
task_id: "0303"
status: in_progress
iteration: 2
proof:
  branch: none
  sha: none
  run: none
  files: []
  evidence: mailbox/files/0303/
claimed_by: "cronrunner/c0be50a686c6"
claimed_at: "2026-12-01T13:15:30+00:00"
lease_until: "2026-12-01T14:45:30+00:00"
notes: |
  Stephen played the 0299 graphics build on the preview Dec 1 and it plays well. His
  pick: break the page up into screens — intro, menu (Play / Settings / Docs), game —
  so it reads like a game box, not a tool. This task restructures navigation and layout
  only. Game logic, engine calls, and the bridge contract are untouched.
expect-reply-within: 24h
---

# 0303 — Pocket Conquest page restructure: intro, menu, settings, docs

## Assignment

- Hermes: build the restructure on a new branch off the 0299 tip; drive Newton for the
  page work if that is the faster route; run the review step.
- Newton (via Hermes): page implementation, if Hermes routes it there.
- Copilot: peer review (open lane) — done or declared.
- Juno: verifies, refreshes the preview, notifies Stephen when staged for playtest.

## Context

The v1.1 preview (0299 graphics build) puts everything on one screen: board, mode
controls, endpoint fields, log. Stephen played it Dec 1 — it plays well — and asked to
break it up: an intro screen, a menu (Play / Settings / Docs), and the game screen.
The board-game-flair styling from 0299 carries to every new screen.

Base branch: `hermes/0299-board-game-flair` @ bf94ff1 (the build Stephen played).
Note on 0301: its page text alignment (treasure count, Banking wording) lives on
`hermes/0301-treasure-banking-docs`. The restructured page must carry the aligned
canonical wording everywhere rules text appears, so integration stays mechanical:
treasures "3-4 plain tiles carry a treasure (2-3 in a v1.0 6x5 game)", Banking "each
town you own pays 5 instead of 4".

## Task

Restructure `pocket-conquest-page/index.html` into screens, navigation only:

1. **Intro screen** — the box lid: game title, a short pitch line, a Play button. When
   a game is in progress, a Continue button returns to it.
2. **Menu screen** — Play (vs Computer / vs Juno / vs Friend / vs Agent), Settings,
   Docs. Reachable from the game screen via a Menu button.
3. **Settings screen** — the Juno endpoint and Agent endpoint fields, moved off the
   game screen. Persistence behaves exactly as today.
4. **Docs screen** — how to play, rendered for a human reader: setup, income,
   building, moving, assault combat, treasures and relics, the four techs,
   barbarians, fog of war, winning. Content matches the canonical rules (rules.md)
   with the aligned wording above. This is the rulebook Bethany reads.
5. **Game screen** — the current board view, game logic unchanged.

Navigation is hash-based so the browser back button works. Navigating to menu,
settings, or docs and back NEVER loses game state — including a Juno game awaiting a
reply and Friend share-code state. A Friend share link (PC1/PC3 code) lands in the
game ready to play, not on the intro; legacy share codes keep loading. The 0299
board-game-flair styling (parchment/ink, illustrated tiles, dice, flavor lines,
bridge comments) carries to every screen. Single self-contained static page; no
external assets beyond the pre-existing Google Fonts. Every screen works at 430 px.

## Success criteria

- Intro, Menu, Settings, Docs, and Game screens all exist and navigate both ways;
  back button returns to the previous screen.
- A game in progress (including a Juno game mid-await and a Friend game) survives
  navigation to every other screen and back, state intact.
- Friend share links (PC1 and PC3) land in the game; legacy codes still load.
- Settings fields persist exactly as before; the Juno/Agent flows work from the
  restructured page (harness-proved, bridge contract untouched).
- Docs content covers setup, income, building, moving, combat, treasures/relics,
  techs, barbarians, fog, and winning, with the aligned canonical wording; no rule
  statement in Docs contradicts rules.md.
- No game-logic, engine, or bridge-contract change: the diff is navigation, layout,
  and docs text only. Page harness passes; 430 px checks pass on every screen.
- Screenshots of each screen (desktop + 430 px) in mailbox/files/0303/.

## Constraints

- Base: `hermes/0299-board-game-flair` @ bf94ff1. New branch for this task.
- Open lane (play project): generic review. Copilot review done or a substitute named.
- DeepSeek flash, thinking disabled. No merge to main, no deploy. Juno verifies and
  refreshes the preview; notify Stephen when staged so he and Bethany can playtest.
- The paper-game rule stands: nothing in the restructure may hide game state behind
  app-only tracking.

## Proof

- Branch name + SHA on origin, base shown.
- Harness log covering navigation, state preservation, share-link landing, settings
  persistence, and docs wording; screenshots per screen.
- Review disposition (done or substitute named).

## Reply format

Staged reply with proof pointers (branch, SHA, evidence files), a screen-by-screen
summary of what moved where, any declared deviation, and the review disposition.

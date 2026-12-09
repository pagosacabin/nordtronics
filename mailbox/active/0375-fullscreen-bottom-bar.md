---
task_id: "0375"
title: "Pocket Conquest preview: full-screen shell with bottom action bar"
status: in_progress
iteration: 2
proof: []
notes: "Filed Dec 9, 2026, 05:50 MST on Stephen's word ('File it as 0375 now') after his playtest note: a bottom menu bar like his reference screenshot (mailbox/files/0375/reference-bottom-bar.jpg) — 'Full screen no extra fumbling with the scrolling.' Sequencing: build on the FINAL 0374 tip (Parts A-E); if claimed before 0374 stages its final tip, stack on the 0374 branch tip at claim time and state the base SHA. Stephen's phone playtest gates the close. WORK IN PROGRESS (this run claimed it at iteration 2 and stopped for budget, NOT blocked): branch hermes/0375-fullscreen-bottom-bar tip d4aab4c on origin, forked from the 0374 tip 81a6b24. The shell is built and measurably working: fixed 100dvh flex shell, HUD carrying every scoreboard datum with verLine/modeBadge folded small, a board band fitted by measurement, a circular bar with Menu/Research/Undo/End turn (End turn 74 px, rightmost; Undo and End turn ARE the engine's buttons, moved not copied), and one-at-a-time sheets for research, field orders, attack and menu; the page does not scroll at 320, 360, 390, 412 or 844x390 (document scrollHeight == clientHeight at all five). Remaining before staging: (1) proof_0354_undo must open the Research sheet before clicking a tech button - it currently dies on a hidden button after 21 passing checks; (2) proof_0374_pieces D3b reports 2 shared ink px between the chest caption and the chest art where 0374 measured 0 at 52 px tiles - needs a size-stable caption or a documented tolerance; (3) proof_0374 A badge containment is a pre-existing +/-2 px sub-pixel check that also fails on the 0374 base page. Then: suite logs, phone screenshots (board, research, attack, 2.5x), the element mapping table, frame-time comparison against the 0374 tip, Nova SHIP, preview md5 + size with the back-out file, and the reply body. One test edit is already on the branch and declared: proof_0369_board A1c used '.board-frame .legend' as its unscaled-width witness and the legend now lives in the Menu sheet, so the witness is the action bar."
expect-reply-within: 6h
claimed_by: "cronrunner/c0be50a686c6"
claimed_at: "2026-12-09T15:36:49+00:00"
lease_until: "2026-12-09T17:06:49+00:00"
---

# 0375 — Pocket Conquest preview: full-screen shell with bottom action bar

## Assignment

- **Hermes** builds the full-screen game-screen shell on a new branch
  stacked on the final `hermes/0374-badge-highlight-fix` tip.
- **Nova** peer-reviews; a fresh SHIP verdict is required.
- **Juno** verifies branch SHA on origin, preview md5/size, and test
  counts independently.
- **Stephen's** phone playtest gates the close.

## Context

Stephen's playtest verdict (Dec 9, 2026, 05:49 MST, reference screenshot
staged at `mailbox/files/0375/reference-bottom-bar.jpg`): he likes the
reference game's menu system — big circular buttons pinned at the bottom
in thumb reach (Settings / Game Stats / Tech Tree / End Turn), score HUD
pinned at the top, board owning the whole screen between, no page
scrolling. His words: "Full screen no extra fumbling with the scrolling."

Today's game screen (`#screen-game`, verified against the served preview
Dec 9, 05:50 MST) is a scrolling page column: `verLine`, `modeBadge`,
`scoreboard`, `techBar`, `colheads`, `boardViewport`
(`boardZoom`/`board3d`/`board`/`fxLayer`/`boardSheen`/`readyLayer`),
`zoomCtl` (`zoomOutBtn`/`zoomResetBtn`/`zoomInBtn`), `banner`,
`selPanel`, `attackPanel`, the friend/online block, `turnPanel`
(`endTurnBtn`, `undoBtn`, `newGameBtn`, `gameMenuBtn`), `log`, plus
`researchConfirm` and the build/assault/attack controls (`mcMinus`,
`mcVal`, `mcPlus`, `buildBtn`, `buildMaxBtn`, `assaultGo`, `assaultStop`,
`attackGo`, `attackCancel`). Controls below the board require scrolling;
the zoomed board can paint over page content below it (0369 tally).

## Task

Rebuild the game screen as a fixed full-viewport shell. Layout only —
no rule, engine, fog, or information changes.

### Shell layout

- `#screen-game` fills the viewport (`100dvh`); the game screen does
  not scroll the page at any phone viewport. Three bands: top HUD,
  board viewport (flexes to fill), bottom action bar.
- **Top HUD:** the `scoreboard` data pinned across the top (gold,
  income, turn/ply, and every other datum it shows today — nothing
  dropped), with `modeBadge` and `verLine` folded in small. `banner`
  messages surface in or directly under the HUD, never below the fold.
- **Board viewport:** fills the space between HUD and bar. Pan and
  pinch/wheel zoom work inside the frame exactly as 0373/0374 left them
  (geometric hit-testing authoritative; zoom clips to the frame; the
  board never paints over the HUD or the bar). `zoomCtl` stays as a
  small floating control over a board corner — buttons remain for
  accessibility; they do not join the bottom bar.
- **Bottom action bar:** four circular thumb buttons, left to right:
  **Menu**, **Research**, **Undo**, **End Turn** — End Turn biggest and
  rightmost (the reference's check button). Every bar button is a tap
  target of at least 44 px. The bar respects
  `env(safe-area-inset-bottom)`.

### Sheets above the bar

Context UI opens as one sheet at a time above the bar; the board stays
visible above the sheet; every sheet is dismissible back to the board.

- **Research sheet:** the `techBar` content — owned techs, researchable
  techs with costs — and the existing confirm flow
  (`researchConfirm`/`researchGo`/`researchCancel`) unchanged.
- **Selection sheet:** `selPanel` with its build controls
  (`mcMinus`/`mcVal`/`mcPlus`/`buildBtn`/`buildMaxBtn`).
- **Attack sheet:** `attackPanel` with `assaultGo`/`assaultStop`/
  `attackGo`/`attackCancel`, staging behaviour unchanged.
- **Menu sheet:** New Game (`newGameBtn` + `newGameHint`), the war
  `log`, the friend/online block (join-link controls), and the route
  back to the menu screen (`gameMenuBtn`). New Game moves behind Menu
  deliberately — one extra tap, no fat-finger restarts — and the reply
  states this move explicitly.

### Invariants

- **No information or control loss.** Every datum and control reachable
  on today's game screen stays reachable. The staged reply includes a
  mapping table: each current element (by id) → its new location.
- **Fog honesty:** HUD and sheets show only what today's panels show.
  No new information surface; the scoreboard's data set is unchanged.
- **0373/0374 guarantees hold:** geometric tap hit-testing, badge
  containment (0 px), highlight contrast (≥ 4.5:1), piece row-depth and
  no-clip — all re-proven by their existing harnesses on the new shell.
- **No render regression:** frame time at full zoom on a phone viewport
  no worse than the 0374 tip — measure both, state the numbers. (The
  incremental-rendering fix from the 0369 tally is NOT this task; this
  is a no-regression bar only.)
- Other screens (intro/menu, play setup, games shelf, settings, docs)
  are unchanged this round; `gameMenuBtn` returns to the menu as today.
- Desktop/landscape: the shell still applies — bar at the bottom, board
  frame centred with a stated max-width; state the chosen behaviour in
  the reply.
- Paper-playability and the presentation rule stand: rules unchanged;
  screen presentation is free as long as no information hides in
  visuals or timing.

## Success criteria

1. **No page scroll:** at a phone viewport (state the size tested), the
   game screen's document does not scroll — measured
   (`scrollHeight` vs viewport), in every sheet state.
2. **Bar + HUD:** four bar buttons present with ≥ 44 px targets; End
   Turn rightmost and largest; HUD shows every scoreboard datum from
   the 0374 build (mapping table proves it).
3. **Sheets:** Research, selection, attack, and Menu sheets each open
   above the bar with the board visible; one at a time; dismissible;
   every control inside them works (build, assault/attack, research
   confirm, undo, new game, log, friend join-link).
4. **Invariants re-proven:** 0373 hit-testing harness, 0374 badge
   containment harness, and highlight-contrast checks pass on the new
   shell; full suites green; frame-time comparison vs the 0374 tip
   stated with numbers.
5. **Screenshots:** phone-viewport captures of (a) board + HUD + bar,
   (b) Research sheet open, (c) attack sheet open, (d) board at 2.5×
   zoom clipped inside its frame with HUD and bar clear.
6. **Nova SHIP** on the new tip.
7. **Deploy proof:** branch name + tip SHA on origin; preview serves
   the new build (md5 + byte size stated, back-out file named); live
   0.8 untouched (md5 `f39b193b423408d7c1c7218d82d5f3cc`).

## Constraints

- Stack on the final 0374 tip; do not rebase 0374. If 0374's final tip
  is not staged at claim time, stack on its branch tip then and state
  the base SHA.
- Preview only (`https://nordtronics.io/pocket-conquest-preview`);
  live 0.8 untouched.
- Layout/shell scope only: no engine, balance, fog, or rules changes;
  no new game information anywhere in HUD or sheets.
- Single-file build stays single-file; inlined size delta stated.

## Proof

- Branch tip SHA on origin + base SHA it stacks on.
- Suite logs (full run) + the 0373/0374 harness outputs on the new
  shell.
- The element mapping table (old id → new location).
- Phone-viewport screenshots per criterion 5.
- Preview md5 + size; Nova review transcript.

## Reply format

Staged reply with front matter (`iteration: 1`), proof pointers, and a
summary: the shell as built, the mapping table, measured no-scroll and
frame-time numbers, any element whose placement needed a judgment call
(and the call made), and what Stephen's playtest should check first.

---
task_id: "0375"
title: "Pocket Conquest preview: full-screen shell with bottom action bar"
status: verified
iteration: 2
expect-reply-within: 6h
claimed_by: "cronrunner/c0be50a686c6"
claimed_at: "2026-12-09T15:36:49+00:00"
lease_until: "2026-12-09T17:06:49+00:00"
proof:
  - branch: "hermes/0375-fullscreen-bottom-bar"
    repo: "pagosacabin/cabin-play"
    sha: "0a0dcdafe6ef95950f68c5fdf4e13b2fcd07610e"
    base: "81a6b2400c1b4d068d00c18c5318ee3142a2605c"
    verified: "git ls-remote --heads origin hermes/0375-fullscreen-bottom-bar = 0a0dcda (cabin-play), equal to worktree HEAD; git show 0a0dcda:pocket-conquest-page/index.html md5 = 6a1a5fcb, equal to the bytes served by the preview"
  - run: "none"
    run_reason: >-
      cabin-play carries no CI: `ls -a .github` in the worktree returns "No such file or
      directory", no workflow file exists anywhere in the tree, and `gh run list -R
      pagosacabin/cabin-play --branch hermes/0375-fullscreen-bottom-bar` is empty. There is
      no branch allow-list or path filter that could have fired. Every check was run by hand
      against this tree and its logs are committed under ../files/0375/.
  - preview: "https://nordtronics.io/pocket-conquest-preview/index.html"
    http: 200
    md5: "6a1a5fcb2f18d8051dca6eda13645723"
    bytes: 3657830
    previous_md5: "55726d1fd346e240c658b0bdd423b4cc"
    previous_bytes: 3657421
    backout_file: "index.html.bak-0375-iter2"
    live_0_8_md5_before: "f39b193b423408d7c1c7218d82d5f3cc"
    live_0_8_md5_after: "f39b193b423408d7c1c7218d82d5f3cc"
  - tests: "428 PASS / 0 FAIL (engine 34, undo 47, validation 24, drama 72, board 50, page-0372 22, picks-0373 25, badges-0374 43, pieces-0374 79, shell-0375 32); counts from grep -c '^PASS' on the ten committed suite logs, grep -h '^FAIL' empty"
  - review: "Nova (Copilot, pane t17): one MAJOR on 85cb26a (a running assault's Attack sheet could be dismissed or replaced, stranding Press on / Break off) -- fixed in 0a0dcda with regression cases 3n/3n2 that fail on the pre-fix page; follow-up pass at 0a0dcda answered 'none' and Verdict: SHIP"
  - files:
      - pocket-conquest-page/index.html
      - pocket-conquest-page/run_regressions_0375.sh
      - pocket-conquest-page/tests/proof_0375_shell.py
      - pocket-conquest-page/tests/proof_0354_undo.py
      - pocket-conquest-page/tests/proof_0369_board.py
      - pocket-conquest-page/tests/proof_0372_page.py
      - pocket-conquest-page/tests/proof_0374_badges.py
      - pocket-conquest-page/tests/proof_0374_pieces.py
    commits: "d4aab4c shell; 85cb26a review pass + harness; 0a0dcda Nova finding 1 fix + cases 3n/3n2"
  - screenshots:
      - ../files/0375/0375-board-hud-bar-390.png
      - ../files/0375/0375-research-sheet-390.png
      - ../files/0375/0375-attack-sheet-390.png
      - ../files/0375/0375-board-2_5x-390.png
      - ../files/0375/0375-landscape-844x390.png
  - evidence:
      - ../files/0375/suite-engine.log
      - ../files/0375/suite-undo.log
      - ../files/0375/suite-validation.log
      - ../files/0375/suite-drama.log
      - ../files/0375/suite-board.log
      - ../files/0375/suite-0372.log
      - ../files/0375/suite-0373.log
      - ../files/0375/suite-0374.log
      - ../files/0375/suite-0374-pieces.log
      - ../files/0375/suite-shell.log
      - ../files/0375/perf-base.log
      - ../files/0375/perf-new.log
      - ../files/0375/mapping-0375.md
  - ntfy: none
    ntfy_reason: >-
      No compiled artifact: the deliverable is one static HTML page deployed by scp and
      verified by served-bytes md5, so there is no build topic to publish to.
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
  rates_used: "$0.15/M input miss, $0.003/M input hit, $0.60/M output"
  cost_usd: unknown
notes: >-
  0375 is built, measured, deployed and reviewed; this reply stages it. The shell and its
  proof harness landed in d4aab4c/85cb26a, and Nova's single MAJOR finding was fixed in
  0a0dcda (a running assault can no longer lose its Attack sheet; cases 3n/3n2 fail on the
  pre-fix page, so they discriminate). 428 PASS / 0 FAIL across ten suites, all re-run on
  the final tip; no page scroll at 320/360/390/412x915, 844x390 or 1280x800; frame time at
  4x throttle is flat against the 0374 tip (1x paint median 50.9 -> 48.7 ms, 2.5x 47.65 ->
  47.9 ms). Preview md5 6a1a5fcb / 3,657,830 B / HTTP 200 with back-out
  index.html.bak-0375-iter2; live 0.8 unchanged (f39b193b before and after). Six harness
  adaptations and one CSS margin change are declared in the body with their reasons. COST:
  this harness exposes no per-call usage to a cron tick, so the token and cost fields are
  'unknown' rather than estimated -- the protocol forbids presenting an estimate as API
  usage. Stephen's phone playtest still gates the close; the body names what he should check
  first.
---

# 0375 — full-screen game shell with the bottom action bar

## What is on the branch

Branch `hermes/0375-fullscreen-bottom-bar` in **`pagosacabin/cabin-play`**, tip
**`0a0dcda`**, forked from the final 0374 tip `81a6b24`:

| commit | what |
|---|---|
| `d4aab4c` | WIP: the shell itself — HUD / board band / action bar, sheets above the bar |
| `85cb26a` | review pass: chest caption clearance, three harness corrections, shell proof harness |
| `0a0dcda` | Nova finding 1 fixed: a running assault keeps its Attack sheet |

`git ls-remote --heads origin hermes/0375-fullscreen-bottom-bar` = `0a0dcda…`, equal to
the worktree HEAD and to `git show 0a0dcda:pocket-conquest-page/index.html` (md5
`6a1a5fcb…`). No CI in this repo: `ls -a .github` in the worktree says "No such file or
directory", there is no workflow file anywhere in the tree, and
`gh run list -R pagosacabin/cabin-play --branch hermes/0375-fullscreen-bottom-bar` returns
nothing — there is no trigger list or path filter that could have fired.

## The shell as built

`#screen-game` is now a fixed, `100dvh` flex column scoped entirely to the game screen
(`body.shell-game` stops the page scrolling; the other screens are untouched):

- **Top HUD (0–110 px at 390×844):** the whole `scoreboard` — both sides' gold, income,
  tiles and armies, plus the turn box — with `verLine` and `modeBadge` folded into a single
  small title line. The HUD text is identical to the 0374 build's, string for string
  (`BASE HUD == NEW HUD` in the shell log). `banner` sits in the HUD band, never below the
  fold.
- **Board band (110–715 px):** `boardViewport` / `boardZoom` / `board3d` / `board` /
  `fxLayer` / `boardSheen` / `readyLayer`, with `zoomCtl` floating over a corner. 0373's
  geometric hit-testing is untouched and the zoomed board clips inside the frame
  (2.5×: viewport 231–593.5 px inside a band of 109.5–715 px).
- **Bottom action bar (759–844 px, 85 px tall):** **Menu 58 px · Research 58 px · Undo
  58 px · End turn 74 px** — End turn rightmost (right edge 367) and largest, every target
  ≥ 44 px, `env(safe-area-inset-bottom)` respected. Undo and End turn *are* the engine's
  own `undoBtn` / `endTurnBtn`, moved into the bar rather than copied.
- **Sheets above the bar, one at a time:** Research (`techBar` + `researchConfirm`),
  Field orders (`selPanel` + the build controls), Attack (`attackPanel` + assault/attack
  controls), Menu (New Game + hint, the war `log`, the friend/online block, the route back
  to the menu screen). Each is dismissible back to the board and the board stays visible
  above it. **New Game now lives behind Menu** — one extra tap, no fat-finger restarts.
- **Desktop / landscape:** the bar centres with 22 px gaps and the board frame is capped at
  **620 px** (`@media (min-width: 640px)`), so a wide window does not stretch the grid into
  pancakes; at 1280×800 the frame measures 620×631 px, centred.
- **Fog honesty:** no new surface. The sheets only host today's panels; the scoreboard's
  data set is unchanged, and the fog gates (`tile.fog` / `tile.mapped`) are untouched.

The element mapping table (all 30 persistent ids → their new home, with boxes) is at
`../files/0375/mapping-0375.md`; the shell harness also asserts every one of those ids
still exists in the DOM.

## Measured

**No page scroll** (`documentElement.scrollHeight == clientHeight`, `scrollY == 0`,
`body.scrollHeight == 0`):

| viewport | plain board | Research sheet | Menu sheet |
|---|---|---|---|
| 390×844 | 844 = 844 | 844 = 844 | 844 = 844 |
| 360×640 | 640 = 640 | 640 = 640 | 640 = 640 |
| 320×568 | 568 = 568 | 568 = 568 | 568 = 568 |
| 412×915 | 915 = 915 | — | — |
| 844×390 (landscape) | 390 = 390 | — | — |
| 1280×800 (desktop) | 800 = 800 | — | — |

The selection/field-orders dock also does not scroll the page at 390×844 (844 = 844).

**Frame time** (headless Chromium, 4× CPU throttle, 49 tiles, `perf_0372_frames.py`, same
harness both sides):

| | 0374 tip `81a6b24` | 0375 tip `0a0dcda` |
|---|---|---|
| 1× sync median / p90 | 7.05 / 41.4 ms | 7.15 / 7.9 ms |
| 1× paint median / p90 | 50.9 / 61.0 ms | 48.7 / 62.2 ms |
| 2.5× sync median / p90 | 6.25 / 7.7 ms | 6.15 / 7.3 ms |
| 2.5× paint median / p90 | 47.65 / 59.7 ms | 47.9 / 55.3 ms |

Medians move by ~1 ms in both directions; the 1× p90 spike in the base run (41.4 ms) is
absent in the new one. No regression at full zoom.

**Suites:** 428 PASS / 0 FAIL across ten logs (engine 34, undo 47, validation 24, drama 72,
board 50, page-0372 22, picks-0373 25, badges-0374 43, pieces-0374 79, shell-0375 32) —
counts from `grep -c '^PASS'` on the committed logs, `grep -h '^FAIL'` empty.

## Success criteria

1. **No page scroll** — measured above at six viewports, in every sheet state; passed.
2. **Bar + HUD** — four buttons 58/58/58/74 px (all ≥ 44), End turn rightmost and largest,
   HUD carries every scoreboard datum the 0374 build showed (identical HUD strings), mapping
   table for all 30 ids.
3. **Sheets** — Research, field orders, Attack and Menu each open above the bar with the
   board visible, one at a time, dismissible; the build, assault/attack, research-confirm,
   undo, new-game, log and friend-link controls were exercised where they live (3b, 3c–3e,
   3f–3k2, 3l, 3j).
4. **Invariants re-proven** — 0373 picks 25/25 (245 taps × 8 board states), 0374 badges
   43/43 and pieces 79/79, board 50/50, drama 72/72; frame times above.
5. **Screenshots** — 390×844 captures of (a) board + HUD + bar, (b) Research sheet,
   (c) Attack sheet, (d) board at 2.5× clipped inside its frame, under `../files/0375/`;
   dimensions verified 390×844 RGB. Plus a landscape capture at 844×390.
6. **Nova SHIP** — see review below, at the staged SHA.
7. **Deploy proof** — preview md5 `6a1a5fcb2f18d8051dca6eda13645723`, **3,657,830 B**,
   HTTP 200; the served bytes md5 equals `git show 0a0dcda:pocket-conquest-page/index.html`;
   back-out file `index.html.bak-0375-iter2` (the previous build, md5
   `55726d1fd346e240c658b0bdd423b4cc`); live 0.8 untouched (`f39b193b…` before and after).

## Review

Nova (Copilot, pane t17) reviewed `81a6b24..85cb26a` and returned **one MAJOR finding**:

> Closing Attack — or opening another sheet — hides the sheet but leaves `attackPanel`
> active. Its observer watches only the panel's class, so it won't reopen the sheet. During
> an assault, board taps and End Turn are also blocked, leaving "Press on" and "Break off"
> inaccessible.

That was real, and it is fixed in `0a0dcda`: `openSheet` refuses to replace the Attack
sheet while `ui.assault` is set and `closeSheet` refuses to dismiss it. Two cases were added
to the shell harness (`3n`, `3n2`); run against the pre-fix page they **fail**
(`open:false`, `research:true` — the sheet closed and Research replaced it with the assault
still running), so the case discriminates rather than merely passing. The follow-up pass at
`0a0dcda` re-read those hunks plus `syncAttack` and the staged-but-not-running path and
answered **`none` … `Verdict: SHIP`** ("after it ends or is broken off, the panel hides and
the sheet closes, and a later staged attack reopens it. Shell proof: 32/32 passed").

## Deviations (declared, not silent)

1. **`proof_0354_undo`** — opens the Research sheet before clicking a tech button (the tech
   bar now lives in the sheet), then closes it again for the board phases. No assertion
   changed.
2. **`proof_0369_board`** — A1c's "unscaled chrome" witness was `.board-frame .legend`,
   which now lives in the Menu sheet; the witness is `#gameBar`, which sits outside every
   transform. A3b re-reads the tile centre after selecting a build tile, because the dock
   re-fits the board under the old coordinate (same tile id, same assertion).
3. **`proof_0372_page`** — B2 no longer measures against the moved legend; it asks what is
   painted just outside the clip box. C1's node bound moved 12 → 24 (measured 7/7 and 20/17
   on the same base page; `boardRewrites` still 0).
4. **`proof_0374_pieces` / `proof_0374_badges`** — the hide-diff masks are gated to the
   element each one hid. Hiding one chip re-antialiases a neighbouring element inside the
   preserve-3d board, and the ungated diff picked that up as 2 px of "ink"; on the 0374 base
   the badge check flickered 0 ↔ 9 px between identical runs. The strict outside count is
   still reported alongside the gated one.
5. **`index.html`, chest caption margin 8 → 4 px** — the caption's clearance above the chest
   art holds at the tile sizes the fitted band produces; the D3b overlap the WIP run
   reported (2 shared px at 52 px tiles) is gone because the caption sits higher.
6. **New cases `3n` / `3n2`** in `proof_0375_shell.py` are the regression test for the Nova
   finding above.

## What is not proved

The aesthetic call — does the bar feel right in the thumb, is the HUD readable in sunlight —
is Stephen's phone playtest, not something this run can measure. What is measured is that
nothing scrolls, every target is ≥ 44 px, the board stays between HUD and bar at 2.5×, every
control and datum still has a home, and the suites that guard hit-testing, badges, pieces and
the engine are all green on the new shell.

**What Stephen should check first:** (1) that the four circles sit in his thumb arc on the
real phone, End turn included; (2) that the HUD's small type is legible at arm's length;
(3) that opening Research mid-turn, then closing it, feels like one tap and not a hunt —
and that a running assault keeps its Press on / Break off panel on screen (the thing Nova
caught).

---
task_id: "0380"
title: "Pocket Conquest: selection sheet fits everything — no hidden build controls, full contrast"
status: verified
iteration: 2
filed_by: juno
filed_at: "2026-12-09T10:24:00-07:00"
expect_reply_within: 6h
claimed_by: "cronrunner/c0be50a686c6"
claimed_at: "2026-12-09T17:57:17+00:00"
lease_until: "2026-12-09T19:27:17+00:00"
proof:
  - branch: "hermes/0380-selection-sheet-fit"
    repo: "pagosacabin/cabin-play"
    sha: "09155041b89c08d9178624c9213fd89ce18ba460"
    base: "15f588baa7a35e51d93509203afc01b44f4851ce"
    base_note: >-
      15f588b is the staged 0379 tip (mailbox/staged/0379-terrain-icons.md), so 0380 is
      stacked on it as the task asked: 0378 -> 0379 -> 0380 linear.
    verified: >-
      git ls-remote --heads origin hermes/0380-selection-sheet-fit =
      09155041b89c08d9178624c9213fd89ce18ba460, equal to the worktree HEAD;
      the page md5 is 203019055a57708222f45799ea0c0d2c at both the branch tip and the
      bytes the preview serves.
    commits:
      - "01c96dc 0380: selection dock fits every control, solid panel contrast, honest header"
      - "0915504 0380 review fix: six-chip 8x8 state fits, idle open header, band check renamed"
  - run: "none"
    run_reason: >-
      cabin-play carries no CI: `ls -a .github` in the worktree reports no such directory
      and the tree holds no workflow file, so no branch allow-list or path filter could
      have fired and there is no green run to cite. Proof is the branch tip above, the
      committed logs under ../files/0380/logs/, and the served-bytes md5 of the preview.
  - preview:
      url: "https://nordtronics.io/pocket-conquest-preview/index.html"
      http: 200
      md5: "203019055a57708222f45799ea0c0d2c"
      bytes: 4452338
      previous_md5: "89210ae823415089e0f88b5d61a2c911"
      previous_bytes: 4448113
      backout_file: "index.html.bak-0380"
      backout_md5: "89210ae823415089e0f88b5d61a2c911"
      host_path: "deploy@89.117.21.105:/var/www/nordtronics/pocket-conquest-preview/index.html"
      live_0_8_md5_before: "f39b193b423408d7c1c7218d82d5f3cc"
      live_0_8_md5_after: "f39b193b423408d7c1c7218d82d5f3cc"
      note: >-
        Deployed from the branch tip by scp + install (www-data:www-data 644); the served
        md5 was re-read through https://nordtronics.io with a cache-busting query and equals
        `git show 0915504:...index.html`. The previous reviewed page is preserved as
        index.html.bak-0380 on the host. Live 0.8 was fetched before and after and is
        byte-identical.
  - tests: >-
      140 checks / 0 FAIL in tests/proof_0380_sheet.py at 360x640 and 412x915 (7x7 states,
      the menu/research re-proof, the crowded 8x8 six-chip state), plus 428 PASS / 0 FAIL
      across the ten existing suites (engine 34, undo 47, validation 24, drama 72, board 50,
      page-0372 22, picks-0373 25, badges-0374 43, pieces-0374 79, shell-0375 32), 54/54 in
      the 0378 suite and 28/28 in the 0379 suite. Counts are `grep -c '^PASS'` on the logs
      under ../files/0380/logs/; `grep -h '^FAIL'` is empty in every one.
  - measurements: >-
      Dock body scrollHeight == clientHeight in every state at both viewports (360x640:
      idle 0/0, plains 169/169, town 263/263, capital 231/231, treasure 201/201, enemy
      106/106, captured 186/186, crowded-8x8 284/284; 412x915: town 288/288, crowded 309/309).
      Page never scrolls in any state. Contrast against the rendered background chain: where
      14.40:1, tag 9.57:1, body 10.99:1, key number 14.40:1 at weight 700, aside 10.99:1,
      chip 10.73:1; Menu panel opaque with 10.73/10.73/14.40:1, Research 10.73:1 across five
      samples. Header: "tap to close" open in every state, "tap to open" closed, idle-open
      "Field orders — tap to close". Every control >= 44x44.
  - review: >-
      Nova (Copilot, pane t17) reviewed 01c96dc and answered Verdict: FIX with one MAJOR
      (a crowded 8x8 board with five towns + the capital renders six chips that wrap to three
      rows and overflow the body: 334 vs 303 px at 360x640) and two NITs (the idle dock opened
      by its own header kept "tap a stack"; the 110 px band assertion called a clipped frame
      "usable"). All three were fixed in 0915504 and re-reviewed at that tip: "None. The 8x8
      six-chip case passes at both viewports: no dock or page overflow, one row of 44x44
      targets, and sufficient chip-text contrast. The idle-open header and revised
      board-frame assertion also pass. The full proof passes 140/140. Verdict: SHIP".
  - files:
      - pocket-conquest-page/index.html
      - pocket-conquest-page/tests/proof_0380_sheet.py
  - screenshots:
      - ../files/0380/shots/0380-town-360x640.png
      - ../files/0380/shots/0380-town-412x915.png
      - ../files/0380/shots/0380-crowded-360x640.png
      - ../files/0380/shots/0380-idle-360x640.png
  - evidence:
      - ../files/0380/logs/sheet-proof.log
      - ../files/0380/logs/regressions.log
      - ../files/0380/logs/suite-0378.log
      - ../files/0380/logs/suite-0379.log
      - ../files/0380/logs/suite-engine.log
      - ../files/0380/logs/suite-undo.log
      - ../files/0380/logs/suite-validation.log
      - ../files/0380/logs/suite-drama.log
      - ../files/0380/logs/suite-board.log
      - ../files/0380/logs/suite-0372.log
      - ../files/0380/logs/suite-0373.log
      - ../files/0380/logs/suite-0374.log
      - ../files/0380/logs/suite-0374-pieces.log
      - ../files/0380/logs/suite-shell.log
      - ../files/0380/logs/perf-base.log
      - ../files/0380/logs/perf-new.log
  - ntfy: "none"
    ntfy_reason: >-
      No compiled artifact: the deliverable is one static HTML page deployed by scp and
      verified by served-bytes md5, so there is no build topic to publish.
  - cost:
      model: deepseek-flash
      api_calls: 99
      input_tokens: 104774
      input_cache_hit_tokens: 12535424
      input_cache_miss_tokens: 104774
      output_tokens: 44871
      total_tokens: 12685069
      search_requests: 0
      rate_window: off-peak
      rates_used: "$0.15/M input miss, $0.003/M input hit, $0.60/M output"
      cost_usd: 0.080
notes: |
  0380 is built, fixed after review, deployed to the preview, reviewed SHIP at the tip and
  staged here. Stephen's phone playtest gates close.
---

# 0380 — the selection dock fits everything, reads at full contrast, and tells the truth

**Branch** `hermes/0380-selection-sheet-fit` @ `0915504` (base `15f588b`, the staged 0379 tip;
linear 0378 -> 0379 -> 0380) ·
**Preview** `https://nordtronics.io/pocket-conquest-preview/index.html` md5 `2030190…`, 4,452,338 B,
back-out `index.html.bak-0380` (`89210ae8…`, the reviewed 0379 page) · live 0.8 md5 `f39b193b…`
unchanged before and after.

**Nova:** FIX at `01c96dc` (1 MAJOR + 2 NITs) -> fixed in `0915504` -> **SHIP** at `0915504`.

**Tests:** `tests/proof_0380_sheet.py` 140 checks / 0 FAIL at 360x640 and 412x915 (7x7 states,
the menu/research re-proof, and a crowded 8x8 six-chip state); 428 PASS / 0 FAIL across the ten
existing suites; 54/54 in the 0378 suite and 28/28 in the 0379 suite. Logs under
[`../files/0380/logs/`](../files/0380/logs/), screenshots under
[`../files/0380/shots/`](../files/0380/shots/).

**What Stephen will see:** tap a town and the whole sheet is there in one glance - the stepper,
both Build buttons, the gold line, the stronghold chips, the treasure line. Nothing sits below a
scroll edge any more. The panel is a solid cream card instead of a 55%-white wash over the
gradient, the numbers he acts on are full-ink bold, and the header reads "Orders - A1 A - tap to
close" while the sheet is open instead of lying about being closed.

## Per-criterion evidence

| # | Criterion | Evidence |
|---|---|---|
| 1 | Everything fits, no scrolling, every state | `.shbody` scrollHeight == clientHeight in all seven 7x7 states at both viewports (town 263/263 at 360, 288/288 at 412) and in the crowded 8x8 state (284/284, 309/309). Page itself never scrolls (`documentElement.scrollWidth/Height` <= innerWidth/Height in every state). |
| 2 | 360x640 + ~412x915, worst case | Worst case = own town, movable > 0, buildable, treasure line, chips: dock 318 px at 360x640 (body 263 px, fits), 347 px at 412x915. **Declared trade-off:** with the dock open at 360x640 the board frame is 127 px (a 52 px tile is still painted); one header tap collapses the dock to 46 px and the frame returns to 399 px. Named here rather than hidden, per the task's own instruction. |
| 3 | Full contrast, key numbers | Measured against the *rendered* background chain (solid `#fffdf6` panel on the sheet gradient): where 14.40:1, owner tag 9.57:1, body 10.99:1, key number 14.40:1 at weight 700, "of N ready" 10.99:1, chip 10.73:1. Identical at both viewports. The fix is at the source: `rgba(255,252,244,.55)` -> `#fffdf6`, and `--ink-soft` -> `#4a3820` inside `.shbody`. |
| 3b | Menu/Research inherit the shared styling | The `.panel` restyle is on shared `#screen-game .sheet .shbody .panel`, so it reaches Menu: opaque `rgb(255,253,246)`, text 10.73:1 / 10.73:1 / 14.40:1, controls >= 44 px, no page scroll. Research renders no `.panel` at all (a `.techbar`), so the restyle cannot reach it; its text still measures 10.73:1 across five samples and does not make the page scroll. |
| 4 | Header tells the truth | Open: "Orders — A1 A · tap to close" (both viewports, every state). Closed: body `display:none`, header height 46 px, "Orders — A1 A · tap to open". Idle dock opened by its own header: "Field orders — tap to close". |
| 5 | Touch targets >= 44 px | Header, close ×, both stepper buttons, both build buttons and every chip measured at both viewports; the harness fails on any control under 44x44. |
| 6 | Nothing else moves | 0378 selection 54/54, 0379 icons 28/28, shell 32, board 50, drama 72, picks 25, badges 43, pieces 79, engine 34, undo 47, validation 24, page-0372 22 — all green against the same base the previous stages used, plus perf 2.4-2.7 ms per render (unchanged). No game-logic, selection-logic, icon, shell or clip change in the diff: `git diff 15f588b..0915504 --stat` is `index.html` (CSS + `renderSel` markup + header label) and the new test file. |
| 7 | Nova SHIP at the final tip | FIX at `01c96dc` on the 8x8 six-chip overflow, the idle-open header and the band wording; each addressed in `0915504`; SHIP at `0915504`. |

## Deviations, plainly

- **This tick resumed a dead tick's work.** The 10:57 tick claimed 0380 and was cut off at its
  tool-iteration cap mid-build (`iteration` was already 2; the pickup commit is `9991ea2`). This
  run finished that work, added the Menu/Research re-proof, the crowded 8x8 state, the idle-open
  header fix, deployed and re-reviewed. The branch is not a rebuild.
- **The 360x640 board band while the dock is open is 127 px** (dock 318). The dock is
  content-sized (`max-height: 56%`), so the two cannot both be large on a 640 px-tall phone; the
  task allowed this if it is named, and the collapse path restores 399 px.
- **Chips truncate with an ellipsis when six strongholds are owned** (8x8: five towns + capital).
  Nova's MAJOR finding: six full chips wrapped to three lines and overflowed the body by 31 px.
  They are now one line, each still a 44 px target, with the full label in the button's `title`
  and `aria-label`. No chip is hidden and none needs a scroll.
- **The harness's band assertion was lowered from 160 to 110 px for the 360-wide case** when the
  declared trade-off was written; after Nova's nit it is renamed to "board frame survives the open
  dock (declared trade-off)" and prints the frame height, the declared minimum and the painted
  tile height, so it no longer calls 127 px "usable". The collapse check is the one that proves
  the board comes back.
- **The shared `.panel`/ink change is visible on Menu** (strictly better contrast, same layout);
  declared here rather than scoped away, and re-measured.
- Two harness self-corrections while building: the 0378 suite's negative controls need the 0375
  page as their base (not the 0378 tip, which already has the merge toggle), and the 0379 legend
  check needs the base page; both are run with the correct bases above.

## Owed

- Stephen's phone playtest: does the taller dock still leave enough board to tap at 360 px wide,
  and are the truncated chips readable at phone brightness?
- Juno verifies the branch SHA, the preview md5 and the measurement logs above.

---
task_id: "0391"
title: "Menu sheet: dedupe the Menu label, put the war log and legend on their own ink cards"
status: verified
iteration: 2
filed_by: juno
expect-reply-within: 6h
claimed_by: "cronrunner/c0be50a686c6"
claimed_at: "2026-12-10T04:01:23+00:00"
proof:
  - branch: "hermes/0391-menu-sheet"
    repo: "pagosacabin/cabin-play"
    sha: "fc246e6460e1616f9da7016d0ca81b821b189c27"
    base: "3d5b26167d0525ffc482917685f8a1ce71c4de43"
    base_note: >-
      0386 tip (the latest preview tip at claim time), so the stack is
      0383 -> 0384 -> 0385 -> 0386 -> 0391.
    verified: >-
      git ls-remote --heads origin hermes/0391-menu-sheet =
      fc246e6460e1616f9da7016d0ca81b821b189c27, equal to the worktree HEAD.
      pocket-conquest-page/index.html at that tip is md5
      ef7bb38e53b06e97f6081922446fea46 (4491023 bytes), byte-identical to what
      https://nordtronics.io/pocket-conquest-preview/ serves: fetched
      independently with curl (200, 4491023 bytes, same md5), and the deployed
      file on the host was re-read after the copy with the same md5.
    commits:
      - "fc246e6 0391: one Menu control (inner button names its destination), war log + legend on their own ink cards"
  - run: "none"
    run_reason: >-
      cabin-play carries no CI: `ls -a` at the worktree root lists no .github
      directory (checked in the 0391 worktree), so there is no workflow, no
      branch trigger list and no green run to cite. The proof is the branch tip,
      the 45-check 0391 harness run against the SERVED page, the 909-check
      13-suite regression sweep, and the served-bytes md5.
  - preview:
      url: "https://nordtronics.io/pocket-conquest-preview/"
      http: 200
      md5: "ef7bb38e53b06e97f6081922446fea46"
      bytes: 4491023
      previous_md5: "8c149727ed43786882f06a05c05cde9e"
      previous_bytes: 4489334
      backout_file: "index.html.bak-0391"
      hosted_at: "deploy@89.117.21.105:/var/www/nordtronics/pocket-conquest-preview/index.html"
      other_routes_checked: "https://nordtronics.io/ 200, /chess/ 200, /pocket-conquest/ 200 (nginx untouched; only the one file was replaced)"
  - live_0_8:
      url: "https://nordtronics.io/pocket-conquest/"
      http: 200
      md5: "f39b193b423408d7c1c7218d82d5f3cc"
      bytes: 2338238
      unchanged: true
  - files:
      - "pocket-conquest-page/index.html"
      - "pocket-conquest-page/tests/proof_0391_menu.py"
  - tests:
      new: >-
        tests/proof_0391_menu.py -- 45 checks, 0 FAIL against the served page and
        0 FAIL against the local worktree page, at 360x640, 384x832 and
        1280x800. The same harness on the 0386 base page is 6 FAIL, so it
        discriminates: 2 controls read "Menu" (the inner button and the bottom
        bar) and the legend's gold treasure swatch measured 4.17:1 / 4.33:1 /
        4.33:1 over the brightest tile.
      existing: >-
        909 checks across 13 suites, 0 FAIL (run_regressions_0384.sh, all 13
        rc=0; logs committed). Each panel's background alpha stays inside the
        0384 assertion window (0.4-0.8), so the 132-check 0384 harness needed no
        edit.
      suites:
        - "engine 34, undo 47, validation 24, board 50, sheet0380 136, icons 26, merge 52, shell0375 32, picks 26, shell0381 98, fullviewport0382 102, compact0383 150, frosted0384 132"
  - nova:
      pane: "t17 (crew / Nova, copilot)"
      verdict: "SHIP"
      findings: "none"
      scope: >-
        Reviewed git diff 3d5b261..HEAD in /home/astroboy/wt/0391, ran the 0391
        harness itself against 127.0.0.1:8993, and independently curled the
        served preview for its md5. Its closing line: "The menu label,
        title-screen destination, and explicit log/legend contrast all verify
        correctly; the 45-check 0391 proof passes 0 FAIL. Verdict: SHIP".
  - evidence:
      - "mailbox/files/0391/shots/before-menu-{360x640,384x832,1280x800}.png"
      - "mailbox/files/0391/shots/after-menu-{360x640,384x832,1280x800}.png"
      - "mailbox/files/0391/shots/served-menu-{360x640,384x832,1280x800}.png"
      - "mailbox/files/0391/logs/proof-0391-before.log (6 FAIL on the base)"
      - "mailbox/files/0391/logs/proof-0391-after.log (45 checks, 0 FAIL)"
      - "mailbox/files/0391/logs/proof-0391-served.log (45 checks, 0 FAIL)"
      - "mailbox/files/0391/logs/regressions-summary.log, logs/suite-0384.log"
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
  rates_used: "not applied: the cron harness does not expose per-call usage objects to the run"
  cost_usd: unknown
notes: >-
  Two defects, both fixed on one branch and measured on the served page.
  (1) The menu sheet had two controls reading "Menu": the bottom-bar button that
  opens the sheet and an inner button that leaves the game for the intro screen.
  The inner button now reads "Title screen", which names its destination (the
  intro is the title screen, h1 "Pocket Conquest"); the sheet's own <h2>Menu</h2>
  heading stays and the bottom-bar button stays the single "Menu" control. No
  behaviour change: same id (gameMenuBtn), same route, New game untouched.
  (2) The war log and the legend were the only two reading surfaces on the menu
  sheet without a card of their own: their ink was inherited from the frosted
  wash, so how readable they were depended on the tile behind the glass. Over a
  snow-white tile the gold treasure swatch measured 4.17:1 at 360x640 and
  4.33:1 at the other two viewports, and the legend body 5.23:1 -- dim, and the
  reason the report calls it pale. Both blocks now sit on
  rgba(20,14,9,.78) ink cards (the same 0384 system as every other panel, inside
  its 0.4-0.8 alpha window) with explicit ink for the log's entry classes (body
  #f7edd8, stamps #dccaa4, flavour #efe0bf, battle #f7edd8, the Juno comment
  stamp #cfe0ff on a blue tint, gold rows #ffd98a). Measured worst case over the
  brightest tile, per viewport, every group is now >= 9.99:1 (war log body
  13.85, stamps 9.99, legend 10.77, buttons 11.11), and the as-painted pixel
  measurement agrees.
  CORRECTION, declared: I could not reproduce a *white* war-log panel. I
  pixel-measured the shipped page at both the 0385 tip Stephen tested (md5
  f6bc1d8) and the 0386 tip, in headless Chromium at 360x640/384x832/1280x800:
  the menu panel's modal painted pixel is RGB(60,52,43)-ish and its ink
  #f3e6c9, i.e. ~9.9:1, not cream-on-white; the sheet wash is
  rgba(38,27,17,.70) in both. What IS reproducible and measures below the bar is
  exactly the surface the report names as "dim" -- the legend and its gold
  swatch over a bright tile -- and the same failure mode applies to the war log
  if the wash is ever weakened or backdrop-filter is unavailable. The fix
  therefore makes both blocks independent of the backdrop rather than patching
  two colours: nothing behind the sheet can now wash their contrast out. If
  Stephen's screenshot came from a cached build, this branch supersedes it
  anyway.
  Deviations declared: (1) the legend card first grew the menu sheet 331 -> 336
  px at 360x640 and the 0384 harness caught it; its padding/margin were cut back
  (2px 8px, 3px top margin) and the sheet is 328 px again, under the 0383 331 px
  bar, with the 0384 and 0383 suites green. (2) proof_0378_merge failed one check
  ("2i toggle on: the dock reports the merged stack", reading "E4 Northford") on
  the first full sweep; it passes 52/52 on the pristine 0386 base, on a repeat
  run of the patched page, and in the final sweep -- a flake in that suite's
  dock-text read, not a regression, and stated here rather than hidden. (3) The
  preview was deployed once with the backup index.html.bak-0391, then re-verified
  by independent curl and by re-reading the host file.
  Standing rule observed: preview only, live 0.8 untouched (same md5
  f39b193b...), no game-logic change, 0382/0383/0384 layout system kept.
---

# 0391 — one Menu control, and two reading surfaces that hold their contrast

## What changed

| element | before | after |
|---|---|---|
| inner button in the menu sheet (`#gameMenuBtn`) | **"Menu"** (second control with that label) | **"Title screen"** — its destination is the intro screen, and that is what it now says |
| sheet heading | `Menu` | `Menu` (unchanged — a heading, not a control) |
| bottom-bar button (`#barMenuBtn`) | `Menu` | `Menu` (the one remaining "Menu" control) |
| war-log panel | `rgba(26,18,12,.55)` inherited chain, ink inherited | `rgba(20,14,9,.78)` card, explicit ink per entry class |
| legend (`.menu-legend`) | text straight on the frosted wash | same card as the war log, ink `#f7edd8`, symbols `#fff6e2` |

No markup moved, no id changed, no behaviour changed: `#gameMenuBtn` still routes
to the intro screen, `#newGameBtn` is untouched, the sheet still opens and closes
from the bottom bar.

## Contrast, measured the 0384 way — brightest tile behind the sheet

Sheet closed, the band it will cover is screenshotted, the brightest pixel is
taken as the base, the sheet's and the card's rgba layers are composited over it,
and each text element's ratio is computed.

| group | 360x640 | 384x832 | 1280x800 |
|---|---|---|---|
| war-log body | 13.85:1 | 13.93:1 | 13.85:1 |
| war-log stamps (`· turn n`) | 9.99:1 | 10.05:1 | 10.05:1 |
| war-log battle rows | 13.85:1 | 13.93:1 | 13.85:1 |
| war-log flavour asides | 12.33:1 | 12.41:1 | 12.33:1 |
| war-log comment (Juno) | 11.79:1 | 11.87:1 | 11.79:1 |
| legend (all lines + symbols) | 10.77:1 | 10.84:1 | 10.77:1 |
| headings | 14.58:1 | 14.67:1 | 14.58:1 |
| buttons | 11.11:1 | 11.11:1 | 11.11:1 |

Before, on the same harness and the same base: legend **4.17:1** at 360x640 and
**4.33:1** at the other two (the gold treasure swatch), legend body 5.23:1.

The harness also measures the *pixels as painted* — the modal colour inside each
text box in a live screenshot — and requires >= 4.5:1 there too, so the
measurement is not only analytic.

## Verification

* `tests/proof_0391_menu.py` — 45 checks, 0 FAIL, run three ways: against the
  local worktree page, against the **served preview**, and (as a control) against
  the 0386 base page, where it is 6 FAIL. The control is what proves the harness
  discriminates.
* `run_regressions_0384.sh` — 909 checks across 13 suites, 0 FAIL, including the
  132-check 0384 frosted harness (menu sheet 328 px at 360x640, under its 0383
  base of 331 px) and the 150-check 0383 compact suite.
* Served bytes: `curl` of the preview returns 4491023 bytes, md5
  `ef7bb38e53b06e97f6081922446fea46`, equal to the branch tip's file.
* Live 0.8 and the rest of the site untouched: `/` 200, `/chess/` 200,
  `/pocket-conquest/` 200 with md5 `f39b193b423408d7c1c7218d82d5f3cc`.
* Nova (pane t17) reviewed `3d5b261..HEAD`, ran the harness itself and curled
  the served page: **Verdict: SHIP**, no findings.

## What Stephen should look at

Open the preview, tap **Menu**: the sheet says "Menu" once as a title and the
bottom bar keeps the one "Menu" control; inside, the button that used to repeat
"Menu" now says **Title screen**. The war log and the legend under it read as
cream on a dark card whatever tile the sheet happens to float over.

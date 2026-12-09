---
task_id: "0384"
title: "Unify every sheet to the dark frosted-glass theme"
status: staged
iteration: 3
filed_by: juno
expect-reply-within: 6h
claimed_by: "cronrunner/c0be50a686c6"
claimed_at: "2026-12-09T21:45:33+00:00"
proof:
  - branch: "hermes/0384-frosted-sheets"
    repo: "pagosacabin/cabin-play"
    sha: "08659c48b5fd609237040f8e55e10134b84c49a0"
    base: "72d16d9f2dcf68d6a7378325367d7a4285437aa9"
    base_note: >-
      0383 tip 72d16d9, exactly the base the task named.
    verified: >-
      git ls-remote --heads origin hermes/0384-frosted-sheets =
      08659c48b5fd609237040f8e55e10134b84c49a0, equal to the worktree HEAD.
      pocket-conquest-page/index.html at that tip is md5
      0ee401c7fbf049add21c0a78a2630dac (4475454 bytes), byte-identical to what
      https://nordtronics.io/pocket-conquest-preview/ serves (fetched independently
      with curl, same md5 and byte count).
    commits:
      - "3bd19e5 0384: frosted-glass walnut sheets, compact attack sheet"
      - "81a53a5 0384 review fix: keep the assault facts the compact rule dropped (source tile, support stacks stay put, stacks spent)"
      - "08659c4 0384 iteration 3: Build max (N) count label + per-army cost on Build 1"
  - run: "none"
    run_reason: >-
      cabin-play carries no CI: `ls -a .github` in the worktree returns "No such
      file or directory", so there is no workflow, no trigger list and no branch
      allow-list to miss and no green run to cite. The proof is the branch tip,
      the 132-check 0384 harness run against the SERVED page, the 909-check
      regression sweep (13 suites, 0 FAIL), and the served-bytes md5.
  - preview:
      url: "https://nordtronics.io/pocket-conquest-preview/"
      http: 200
      md5: "0ee401c7fbf049add21c0a78a2630dac"
      bytes: 4475454
      previous_md5: "83703a57045e97cb66da448101075ae3"
      previous_bytes: 4468393
      backout_file: "index.html.bak-0384"
      hosted_at: "deploy@89.117.21.105:/var/www/nordtronics/pocket-conquest-preview/index.html"
  - live_0_8:
      url: "https://nordtronics.io/pocket-conquest/"
      http: 200
      md5: "f39b193b423408d7c1c7218d82d5f3cc"
      bytes: 2338238
      unchanged: true
  - files:
      - "pocket-conquest-page/index.html"
      - "pocket-conquest-page/tests/proof_0384_frosted.py"
      - "pocket-conquest-page/tests/proof_0380_sheet.py"
      - "pocket-conquest-page/run_regressions_0384.sh"
  - tests:
      new: "tests/proof_0384_frosted.py -- 132 checks, 0 FAIL, run against the SERVED page at 360x640, 412x915, 1280x800; 36 of those checks are the iteration-3 build-count labels at 0 / 7 / 23 gold"
      existing: "909 checks across 13 suites, 0 FAIL (run_regressions_0384.sh, all 13 rc=0; logs committed)"
      suites:
        - "engine 34, undo 47, validation 24, board 50, sheet0380 136, icons 26, merge 52, shell0375 32, picks 26, shell0381 98, fullviewport0382 102, compact0383 150, frosted0384 132"
  - evidence:
      - "mailbox/files/0384/0384-preview-md5.txt"
      - "mailbox/files/0384/audit-0384.txt"
      - "mailbox/files/0384/shots/0384-360x640-{attack,sel,research,menu}.png"
      - "mailbox/files/0384/shots/0384-412x915-*.png and 0384-1280x800-*.png"
      - "mailbox/files/0384/logs/suite-0384.log (served-page harness), logs/regressions-run.log, logs/*.log (13 suites)"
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
  Delivered and measured on the served preview. One treatment now covers every
  in-game sheet: background rgba(38, 27, 17, .70) with backdrop-filter
  blur(12px) saturate(1.12) (plus -webkit-), a 2 px gold top border, cream ink
  #f3e6c9; inner .panel cards are a second layer at rgba(26, 18, 12, .55).
  Fallback: @supports not (backdrop-filter) raises the wash to rgba(30, 21, 13,
  .94) so no contrast depends on the blur. Faction-tinted headers reach the
  orders sheet and, new, the attack sheet (attacker's side, cleared when idle).
  Gold primaries, bronze secondaries everywhere; the red "Begin assault" is gone
  (danger red would have measured 4.06:1 under cream ink; the heading already
  says Assault). Compact: the attack sheet is 214 px / 33.4 % at 360x640 against
  220 px / 34.4 % at the 0383 base, 204 px at 412x915 and 177 px at 1280x800;
  every other sheet is at or under its 0383 height (sel 157->155, research
  235->235, menu 331->328 at 360x640). Iteration 3: Build 1 reads "Build 1 · 5g"
  and Build max reads "Build max (N)" with N = floor(gold / ARMY_COST), disabled
  at N = 0; three gold levels (0, 7, 23) were verified against an independent
  gold//cost computation on the served page. Contrast is measured the hard way:
  the sheet is closed, the band it will cover is screenshotted, the BRIGHTEST
  pixel under it is taken as the base, then the sheet + panel rgba layers are
  composited over that pixel and each text element's ratio computed. Worst cases
  at 360x640: attack 5.87:1 (Begin assault), sel 5.87:1 (Build 1), research
  5.37:1, menu 5.03:1 - all >= 4.5:1 with headings included. Frame time with a
  sheet open at 2.5x: 61.2 fps vs 60.0 fps at the 0383 base (360x640), 61.3 vs
  60.2 at 1280x800 - the blur costs nothing measurable in headless Chromium.
  Nova peer review (crew pane t42): first pass SHIP with one MEDIUM - the
  compact rule had dropped that support stacks stay put, that every fighting
  stack is spent, and the attacking tile - all three restored in 81a53a5, and
  the follow-up pass over the delta returned SHIP with no findings. Deviations
  declared: (1) the non-game screens (intro / play / settings / docs) keep their
  paper card stock - they are full screens, not sheets, and are unchanged; the
  audit table names them rather than restyling them, so criterion 1's "no light
  panel anywhere" is met for every sheet and every panel inside #screen-game
  only; (2) the research tech buttons were 36 px and outside 0380's control
  list - they are now 44 px, and the sheet still lands at its 0383 height
  because the tech rows gave up their own padding and gaps; (3) proof_0380's
  "panel is opaque" assertion was updated to "panel is the declared frosted
  card" (0.4 <= alpha <= 0.85) because the card is deliberately translucent now
  - assertion only, no sampled value loosened, and the brightest-tile worst case
  lives in the new harness; (4) the attack rule sentence was re-worded (no fact
  lost after the review fix); (5) the ticket's "no light panel anywhere" is
  qualified as above. Process: the preview was deployed twice (3bd19e5, then
  the review fix, then iteration 3) and the final deploy was re-verified by
  independent curl; the served-page harness ran 132/132 green after the last
  deploy.
---

# 0384 — every sheet, one frosted-glass walnut panel

## What changed

The Attack sheet was the last light card in the game. Rather than patch it
alone, the 0383 dark-walnut treatment was rebuilt as **one shared rule** for
all four sheets (`#sheetSel`, `#sheetAttack`, `#sheetResearch`, `#sheetMenu`),
so a future sheet inherits it by carrying the `.sheet` class.

| parameter | value |
|---|---|
| sheet background | `rgba(38, 27, 17, .70)` |
| sheet blur | `backdrop-filter: blur(12px) saturate(1.12)` (+ `-webkit-`) |
| no-backdrop-filter fallback | `rgba(30, 21, 13, .94)` via `@supports not (...)` |
| inner card | `rgba(26, 18, 12, .55)` + 1 px gold keyline |
| border / ink | 2 px `rgba(200,164,90,.85)` top border; text `#f3e6c9`, bold `#fff3d3`, secondary `#cbb894` |
| headers | faction tint when a faction context exists (orders = selected tile's owner; attack = attacker), else walnut gradient |
| actions | gold primary (`linear-gradient(#d8b264,#b8923f)` on `#241a10`), bronze secondary (`#4d3826 → #3a2a1c`) |

## Audit — every surface found inside `#screen-game`

Measured on the served page (md5 `0ee401c7…`, 4 475 454 B), computed values,
`mailbox/files/0384/audit-0384.txt`.

| surface | before | after (sheet open) |
|---|---|---|
| `#sheetSel` (orders dock) | dark walnut, **opaque** `#33261a` | `rgba(38,27,17,.70)` + `blur(12px)` |
| `#selPanel` (.panel) | `#33261a` opaque | `rgba(26,18,12,.55)` |
| `#sheetAttack` | **light** cream gradient `#f7efe0→#efe4cd` | `rgba(38,27,17,.70)` + `blur(12px)` |
| `#attackPanel` (.panel, `.attackbar`) | **light** `#fffdf6` | `rgba(26,18,12,.55)` |
| `#sheetResearch` | **light** cream gradient | `rgba(38,27,17,.70)` + `blur(12px)` |
| `#techBar` (`.techbar` inside it) | light panel + 36 px gold tech buttons | dark rows, 44 px buttons, cream ink |
| `#sheetMenu` | **light** cream gradient | `rgba(38,27,17,.70)` + `blur(12px)` |
| `#turnPanel`, `mode-friend`, the friend-session `.panel` | **light** `#fffdf6` | `rgba(26,18,12,.55)` |
| `.menu-legend` (legend inside menu) | dark ink `#4a3d2c` (unreadable on walnut) | `#f3e6c9`, bold `#fff3d3` |
| `.log` war log | dark ink rows | cream rows, gold-tinted dividers |

Closed sheets compute to `rgba(0,0,0,0)` / `blur(none)` because `display:none`
- they only carry their surface while open, which is what the table's last
column records.

Out of scope and declared: the intro, play, settings and docs **screens** keep
their paper card stock. They are not sheets and this task does not restyle them;
their eight `.panel`s are the only light panels left in the document.

## Contrast — worst case over the brightest tile behind each panel

Method: close the sheet, screenshot the band it will cover, take the brightest
pixel in that band as the base colour, then composite the sheet and card rgba
layers over it and compute each text element's WCAG ratio (the blur only lowers
local peaks, so this is the conservative bound).

| sheet | viewport | sample text elements | worst ratio |
|---|---|---|---|
| attack | 360x640 | 5 | **5.87:1** ("Begin assault") |
| attack | 412x915 / 1280x800 | 5 / 5 | 5.87:1 / 5.87:1 |
| sel | 360x640 | 8 | **5.87:1** ("Build 1") |
| research | 360x640 | 8 | **5.37:1** ("Nordhold techs") |
| menu | 360x640 | 5 | **5.03:1** (legend line over a white tile) |

All >= 4.5:1 including headings; the washed-out attack heading Stephen
photographed now sits on `rgba(26,18,12,.55)` over a blurred wash at 12.2:1.

## Sizes (before = 0383 tip, after = this branch)

| sheet | 360x640 | 412x915 | 1280x800 |
|---|---|---|---|
| **attack** | **220 px / 34.4 % → 214 px / 33.4 %** (bar: ≤35 %) | 209 → 204 px | 180 → 177 px |
| sel | 157 → 155 px | 157 → 155 | 157 → 155 |
| research | 235 → 235 px | 235 → 233 | 157 → 139 |
| menu | 331 → 328 px | 352 → 331 | 352 → 328 |

Zero scrollable overflow on every sheet at every viewport (body
`scrollHeight <= clientHeight`), every control >= 44x44, page never scrolls.
The research buttons went 36 → 44 px and the sheet still finishes at its 0383
height by taking the difference out of the tech rows' padding and gaps.

## Frame time (sheet open, 2.5x zoom)

| viewport | 0383 base | this branch | delta |
|---|---|---|---|
| 360x640 | 91 frames / 1516 ms (60.0 fps) | 92 / 1504 (61.2 fps) | +2 % |
| 1280x800 | 91 / 1513 (60.2 fps) | 92 / 1502 (61.3 fps) | +1.8 % |

The blur costs nothing measurable; no radius reduction needed.

## Iteration 3 — Build counts

* `Build 1 · 5g` — the per-army cost sits on the button (ARMY_COST is 5).
* `Build max (N)` — N = `floor(gold / ARMY_COST)`, the same expression
  `doBuild` uses, recomputed on every render so it tracks gold and site.
* N = 0 disables the button and reads `Build max (0)`.
* Proof: at 0 / 7 / 23 gold the label read `(0)` / `(1)` / `(4)`, each equal to
  an independent `gold // cost` computed by the harness from the button's own
  `data-gold` / `data-cost`; disabled state matched `N == 0` exactly.

## Nova peer review

Crew pane `t42`, fresh session against `hermes/0384-frosted-sheets`.

* Pass 1 (3bd19e5): **Verdict: SHIP** with one MEDIUM — the compact rule had
  dropped that support stacks stay put, that every fighting stack is spent, and
  the attacking tile from the odds line. All three restored in 81a53a5
  ("From A1: you 3 + 🎲 …"; "Support stacks stay put; every stack that fights
  is spent this turn."), and the wording is what ships.
* Pass 2 (81a53a5..08659c4, the review fix plus the iteration-3 labels): no
  findings — "the attack-rule correction and build-count implementation are
  consistent with the engine and existing selectors", verified by code reading
  and by running the 0384 harness against its own local server.
  **Verdict: SHIP.**

## Deviations, declared

1. **Scope of "no light panel anywhere".** Every sheet and every panel inside
   `#screen-game` is frosted; the intro/play/settings/docs screens are full
   screens and keep the paper stock. Named in the audit rather than restyled.
2. **Research grew 0 px, not negative.** Its 36 px tech buttons became 44 px
   (the task's tap floor); the height was clawed back from row padding.
3. **`proof_0380_sheet.py` assertion changed** from "panel is opaque" to "panel
   is the declared frosted card" (alpha 0.4-0.85). The card is deliberately
   translucent now; the worst-case contrast proof moved to the 0384 harness,
   which measures over the brightest tile rather than the page background.
4. **Attack wording shortened then partly restored.** The three-sentence
   explainer became one rule line; the review's MEDIUM restored the three facts
   it had lost. Net: same facts, 6 px shorter sheet than 0383.
5. **Danger red removed from the assault button.** It measured 4.06:1 under
   cream ink and the heading already says "Assault".
6. **The preview was deployed three times** while iterating (3bd19e5, 81a53a5,
   08659c4); each deploy was followed by an independent curl md5 check, and the
   final served harness (132 checks) ran against the last deploy.

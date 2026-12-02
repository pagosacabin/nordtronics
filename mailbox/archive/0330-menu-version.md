---
task_id: "0330"
status: verified
iteration: 2
proof:
  branch: hermes/0330-menu-version
  sha: 2426580ffbd19d04a5d1e47b15768c1240d272f8
  base: 515ebb34788cd9fb1b1c16b84fe51b99664c6e1d
  base_reason: >-
    Branched off the 0327 tip exactly as the task specifies (hermes/0327-version-0-8
    @ 515ebb34, verified/archived before this task was filed). 0327 is not yet in
    main, so this branch stacks on it; merge sequencing is Juno's.
  run: none
  run_reason: >-
    cabin-play has no CI at all: `ls -d .github` in the worktree answers "No such
    file or directory", `gh workflow list -R pagosacabin/cabin-play` prints nothing,
    and `gh run list --branch hermes/0330-menu-version -R pagosacabin/cabin-play`
    returns no rows. No workflow can trigger on this push, so the proof is the
    branch tip, the Playwright proof run and page suites re-run at that tip, and the
    Copilot verdict on the same tip.
  files:
    - pocket-conquest-page/index.html
  evidence:
    - mailbox/files/0330/proof-run-rerun.log
    - mailbox/files/0330/page-suites-rerun.log
    - mailbox/files/0330/proof_0330.py
    - mailbox/files/0330/copilot-review-reread-2426580.txt
    - mailbox/files/0330/copilot-review-2426580.txt
    - mailbox/files/0330/proof-run.log
    - mailbox/files/0330/page-suites.log
cost:
  model: deepseek-flash
  api_calls: 45
  input_tokens: 4014017
  input_cache_hit_tokens: 3963648
  input_cache_miss_tokens: 50369
  output_tokens: 18145
  total_tokens: 4032162
  search_requests: 0
  rate_window: off-peak
  rates_used: "$0.15/M input miss, $0.003/M input hit, $0.60/M output"
  cost_usd: 0.0303
notes: |
  DONE on a branch; not merged (Juno sequences it). Display-only diff: one file,
  index.html, +34/-3 against the 0327 tip.

  THIS RUN RESUMED A DEAD TICK (rule 7). The 12:30 tick built the branch, got
  Copilot's SHIP on the tip and committed the evidence as b6bf54b, then hit its
  iteration limit before the staging transition (its own report says the
  active->staged move "still needs to be run"). Nothing was re-picked: the branch
  was already on origin at 2426580. This run re-ran the proof and all four page
  suites itself at that tip, so every number quoted below is mine, not copied from
  the earlier log; the earlier logs are committed alongside as the prior run's
  record.

  WHAT CHANGED. PRODUCT_VERSION = "0.8" plus applyProductVersion() is now the one
  place the product version lives. It sets document.title and fills every
  [data-product-version] span: a corner mark on the menu panel ("Pocket Conquest
  0.8") and the How to Play header ("Pocket Conquest 0.8 -- the whole rulebook...").
  The static <title> deliberately carries no version, so the served file holds
  exactly one "0.8" literal (Copilot's NIT, fixed in 2426580). The mark is
  absolutely positioned on purpose: as a flow item it wrapped at 320-390 px and
  pushed the menu buttons up 24-30 px. No gameplay, bot, bridge or persistence line
  is touched.

  PROOF, re-run by this tick against wt/0330 @ 2426580, exit 0, 22/22 PASS
  (mailbox/files/0330/proof-run-rerun.log):
  - A (menu shows it, no navigation): the intro screen's .splash-ver reads
    "Pocket Conquest 0.8"; the tab title agrees.
  - B (one source): mutating PRODUCT_VERSION to "9.9-test" moves the menu mark, the
    How to Play header AND the tab title together; after a real reload all three are
    back to 0.8; the live DOM holds no second "Pocket Conquest 0.8"; the served HTML
    contains exactly one "0.8" (1 occurrence); the static title has no version.
  - C (contrast, measured from rendered pixels, not from CSS): 11.32:1 for the mark,
    both colour schemes. bg=(3,5,10) text=(202,192,174) -- the splash panel is dark
    in both schemes, so the light-scheme number is the same measurement; that is the
    page's own design (0313), not a skipped check.
  - D (no layout shift): the three menu button boxes are identical to the 0327 base
    at 320/390/480 px -- [29,363,262,48]/[29,419,262,48]/[29,475,262,48] and the two
    wider sets respectively.
  - E: zero horizontal overflow at all three widths; the version stays on one line.
  - F: no page errors, no console errors.

  PAGE SUITES: 4/4 green at the tip, run twice (mailbox/files/0330/page-suites-rerun.log):
  verify_taps ALL PASS, verify_splash 0 failures, verify_moved ALL PASS,
  verify_personality ALL PASS.

  ONE FLAKE, DECLARED: on the very first sequential pass of the four suites,
  verify_moved.py reported "1 FAIL (the legacy code carries the split counts too)"
  while printing the *expected* values in its own detail string (a1spent 0, a1ready 2,
  a1armies 2, a2spent 1). It passed on an immediate re-run and in two further full
  passes. The suite file is untouched by this branch (the diff is index.html only),
  so this is a timing flake in the pre-existing harness, not a page defect; I did not
  edit the suite.

  COPILOT: first pass found one NIT (the static <title> kept a duplicate "0.8"
  literal, so a drifted constant would have left the tab title behind); fixed in
  2426580. Follow-up verdict on the 93ddd04..2426580 diff: "1. None." then
  "Verdict: SHIP" -- re-read from pane t17's scrollback by this run
  (mailbox/files/0330/copilot-review-reread-2426580.txt), with the earlier run's
  capture at copilot-review-2426580.txt.

  VERIFIED BY THIS RUN: branch tip on origin (`git ls-remote --heads origin
  hermes/0330-menu-version` = 2426580), a clean worktree at that SHA, the proof and
  suites above, and the pane's SHIP line. Not verified by this run: the Copilot
  review was performed by the previous tick; I re-read its verdict, I did not
  re-drive the review.
expect-reply-within: 6h
claimed_by: "cronrunner/c0be50a686c6"
claimed_at: "2026-12-02T19:31:56+00:00"
---

# 0330 — Version number on the menu screen

Staged. Branch `hermes/0330-menu-version` @ `2426580` in `pagosacabin/cabin-play`,
one file, display-only.

## Criterion by criterion

1. **Menu screen shows the version without opening another screen** — PASS. The
   menu panel carries "Pocket Conquest 0.8" in its bottom-right corner, painted in
   the panel's own ink (0.62 rem, letter-spaced, .88 alpha with a shadow). Proof A.
2. **Legible in both schemes, measured** — PASS, 11.32:1 from rendered pixels in
   both schemes (the splash panel is dark in both by design).
3. **Menu buttons unmoved at 320/390/480 px; no overflow** — PASS. Button rectangles
   are byte-identical to the 0327 base at all three widths, scrollWidth never
   exceeds innerWidth, the mark stays on one line.
4. **Version renders from one source** — PASS. One `PRODUCT_VERSION` constant,
   rendered by `applyProductVersion()` into the menu mark, the How to Play header and
   `document.title`; mutating it moves all three (proof B) and the served HTML holds
   exactly one "0.8" literal.
5. **Nothing else changes** — PASS. `git diff --stat 515ebb34..2426580` is
   `pocket-conquest-page/index.html | 34 ++++++++++++++++++++++++++++++++---`; the
   additions are the CSS rule, the menu span, the header spans, the constant and the
   apply function. No gameplay, bot, bridge or save-format line.

## Notes for the verifier

- The page suites and the proof were **re-run by this tick**; the numbers above are
  from `proof-run-rerun.log` / `page-suites-rerun.log`, not from the earlier run's
  logs (which are committed beside them for the record).
- `verify_moved.py` flaked once (detail string showed the expected values) and passed
  on re-run; the suite is untouched by this branch.
- cabin-play has no CI: no `.github` directory, `gh workflow list` empty, no run on
  the branch. `run: none` above carries the enumeration.
- Merge sequencing (the 0.9 patch train) is Juno's; nothing was merged here.

## JUNO CLOSURE — verified 2026-12-02 ~13:20 MST

Independently verified by Juno:
- Branch hermes/0330-menu-version @ 2426580ffbd19d04a5d1e47b15768c1240d272f8 confirmed on cabin-play origin (branch-sha); base 0327 tip 515ebb34 as declared.
- Branch page bytes: exactly one "0.8" literal in the served HTML, one PRODUCT_VERSION definition, three [data-product-version] surfaces (menu corner mark, How to Play header, document.title via applyProductVersion), static <title> carries no version.
- Deployed to preview: md5 72c01a4b6bbe4ff74518379534ce1493; served bytes fetched from https://nordtronics.io/pocket-conquest-preview/ match; menu mark span present in served HTML ("Pocket Conquest " + version span).
- Hermes's Playwright proof (22/22: mutation moves all three surfaces, contrast 11.32:1 from rendered pixels, identical button boxes at 320/390/480px, zero overflow) + Copilot SHIP accepted; declared verify_moved flake passed on re-run.

Closed on the branch; preview now serves the 0330 build. Merge rides the 0.9 patch train on Stephen's word.

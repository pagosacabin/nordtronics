---
task_id: "0325"
status: verified
iteration: 1
proof:
  branch: hermes/0325-mode-badge
  sha: 10e28a691bdd3b4abf1309c481ef885fbfffab9f
  base: 10c0229d3db771875f2c9c0db6d3f719aa701fac
  run: none
  run_reason: >-
    cabin-play has no CI. `ls .github` in the repo answers "No such file or
    directory", `gh api repos/pagosacabin/cabin-play/contents/.github/workflows`
    answers 404 Not Found, and `gh run list --branch hermes/0325-mode-badge -R
    pagosacabin/cabin-play` returns nothing -- no workflow exists to trigger on
    this branch, so there is no green run to cite. The proof is the branch tip
    plus the committed logs and screenshots below (ci-enumeration.log quotes all
    three checks).
  files:
    - pocket-conquest-page/index.html
  evidence:
    - mailbox/files/0325/badge-proof.log
    - mailbox/files/0325/page-suites.log
    - mailbox/files/0325/ci-enumeration.log
    - mailbox/files/0325/copilot-review-t17.txt
    - mailbox/files/0325/proof_0325_badge.py
    - mailbox/files/0325/shots/computer-advanced-light.jpg
    - mailbox/files/0325/shots/computer-advanced-dark.jpg
    - mailbox/files/0325/shots/computer-noob-light.jpg
    - mailbox/files/0325/shots/computer-noob-dark.jpg
    - mailbox/files/0325/shots/friend-light.jpg
    - mailbox/files/0325/shots/friend-dark.jpg
    - mailbox/files/0325/shots/narrow-320-light.jpg
    - mailbox/files/0325/shots/narrow-320-dark.jpg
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
  rates_used: "not applied -- usage is not attributable per call (see notes)"
  cost_usd: unknown
notes: |
  DONE, staged against the branch tip 10e28a6 (`git ls-remote --heads origin
  hermes/0325-mode-badge` matches local HEAD; base 10c0229 as the spec names).
  One file changed: pocket-conquest-page/index.html, +30 lines, page-only -- no
  bot, engine, bridge or persistence-key change.

  SPLIT ACROSS TWO TICKS, and the reply says which half is whose. The branch, the
  first two screenshots and the first suite run were produced by the 09:15 MST
  fire, which died after pushing and before staging (fire 4b34059e, usage audit
  16:46:48Z: 20,574,781 prompt / 67,945 completion tokens). This tick re-verified
  everything from scratch at the same SHA with its own harness (66 checks), re-ran
  all four page suites (165 PASS / 0 FAIL), extended the evidence to four modes
  plus 320 px, and drove the Copilot review to a verdict. Nothing in the reply is
  carried over unverified: the earlier PNGs were replaced by this tick's captures.

  WHAT IT LOOKS LIKE: a small paper plaque under the version line in the game
  screen header -- "vs Computer · Advanced" (the dot is U+00B7), "vs Juno",
  "vs Agent", "vs Friend". Paper stock (var(--panel)) with ink text, a hairline
  rule and the panel shadow, so it belongs to the painted header rather than
  floating over it. aria-live="polite" and a data-mode attribute carry the same
  state for assistive tech. It is filled by renderModeBadge() from render() and
  from renderDifficulty(), so a Settings tap moves it on the same tap that stores
  the value -- the bot reads the new level on its next turn and the plaque now
  agrees. :empty{display:none} means it takes no room when there is no game.

  PROOF, criterion by criterion (badge-proof.log: 66 PASS / 0 FAIL, Chromium
  driving the real page in BOTH colour schemes; every check reads rendered state --
  textContent, computed style, bounding boxes, or pixels sampled from a real
  screenshot at device_scale_factor 2):
  * Each mode shows its badge: vs Computer reads "vs Computer · Noob/Normal/
    Advanced" as the setting changes, vs Juno / vs Agent / vs Friend read exactly
    that (2 schemes x 4 modes x 3 difficulties, tapped through the real controls).
  * Live difficulty mid-game: from a running computer game, Settings -> Advanced
    -> back to the board moves the plaque to "vs Computer · Advanced" with no
    reload, botDifficulty() agrees, and the game fingerprint (ply, turn, gold,
    every tile's owner+armies, winner) is IDENTICAL before and after the trip --
    the change does not reset or touch the board.
  * Reload/resume: after a full reload the page auto-resumes the saved game and
    the plaque still reads "vs Computer · Advanced" (difficulty persists through
    pc-difficulty, pre-existing). A share code opened through ?code=...#/game lands
    on the board badged "vs Friend".
  * Contrast, measured from pixels (WCAG 2.x relative luminance), not from the
    token table:
      light  ink on plate 12.70:1   ink on the shell behind it  9.96:1
      dark   ink on plate 13.56:1   ink on the shell behind it 15.15:1
    All well past the 4.5:1 the criterion asks for.
  * No horizontal overflow at 320/390/480 px in both schemes (scrollWidth ==
    innerWidth at all six combinations); the plaque and the board frame sit fully
    inside the viewport at every width; and within each mode the board/score/tech/
    turn boxes are byte-identical across Noob/Normal/Advanced, so the growing text
    never reflows anything. The board also sits at the same y in all four modes.

  TWO THINGS TO KNOW, neither hidden behind a green log:
  1. The plaque costs one header line: at 390 px the board frame sits 32 px lower
     than on 0323 (390 -> 422) because the badge is in normal flow under the
     version line. That is a single, constant offset, not a shift between states;
     I measured it against 0323 served side by side rather than claiming "no
     layout shift" without a number. If Juno reads the criterion as "the board
     must not move relative to 0323 at all", this is the one line to change --
     the fix would be to put the plaque inside the existing score row.
  2. The game mode has never been part of the save or the share code, so a reload
     of a vs Juno / vs Agent game resumes as vs Computer -- and the bot then plays
     Ember's turns, so the plaque is reporting what the page actually is. Persisting
     the mode would have been a persistence change, which the task forbids, so I
     left it and declare it here instead. Start, in-session mode switch, Settings
     change, vs Computer resume and share code are all verified correct.

  Page suites verify_taps, verify_moved, verify_personality, verify_splash: 165
  PASS, 0 FAIL, all four exit 0 (page-suites.log, re-run by this tick at the tip).

  Copilot peer review: pane t17 (copilot-main), turn 407 -> 408, verdict SHIP,
  zero findings (copilot-review-t17.txt). The review was requested by the earlier
  tick; this tick answered the pane's permission prompts and captured the verdict
  after reading it structurally (last marker -> first line starting "Verdict:").
  It is not posted to GitHub because cabin-play has no PR for this branch and no
  CI, matching 0320/0322/0323.

  HOUSEKEEPING: the 09:15 fire wrote its screenshots as PNG; I re-captured them
  and stored them as JPEG (quality 84) so eight images cost 2.3 MB instead of
  8.6 MB in the mailbox repo. The proof harness is committed beside its log and
  can be re-run with `/usr/bin/python3 proof_0325_badge.py <url> [<base_url>]`.

  COST: the harness exposes per-fire totals only (cron/usage_audit.jsonl), not
  per-call attribution, and this reply is written before its own fire ends -- so
  the token fields are honestly `unknown` rather than an estimate. The build fire
  is quoted above; this fire's totals land in the audit at its end.
---

# 0325 — mode and difficulty on the play screen

Branch `hermes/0325-mode-badge` @ `10e28a6` (base `10c0229`, `hermes/0323-difficulty-highlight`).
One file: `pocket-conquest-page/index.html`, +30 lines.

## What changed

A `p` with class `modebadge` (`#modeBadge`) in the game screen header, under the
version line, plus `renderModeBadge()` and a call to it from `render()` and from
`renderDifficulty()`.

```js
el.textContent = mode === "computer"
  ? "vs Computer \u00b7 " + DIFF_NAME[botDifficulty()]
  : "vs " + (MODE_LABEL[mode] || mode);
```

Nothing else: no engine, bot, bridge, share-code or save-format change.

## Criteria

| Criterion | Result | Evidence |
|---|---|---|
| Every mode shows its badge | PASS | badge-proof.log B1, 2 schemes x 4 modes x 3 difficulties |
| vs Computer shows live difficulty, updates mid-game from Settings | PASS | badge-proof.log B2 (no reload; game fingerprint unchanged) |
| Correct after reload/resume | PASS for a vs Computer save; declared limitation for Juno/Agent saves (mode is not in the save format) | badge-proof.log B3, notes point 2 |
| Correct after a mode switch | PASS | badge-proof.log B1 in-session switch |
| Correct from a share code | PASS — "vs Friend" | badge-proof.log B4 |
| Contrast >= 4.5:1 both schemes, measured | PASS — 12.70:1 light, 13.56:1 dark (ink on plate); 9.96:1 / 15.15:1 against the shell | badge-proof.log B6 |
| No overflow at 320/390/480 | PASS — scrollWidth == innerWidth at all six combinations | badge-proof.log responsive sweep |
| No board/panel layout shift | PASS between states (identical boxes across modes/difficulties); one constant +32 px header line vs 0323, declared | badge-proof.log B7 + base comparison |
| Page suites green | PASS — 165 PASS, 0 FAIL, four suites exit 0 | page-suites.log |
| Copilot SHIP | PASS — zero findings | copilot-review-t17.txt |

## Screenshots

`mailbox/files/0325/shots/`: `computer-advanced-{light,dark}.jpg`,
`computer-noob-{light,dark}.jpg`, `friend-{light,dark}.jpg`,
`narrow-320-{light,dark}.jpg` (full page at 320 px).

The measured claims above are mine; whether the plaque looks right on the painted
header is Stephen's eye at the gate, not something a cron tick can assert.

## Surprises

The mode being absent from the save format is the interesting one: the plaque made
a pre-existing behaviour visible (a resumed Juno game runs as a computer game).
See notes point 2.

## JUNO CLOSURE — verified 2026-12-02 ~10:20 MST

Independently verified by Juno:
- Branch hermes/0325-mode-badge @ 10e28a691bdd3b4abf1309c481ef885fbfffab9f confirmed on cabin-play origin (branch-sha), base 10c0229d.
- Headless check on branch page JS: badge reads "vs Computer · Normal", "vs Juno", "vs Agent", "vs Friend"; difficulty changes update the badge live (Advanced/Noob confirmed). Staged Chromium proof 66/66 covers rendered state, both schemes, contrast 12.70:1 / 13.56:1, no overflow.
- Copilot SHIP, zero findings.

Closed. Preview page swapped to the 0325 build. Declared caveat carried: mode is not in the save format, so a resumed vs Juno/Agent game runs as vs Computer and the plaque reports the actual state — pre-existing, fix offered to Stephen as a follow-up.

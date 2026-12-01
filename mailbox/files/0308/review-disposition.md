# 0308 review disposition — substitute reviewer (NVIDIA nemotron-3.5-lightning-30b-a3b)

Copilot pane `t17` (`copilot-main`) is in `status: error` — the monthly-quota
refusal 0283/0292/0298–0307 recorded — so the reviewer lane fell to the NVIDIA
substitute named in the task, as on those tasks. **This is not a Copilot review:
the peer-review gate stays open for a real reviewer** and that is stated in the
staged reply rather than glossed.

Input for every pass: the `713a783..<tip>` diff of `pocket-conquest-page/`
(index.html and the three test files) plus the task's success criteria and
constraints. Transcripts: `review-pass1.md`, `review-pass2.md`, `review-pass3.md`.
Token use per pass is in each transcript header.

Two earlier pass-1 attempts returned `content: null` with 4,000 and 9,000
completion tokens entirely consumed as reasoning (the failure mode 0292a
recorded); the third attempt, at 24,000 max tokens, produced the review quoted
below. The empty attempts are not counted as review passes.

## Pass 1 — verdict FIX (2 findings)

| # | Severity | Finding | Disposition |
|---|---|---|---|
| 1 | MINOR | `.splash-foot .mute { min-height: 1.9rem }` ≈ 30 px, under the 44 px phone touch minimum | **REAL — FIXED** in `6e24804`: raised to `2.75rem` with padding. The harness now measures `#muteBtn` with the other controls and reports 44 px, 5.33:1 measured contrast. |
| 2 | NIT | `.side::after { border-radius: 7px }` omits `content` | **REFUTED**: the base rule at `index.html:111` (`.side::after { content: ""; position: absolute; inset: 3px; … }`) declares it; this pass only overrides the radius. `getComputedStyle` on a `.side` confirms the pseudo-element renders. |

## Pass 2 — verdict FIX (3 findings)

| # | Severity | Finding | Disposition |
|---|---|---|---|
| 1 | MAJOR | `.tile .sigil` is `position: absolute` with no `position: relative` on `.tile` | **REFUTED by measurement**: the base `.tile` rule (`index.html:148`) carries `position: relative`; reading it in the browser at 320/390/430 px returns `position: relative` for every tile, and the tile-geometry check in `verify_personality.py` finds no counter or sigil outside its tile. |
| 2 | BLOCKER | `.board-ornament .rose { width: 132% }` produces horizontal scroll at 390 px | **REAL — FIXED** in `3cdb9c8`. It was worse than the reviewer knew: the board screen scrolled to **437 px at a 390 px viewport** (355 px at 320). The ornament layer now clips (`overflow: hidden`). The harness was blind to it — it measured only the title screen, where the board is `display: none` — so it now measures the board screen at 390 px **and** 320 px. |
| 3 | MINOR | removing the Google Fonts links changes the typeface | **ACCEPTED, INTENDED**: the task's constraint is a single self-contained file with "no external images, fonts, or audio files (0299's constraint, kept)". The links were the one pre-existing violation; they are gone and the page renders in Georgia/system serif. Declared in the reply as a deviation. |

## Pass 3 — verdict FIX (2 findings)

| # | Severity | Finding | Disposition |
|---|---|---|---|
| 1 | BLOCKER | the compass rose is not clipped and overflows at 390 px | **STALE, not applicable to this tip**: the reviewer read the fix commit's own message as if it described the current code. The rule it quotes is unchanged but now sits inside `.board-ornament { overflow: hidden }`, and the executed measurements are 390/390 and 320/320 (`verify-personality.log`). |
| 2 | MAJOR | `introPlayBtn` routes to `#/play` instead of `#/menu`, which "violates navigation is preserved exactly" | **SPEC-MANDATED, declared**: task item 5 requires "menu entries that map onto the existing 0303 screens: New Game (→ Play setup), Continue …, How to Play (→ Docs), Settings (→ Settings)". Every screen and hash route is retained — the Menu screen is still reachable from the game and from every back button — but the title screen's New Game now opens the Play setup directly. The two lines in the reply's deviation list so Juno can rule on it. |

## Net

Two real defects were found by the substitute and fixed (mute touch target;
board-screen horizontal overflow, which also exposed a 6 px scoreboard overflow
at 320 px that this pass's own sigils had introduced). Two findings were
refuted with code or measurement, one was a stale re-read of the fix message,
and one is a spec conflict declared rather than silently resolved.

The Copilot lane is still owed a pass when its quota resets.

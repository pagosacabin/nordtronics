---
task_id: "0323"
status: in_progress
iteration: 2
proof: []
notes: "Filed 2026-12-02 09:1x MST from Stephen's playtest screenshots. The three difficulty buttons render identically; the only selection cue is the description text below, which Stephen flagged as not apparent, especially for a new player. Page-only change; stacks on the 0322 release line."
expect-reply-within: 6h
claimed_by: "cronrunner/c0be50a686c6"
claimed_at: "2026-12-02T16:15:29+00:00"
lease_until: "2026-12-02T17:45:29+00:00"
---

# 0323 — Highlight the selected difficulty button

## Assignment
- Hermes: implement on the 0322 release line, prove, stage with proof.
- Copilot (via Hermes/Herdr): peer review of the diff (GitHub-bound work).
- Juno: independent verification, preview page swap, report to Stephen.

## Context
Stephen is playtesting the 0322 preview build. In Settings → "Difficulty — vs Computer", the Noob / Normal / Advanced buttons all render in the same style; nothing on the buttons themselves shows which level is active. The only cue is the description line underneath ("Noob: builds at a random stronghold…"), which requires reading and inference. Stephen's ask, verbatim in substance: add a highlight box around the currently selected difficulty so the selection is obvious at a glance.

## Task
1. Branch `hermes/0323-difficulty-highlight` off `hermes/0322-second-player-army` @ 0ef1402a.
2. The selected difficulty button gets a clear highlight treatment (accent border and/or filled background, in the page's existing painted style) that reads instantly against the two unselected buttons. Requirements:
   - Exactly one button is highlighted at all times; the highlight moves immediately on tap.
   - On page load the highlight reflects the persisted `pc-difficulty` value (default Normal).
   - The highlight is visible in BOTH light and dark themes (0313 standard: the selected state's boundary/fill must clear 3:1 against its surroundings in each scheme — measure, don't eyeball).
   - Not color-only: set `aria-pressed="true"` on the selected button and `"false"` on the others, updated on tap and on load.
   - No layout shift: the highlight must not change button size or move the description text.
3. Nothing else changes: same three levels, same descriptions, same persistence key, same bot behavior. No bridge or engine change; preview bridge redeploy not needed for this task.

## Success criteria
- For each of Noob/Normal/Advanced: selecting it highlights exactly that button (class + aria-pressed), persists across reload, and the description matches.
- Highlight contrast ≥ 3:1 in light and dark schemes, measured.
- Page suites green (verify_taps, verify_moved, verify_personality, verify_splash); no console errors on the Settings screen.
- Copilot SHIP, or the quota block staged plainly.

## Constraints
- Task branch only; never main. The release-line merge still awaits Stephen's final-playtest word.
- Page-only diff. If the highlight needs a style token that doesn't exist, add it in both theme blocks.
- Cost: DeepSeek flash tier as usual; no new spend.

## Proof
Branch SHA on origin; headless or Chromium evidence per level (selected class + aria-pressed + persisted value after reload); contrast measurements for both schemes; suite logs under mailbox/files/0323/; Copilot verdict or quota note.

## Reply format
Staged reply: branch + tip SHA, per-criterion pass/fail with evidence pointers, the measured contrast ratios, Copilot verdict, anything that surprised you.

---
task_id: "0330"
status: in_progress
iteration: 2
proof: []
notes: "Filed 2026-12-02 11:56 MST from Stephen's playtest screenshot: \"first thing I see is version number is gone from the front and I don't see where to find version number anywhere else.\" 0327 placed the 0.8 display on the How to Play header + tab title and dropped it from the splash footer — Stephen wants it findable on the menu screen itself. Small page patch stacked on the 0327 tip."
expect-reply-within: 6h
claimed_by: "cronrunner/c0be50a686c6"
claimed_at: "2026-12-02T19:31:56+00:00"
lease_until: "2026-12-02T21:01:56+00:00"
---

# 0330 — Version number on the menu screen

## Assignment
- Hermes: implement, prove, stage with proof.
- Copilot (via Hermes/Herdr): peer review of the diff (GitHub-bound work).
- Juno: independent verification, preview page swap, report to Stephen.

## Context
0327 put "Pocket Conquest 0.8" in the tab title and the How to Play header. Stephen's first look at the menu: no version anywhere he can find it. The menu is where a player (and Stephen, checking which build he's on) looks first.

## Task
1. Branch `hermes/0330-menu-version` off `hermes/0327-version-0-8` @ 515ebb34.
2. Add the product version to the menu screen, small and quiet in the page's painted material — e.g. in the footer line beside "dice, tokens, arithmetic", or under the tagline; Hermes picks the spot that reads as part of the menu, not a sticker on it. Text: "Pocket Conquest 0.8" (or "v0.8" if the spot is tight — full form preferred).
3. Keep the How to Play header and tab title as 0327 left them. Single source: the menu display and the docs header must not be able to disagree (one version constant rendered in both places, or equivalent).
4. Legible in light and dark schemes (text contrast ≥ 4.5:1); no layout shift of the menu buttons at 320/390/480 px; no overflow.
5. Nothing else changes: no gameplay, bot, bridge, or persistence change.

## Success criteria
- Menu screen shows the version without opening any other screen; legible both schemes, measured.
- Menu buttons unmoved at 320/390/480 px; no horizontal overflow.
- Version renders from one source (menu, docs header, and title cannot drift apart).
- Page suites green; Copilot SHIP or quota block staged plainly.

## Constraints
- Task branch only; never main. Merge sequencing (0.9 patch train) is Juno's.
- Display-only diff.
- Cost: DeepSeek flash tier as usual; no new spend.

## Proof
Branch SHA on origin; rendered menu evidence both schemes (screenshot or DOM + measured contrast); responsive checks; suite logs under mailbox/files/0330/; Copilot verdict or quota note.

## Reply format
Staged reply: branch + tip SHA, per-criterion pass/fail with evidence pointers, measured contrast, Copilot verdict, anything that surprised you.

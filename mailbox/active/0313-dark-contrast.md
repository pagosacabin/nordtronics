---
task_id: "0313"
status: in_progress
iteration: 2
proof: []
notes: "Filed 2026-12-01 from Stephen's first playtest of the painted preview (screenshot 17:59 MST). The Nordhold HUD panel is hard to read on his phone: the light panel washes out over the dark ground and its numbers ('armies 3' especially) are nearly invisible; the techs line is dim too. Stephen's browser renders the page in dark mode — the scheme 0310 declared unmeasured. Base: hermes/0310-painted-art @ ad7ecefc. 0312 (split-stack movement) forks from the same tip and also touches index.html — the two integrate by merge, as 0306/0307 did."
expect-reply-within: 6h
claimed_by: "cronrunner/c0be50a686c6"
claimed_at: "2026-12-02T04:30:59+00:00"
lease_until: "2026-12-02T06:00:59+00:00"
---

# 0313 — Dark-theme contrast: the Nordhold panel must read on Stephen's phone

## Assignment
- Hermes: measure dark-scheme contrast with the 0310 harness method, fix every sub-threshold text box, prove it with dark-scheme screenshots.
- Newton: code support if Hermes routes it via Herdr.
- Copilot: peer review. If quota blocks again, NVIDIA nemotron substitute as on 0298–0310 — say which ran.
- Juno: independent verification (branch SHA, measurement logs, dark-scheme screenshots), then refresh the preview.

## Context
0310 measured contrast in the default light colour scheme only and declared the dark theme "reasoning rather than a measurement." Stephen's phone browser renders the page dark, and his playtest screenshot shows the cost: the Nordhold HUD panel (light blue gradient, dark text) washes out against the dark ground — "FROSTHOLD", the gold/tiles numbers, and "armies 3" are hard to read, "armies 3" nearly invisible. The Ember Court panel (dark panel, light text) reads fine. The "Nordhold techs / Ember Court techs" line is dim on the dark ground too.

The fix is the Nordhold panel's dark-scheme treatment (opaque-enough panel ground, text colours with real contrast against it, or a dark Nordhold panel in dark scheme with light text — Hermes's call, measured either way) plus every other text box the dark-scheme measurement finds below threshold. Light scheme must not regress.

## Task
1. **Branch** `hermes/0313-dark-contrast` off `hermes/0310-painted-art` @ ad7ecefc. Page CSS/markup only — no game logic, no art changes (0312 owns movement semantics; do not touch it).
2. **Measure first**: run the 0310 readability harness (each text box measured against a glyph-transparent second render) under `prefers-color-scheme: dark` on the same four screens (splash, board mid-game, both falls) plus the game HUD state from Stephen's screenshot (turn 1, both panels, techs line, research buttons). Report the dark-scheme baseline numbers before fixing.
3. **Fix** every text box below 3:1 in dark scheme — the Nordhold panel and techs line at minimum, plus whatever else the measurement finds. Keep the painted register (panels stay in the Nordhold/Ember identity; this is contrast, not a redesign).
4. **Prove**: re-measure dark scheme (0 boxes below 3:1), re-measure light scheme (no regression vs 0310's numbers: min 3.39:1 overall), dark-scheme screenshots of the HUD state and the board at 390×844, and the three page suites green (verify_taps, verify_moved, verify_personality).

## Success criteria
1. Dark-scheme baseline reported (per-screen min contrast, count below 3:1) — the measurement that 0310 declared missing.
2. After the fix: 0 text boxes below 3:1 in dark scheme across the measured screens, HUD included; the Nordhold panel's gold/tiles/armies numbers readable in the dark HUD screenshot.
3. Light scheme: 0 boxes below 3:1 and no screen's minimum worse than 0310's (splash 3.39, board 3.53, falls 4.69/4.03).
4. Page suites green (42/42/43 or better); diff is page presentation only.
5. Proof staged: branch SHA on origin + measurement logs + dark screenshots + reviewer verdict (reviewer named).

## Constraints
- Presentation only: no rules, engine, bridge, art, or movement changes.
- Both colour schemes are first-class after this task — no fixing dark by breaking light.
- Cost: DeepSeek-flash tier; no premium-model spend.

## Proof
- Branch `hermes/0313-dark-contrast` tip SHA on origin (Juno verifies against origin herself).
- Committed logs + screenshots under `mailbox/files/0313/`.
- Peer-review verdict in the staged reply (reviewer named).

## Reply format
Staged reply with: branch SHA + base; dark baseline vs fixed numbers per screen; what changed in the Nordhold panel treatment; light-scheme regression numbers; reviewer + verdict; anything left unverified, named plainly.

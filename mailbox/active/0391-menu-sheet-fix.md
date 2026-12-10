---
task_id: "0391"
status: in_progress
iteration: 2
proof: []
notes: "Stephen playtest Dec 9, 2026, 16:45 MST (0385 preview, 8x8 Normal): Menu sheet shows (1) a double menu — bottom-bar Menu opens a sheet titled 'Menu' containing 'New game' and a second 'Menu' button; (2) war-log body text pale beige on white, effectively unreadable; legend text below also dim. Juno read: 0384's frosted-dark unification covered selection/attack sheets; the menu sheet's war-log and legend panels still render light-on-light. Stephen directed filing Dec 9, 16:46 MST."
expect-reply-within: 6h
claimed_by: "cronrunner/c0be50a686c6"
claimed_at: "2026-12-10T04:01:23+00:00"
lease_until: "2026-12-10T05:31:23+00:00"
---

# 0391 — Menu sheet: dedupe Menu label, fix war-log/legend contrast

## Assignment
- Hermes: fix both defects on the preview branch lineage (base on latest preview tip at claim time, which includes 0385); Nova peer review; stage proof.
- Juno: verifies branch SHA + preview md5 + contrast measurements independently.
- Stephen: phone playtest gates close.

## Context
0384 unified selection/attack sheets to dark frosted glass with ≥4.5:1 worst-case contrast. The menu sheet was not fully covered: its war-log panel renders light text on a light background, and the legend block below it is dim. Separately, the menu sheet contains a button also labeled "Menu" (it exits to the main menu screen), duplicating the sheet's own title and the bottom-bar button that opened it.

## Task
1. **Dedupe the Menu label.** The inner button gets a label naming its action (e.g. "Main menu" or "Exit to main menu" — match the destination screen's own title; declare the chosen label). Exactly one element in the open-menu state reads "Menu" as a control. Keep "New game" as-is. No behavior change.
2. **War-log contrast.** War-log heading + body text ≥4.5:1 against its actual rendered background at 360×640, 384×832, and 1280×800, over the brightest board tiles behind any translucency (same worst-case method as 0384). Bring the panel into the 0384 dark frosted system rather than a one-off color patch.
3. **Legend contrast.** Same treatment + measurement for the legend block (hills/town/capital/treasure/ready/unrevealed/barbarians lines) and any other text inside the menu sheet. Audit the whole sheet; declare every panel checked.
4. **No regressions.** Menu sheet still opens/closes from the bottom bar; New game flow unchanged; frame time not worsened (report before/after if touched).

## Success criteria
1. One "Menu" control label in the open-menu state; inner button label names its destination (screenshot proof).
2. War-log + legend contrast ≥4.5:1 measured worst-case at the three viewports (numbers staged).
3. Nova SHIP; Juno verifies branch tip on origin + preview md5 match; live 0.8 untouched.
4. Stephen phone playtest: war log readable at a glance.

## Constraints
- Preview only; live 0.8 untouched. No game-logic changes.
- Keep the 0382/0383/0384 layout system (board-first, compact dark sheets); this is a finish-the-unification task, not a redesign.

## Proof
Branch + tip SHA, preview md5/size, contrast table per viewport, screenshots of the menu sheet before/after, Nova verdict.

## Reply format
Standard staged reply with proof pointers.

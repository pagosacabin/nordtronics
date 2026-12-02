---
task_id: "0334"
status: in_progress
iteration: 2
proof: []
notes: "Filed 2026-12-02 ~14:50 MST from 0278's declared follow-ups. The frame is a gift bound for Black Bart's; a silent freeze there is the failure Stephen already lived through on Nov 27. 0277 covers the unmounted card (notice + 10 s retry) and 0282 covers the empty card; the remaining gap is a card that mounts but fails mid-run writes/reads."
expect-reply-within: 6h
claimed_by: "cronrunner/c0be50a686c6"
claimed_at: "2026-12-02T21:50:29+00:00"
lease_until: "2026-12-02T23:20:29+00:00"
---

# 0334 — Living frame: name a mid-run storage failure instead of freezing silently

## Assignment
- Hermes: build, bench-verify (frame firmware, cabin-play), stage with proof.
- Copilot (via Hermes/Herdr): peer review (open lane — frame display).
- Juno: independent verification, report to Stephen.

## Context
0278 diagnosed a slideshow freeze as an ill-seated SD card: writes returned 0 bytes, closes failed, reads skipped listed files, and the frame simply kept the last photo on screen with no explanation. 0277 covers the card that will not mount (notice + retry) and 0282 covers the empty card, but a card that mounts and then fails writes or reads mid-run still presents as a silent freeze. Two residuals from 0278's reply:
1. No on-screen notice when a store fails or when every file in the slideshow order fails to load.
2. A failed store can leave a zero-length LIVE<nnnn>.BIN behind (the unlink is attempted but the failing card may refuse); live_scan() counts such a file, so the library can claim frames that cannot display.

## Task
1. Branch off the current frame line (hermes/0282's shipped build lineage; declare the base). In n16r8-live/src/live.c:
   - On a failed store (short write, failed flush/close) or when live_load fails for every file in the current order, show a distinct storage notice on the existing notice machinery (e.g. "Storage not responding / Check the SD card"), held until a successful store or load clears it. The last good photo may stay behind the notice; the notice is the point.
   - live_scan(): treat a zero-length (or short, != FB_BYTES) LIVE file as not-a-frame: exclude it from the library count and order, and unlink it when the card is writable. The next-index computation must stay max+1 over usable files so a cleaned hole cannot overwrite a higher-numbered file (0277's finding-8 discipline).
2. Keep 0277/0282 behavior intact: unmounted -> SD notice + retry; mounted-empty -> no-photos notice; normal card unchanged.

## Success criteria
- Bench: with the card made to fail writes mid-run (e.g. card pulled during a shoot's store, or a write-protected/fault-injected card), the storage notice appears; re-seating a good card clears it and the slideshow resumes without a power cycle.
- Bench: a zero-length LIVE file planted on the card is excluded from the library count at boot and removed; the slideshow never attempts to display it; next index stays correct.
- Regression: normal boot, shoot/keep/store, discard, delete, empty-card notice, and no-card notice all behave as before (report-partition logs staged).
- Copilot SHIP or quota block staged plainly.

## Constraints
- Frame firmware only; no camera-side change.
- Nothing here formats a card: format_if_mount_failed stays false.
- Cost: DeepSeek flash tier as usual; no new spend.

## Proof
Branch SHA on origin + base; bench logs (report partition extracts) for the failure-injection and zero-length cases; regression log; Copilot verdict or quota note.

## Reply format
Staged reply: branch + tip SHA + base, per-criterion pass/fail with evidence pointers, Copilot verdict, anything that surprised you.

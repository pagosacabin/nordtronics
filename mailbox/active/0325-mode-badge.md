---
status: in_progress
iteration: 1
claimed_by: "cronrunner/c0be50a686c6"
claimed_at: "2026-12-02T16:42:07+00:00"
lease_until: "2026-12-02T18:12:07+00:00"
---

---
task_id: "0325"
status: filed
iteration: 1
proof: []
notes: "Filed 2026-12-02 09:3x MST from Stephen's playtest. During a vs Computer game he could not tell from the play screen which difficulty was active (he believed Advanced; nothing on screen confirmed it). Page-only; stacks on the verified 0323 branch so one merge after the 0324 release carries both UI fixes to main."
expect-reply-within: 6h
---

# 0325 — Show the mode (and difficulty) on the play screen

## Assignment
- Hermes: implement on the 0323 branch line, prove, stage with proof.
- Copilot (via Hermes/Herdr): peer review of the diff (GitHub-bound work).
- Juno: independent verification, preview page swap, report to Stephen.

## Context
Stephen's playtest ask (09:30 MST, with screenshots): put what mode the game is in on the play screen itself. In vs Computer the difficulty is currently visible only on the Play card and in Settings; mid-game there is no on-screen confirmation of Noob/Normal/Advanced. The game screen header already shows TURN, the side to move, gold/tiles/armies and both tech rows — the mode belongs in that same at-a-glance band.

## Task
1. Branch `hermes/0325-mode-badge` off `hermes/0323-difficulty-highlight` @ 10c0229d.
2. Add a small mode badge to the game screen header (near the TURN indicator or the Ember panel — Hermes picks the spot that fits the painted layout without crowding it):
   - vs Computer: "vs Computer · Advanced" (current difficulty, updating live if the setting changes mid-game — difficulty already takes effect on the bot's next turn, and the badge must track it).
   - vs Juno: "vs Juno". vs Agent: "vs Agent". vs Friend: "vs Friend".
   - The badge reads correctly on game start, on resume from a save/share code, and after a mode switch.
3. Styling in the page's existing painted material; legible in light and dark schemes (text contrast ≥ 4.5:1, it's informational text); no layout shift of the board or panels at 320/390/480 px; no horizontal overflow.
4. Nothing else changes: no bot, engine, bridge, or persistence change. Preview bridge redeploy not needed.

## Success criteria
- Each mode shows its badge on the game screen; vs Computer shows the live difficulty and updates when changed in Settings mid-game.
- Badge correct after reload/resume and after switching modes.
- Contrast ≥ 4.5:1 both schemes, measured; no overflow at 320/390/480 px; no board/panel layout shift.
- Page suites green (verify_taps, verify_moved, verify_personality, verify_splash); no console errors on the game screen.
- Copilot SHIP, or the quota block staged plainly.

## Constraints
- Task branch only; never main. Merge to main rides after the 0324 release (Juno sequences it).
- Page-only diff.
- Cost: DeepSeek flash tier as usual; no new spend.

## Proof
Branch SHA on origin; Chromium evidence per mode (badge text + difficulty update mid-game); contrast measurements; responsive checks; suite logs under mailbox/files/0325/; Copilot verdict or quota note.

## Reply format
Staged reply: branch + tip SHA, per-criterion pass/fail with evidence pointers, measured contrast, Copilot verdict, anything that surprised you.

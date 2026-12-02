---
task_id: "0329"
status: in_progress
iteration: 2
proof: []
notes: "Filed 2026-12-02 10:49 MST on Stephen's word (\"File the resume-mode fix\"). Origin: 0325's declared caveat — the game mode is not in the save format, so a resumed vs Juno/Agent game silently runs as vs Computer (the new mode badge reports the actual state, which exposed the gap). Page-only persistence fix."
expect-reply-within: 6h
claimed_by: "cronrunner/c0be50a686c6"
claimed_at: "2026-12-02T19:31:24+00:00"
lease_until: "2026-12-02T21:01:24+00:00"
---

# 0329 — Persist the game mode so resumes resume in the right mode

## Assignment
- Hermes: implement, prove, stage with proof.
- Copilot (via Hermes/Herdr): peer review of the diff (GitHub-bound work).
- Juno: independent verification, preview page swap, report to Stephen.

## Context
The save format stores the game state S but not `ui.mode` (nor mode-specific session state). On resume the page defaults to vs Computer: a vs Juno game in progress, saved and resumed after a reload, continues against the built-in bot instead of posting moves to the bridge — silently, until 0325's mode badge made it visible. vs Juno resume also needs the bridge game id to keep polling the same game; vs Agent needs its endpoint configuration to still be the one answering.

## Task
1. Branch `hermes/0329-resume-mode` off the `hermes/0326-advanced-archetypes` tip once 0326 has staged (it also touches persistence — archetype on S through encode/decode — so stack on it, not beside it). If 0326 is still iterating at pickup, branch off `hermes/0325-mode-badge` @ 10e28a69 and declare the base; Juno sequences the merge.
2. Persist with the save: `ui.mode`, and the mode-specific resume state each mode needs:
   - vs Juno: the bridge game id (and base URL if it can differ from the default).
   - vs Agent: whatever identifies the answering endpoint, if it is not already persisted in settings.
   - vs Friend: nothing beyond S (share codes carry the state), but the mode itself persists so the badge and flow stay in friend mode.
   - vs Computer: difficulty already persists via pc-difficulty; mode persists too.
3. On resume, restore mode + session state before the first render of the game screen, so the mode badge (0325) reads truthfully and the next Ember turn goes to the right opponent.
4. Backward compatibility: saves written before this change (no mode field) resume exactly as today (vs Computer) — declared, not silently "fixed" by guessing. If the save format is versioned, bump the version and accept both on decode.
5. The resume affordance (Continue) names the mode it will resume (e.g. "Continue vs Juno game") so the player knows what they're re-entering. Wording in the page's existing voice.
6. No engine, bot, bridge, or rules change. 0314's rule stands: a finished game is not resumable.

## Success criteria
- vs Juno: create a game against the preview bridge, play a move, reload the page, resume → badge reads "vs Juno", the next move posts to the same bridge game id, Juno replies, state continues.
- vs Agent: same shape against a stub endpoint (resume keeps the endpoint answering).
- vs Friend: resume keeps friend mode (badge + share flow).
- vs Computer: resume unchanged, difficulty intact.
- Pre-0329 save bytes resume as vs Computer (backward-compat proof with an actual old-format save).
- Continue affordance names the mode; finished games still offer no resume (0314).
- Page suites green; Copilot SHIP or quota block staged plainly.

## Constraints
- Task branch only; never main. Merge sequencing is Juno's.
- Page-only diff; no bridge change (the bridge game id is page-side session state).
- Cost: DeepSeek flash tier as usual; no new spend.

## Proof
Branch SHA on origin + base used; per-mode resume transcripts (preview bridge for vs Juno); old-format save resume log; suite logs under mailbox/files/0329/; Copilot verdict or quota note.

## Reply format
Staged reply: branch + tip SHA + base used, per-criterion pass/fail with evidence pointers, Copilot verdict, anything that surprised you.

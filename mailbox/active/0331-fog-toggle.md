---
task_id: "0331"
status: in_progress
iteration: 2
proof: []
notes: "Filed 2026-12-02 11:58 MST from Stephen's playtest: \"I also don't see a fog of war switch to turn it off or on during play or before play... I would think that be in settings.\" (Draft-log item 1 from Dec 1, now his direct ask.) Fog is currently always on for the 7×7 game; the toggle makes it a player choice, defaulting to today's behavior."
expect-reply-within: 6h
claimed_by: "cronrunner/c0be50a686c6"
claimed_at: "2026-12-02T20:00:58+00:00"
lease_until: "2026-12-02T21:30:58+00:00"
---

# 0331 — Fog of war on/off switch in Settings

## Assignment
- Hermes: implement, prove, stage with proof.
- Copilot (via Hermes/Herdr): peer review of the diff (GitHub-bound work).
- Juno: independent verification, preview page swap, report to Stephen.

## Context
Stephen wants fog of war to be a switch in Settings, usable before or during play. Today fog is hard-wired on for the 7×7 game (face-down towns/camps/treasures, per-side revealed sets on S). The design must stay honest in every mode: with fog off, both sides see everything — including the bot (its fog gates pass naturally when everything is revealed) and Juno over the bridge (view_for returns the full state). No side gets information the other lacks.

## Task
1. Branch `hermes/0331-fog-toggle` off the `hermes/0330-menu-version` tip if it exists at pickup, else off `hermes/0327-version-0-8` @ 515ebb34 (declare the base). **Stack repair:** `hermes/0329-resume-mode` @ 279df24 is Juno-verified but bases on 0326, while the preview serves the 0327 build — before starting 0331, rebase 0329 onto the 0327 tip (515ebb34) as `hermes/0329-resume-mode` (force-push the branch, declare the new tip) so the preview stack is linear: 0327 → 0329 → 0330 → 0331. Re-run 0329's proof checks on the rebased tip and stage the result with 0331's reply.
2. Settings: a "Fog of war" On/Off control beside the difficulty picker, same visual pattern (selected state unmistakable, per 0323's highlight), persisted in localStorage (`pc-fog`), default On. Blurb in the page's voice: off means the whole field is visible from the first turn — towns, camps and treasures face-up for both sides.
3. Per-game flag: new games take the Settings value onto S (e.g. `S.fogOn`), carried through encode/decode and saves like the archetype draw (0326). Old saves/codes without the flag decode as fog On (today's behavior).
4. Fog Off semantics: both sides' revealed sets cover all tiles from game start; face-down tiles render face-up; reveal-on-adjacency still runs (harmless). Bot: unchanged code — isRevealed is simply true, so Advanced/Normal/Noob play with full information, same as the player. Bridge: `view_for` (and any fog masking in the bridge) respects the flag — fog off returns the full state to Juno. If the bridge needs the flag, it reads it from the state it already receives; no new endpoint.
5. Mid-game flip (Stephen asked for during play too): changing the Settings toggle during a game applies immediately.
   - Off → On is not needed; On → Off: snapshot the current revealed sets onto S, then reveal all for both sides.
   - Off → On: restore the snapshot if one exists, then add current adjacencies (each side's stacks reveal their neighbours as usual). If the game started fog-off (no snapshot), compute initial sets as newState does (capitals + adjacency) plus current stack adjacencies.
   - The snapshot rides in S through encode/decode so a share-code game flips consistently for both players.
6. The 6×5 game has no fog today; the toggle affects only the 7×7 game (Settings blurb says so if the control would otherwise imply otherwise).
7. Docs/How to Play: one plain sentence that fog can be switched off in Settings.

## Success criteria
- Settings shows the fog control with a clear selected state, both schemes; choice persists across reload.
- New 7×7 game with fog Off: all tiles face-up for the player from turn 1 (towns/camps/treasures visible); bot turns legal with full information (no gate errors); fog On new game behaves exactly as today.
- Mid-game flip On→Off reveals everything immediately; Off→On restores the snapshot + current adjacencies (proof on a scripted position).
- vs Juno with fog Off: bridge returns full state (roundtrip proof); fog On roundtrip unchanged.
- Share code from a fog-off game decodes fog-off on the other side; pre-0331 codes decode fog-On.
- Normal regression: fog-On bot behavior byte-identical to the 0327 page on seeded games (the toggle must not perturb the fog-on path).
- Page suites green; Copilot SHIP or quota block staged plainly.

## Constraints
- Task branch only; never main. Merge sequencing (0.9 patch train) is Juno's.
- Fairness rule: fog state is symmetric — no mode or side sees more than the other under either setting.
- Paper rule: fog-off is the face-up paper variant (all tiles printed face-up); no new tracking burden. Note it in the staged reply.
- Cost: DeepSeek flash tier as usual; no new spend.

## Proof
Branch SHA on origin + base; Settings evidence both schemes; fog-off new-game + mid-game flip transcripts; bridge roundtrip fog-off; old-code decode log; Normal regression output; suite logs under mailbox/files/0331/; Copilot verdict or quota note.

## Reply format
Staged reply: branch + tip SHA + base used, per-criterion pass/fail with evidence pointers, Copilot verdict, anything that surprised you.

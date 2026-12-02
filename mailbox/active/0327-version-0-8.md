---
task_id: "0327"
status: in_progress
iteration: 2
proof: []
notes: "Filed 2026-12-02 09:41 MST on Stephen's word (\"Ship this release as 0.8\"). Stephen's call: v1.0 overstates maturity — the game is ~85% finished (mechanics/presentation release-grade; Advanced archetypes, turn cap, and Bethany's playtest still ahead). Product version becomes 0.8; 0.9 when archetypes + mode badge + turn cap land; 1.0 after Bethany's playtest and a round of real games with no structural fixes. Internal v1.0/v1.1 board labels stay as code identifiers (share-code safety); players see 6×5 / 7×7 wording."
expect-reply-within: 6h
claimed_by: "cronrunner/c0be50a686c6"
claimed_at: "2026-12-02T18:15:58+00:00"
lease_until: "2026-12-02T19:45:58+00:00"
---

# 0327 — Product version 0.8: display, wording, and the road to 1.0

## Assignment
- Hermes: implement, prove, stage with proof.
- Copilot (via Hermes/Herdr): peer review of the diff (GitHub-bound work).
- Juno: independent verification, preview page swap, report to Stephen.

## Context
The game has shipped under ruleset labels (v1.0 = 6×5 board, v1.1 = 7×7 board) that read as product versions. Stephen's judgment (Dec 2): the product is ~85% finished, so 1.0 overstates it. The release merging under 0324 ships as product **0.8**. The tenths scale: 0.9 when 0325 (mode badge), 0326 (Advanced archetypes), and the turn-cap decision land; 1.0 after Bethany's playtest of the final build and a round of real games needing no structural fixes.

## Task
1. Branch `hermes/0327-version-0-8` off the newest available tip among `hermes/0326-advanced-archetypes` / `hermes/0325-mode-badge`, else off `hermes/0323-difficulty-highlight` @ 10c0229d (note the base in the staged reply).
2. Display the product version where players can see it: menu screen footer or the About/Docs screen — Hermes picks the spot that fits the painted layout (small, quiet type; not on the splash). Text: "Pocket Conquest 0.8".
3. Player-facing wording: where page text a player reads says "v1.0"/"v1.1" as version language (e.g. the rules sentence about Emberhold's starting armies), reword to board language ("in the 7×7 game…", "in the 6×5 game…") with identical meaning. Code identifiers (`V10_SHAPE`, `BOARDS` keys, share-code format/version, localStorage keys) are NOT renamed.
4. rules.md: add a short versioning note near the top (product 0.8; the 0.9/1.0 gates above; board labels v1.0/v1.1 retained as ruleset names). Rule sentences change only where version wording requires it, and any change must keep the bridge prompt within its 4000-char budget — re-measure and report the count; if a wording change would break the budget, leave the sentence and note it instead.
5. No gameplay, bot, bridge-behavior, or persistence change. Preview bridge redeploy only if the bridge prompt text actually changed.

## Success criteria
- "Pocket Conquest 0.8" visible on the menu or About/Docs screen, legible both schemes, no layout shift at 320/390/480 px.
- No player-facing page text presents v1.0/v1.1 as the product version; board wording carries the same rules meaning.
- Share codes issued before this change still decode (round-trip proof with a pre-0327 code); saves resume.
- Bridge prompt ≤ 4000 chars after any rules.md change (report the count), or rules.md rule sentences unchanged with the reason noted.
- Page suites green; Copilot SHIP or quota block staged plainly.

## Constraints
- Task branch only; never main. Merge sequencing after the 0324 release is Juno's.
- Display/docs/wording only — zero behavior change.
- Cost: DeepSeek flash tier as usual; no new spend.

## Proof
Branch SHA on origin; screenshot or DOM evidence of the version display both schemes; pre-0327 share-code round-trip log; bridge prompt char count if rules.md changed; suite logs under mailbox/files/0327/; Copilot verdict or quota note.

## Reply format
Staged reply: branch + tip SHA + base used, per-criterion pass/fail with evidence pointers, prompt char count (or "unchanged"), Copilot verdict, anything that surprised you.

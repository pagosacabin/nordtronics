---
task_id: "0322"
status: in_progress
iteration: 2
proof: []
notes: "Filed 2026-12-02 07:2x MST on Stephen's word. Juno's paired-seed audit on the merged page (250 layouts x 2 move orders) measured a 58.3% first-mover win rate, confirming ChatGPT's tourney (58.2%). Stephen chose the +1-army compensation knowing it overshoots bot-vs-bot (measured 45.2% first mover). Stacks on the 0321 release line; merge to main still awaits Stephen's final-playtest word."
expect-reply-within: 6h
claimed_by: "cronrunner/c0be50a686c6"
claimed_at: "2026-12-02T14:30:28+00:00"
lease_until: "2026-12-02T16:00:28+00:00"
---

# 0322 — Second-player compensation: Emberhold starts with 4 armies (v1.1 only)

## Assignment
- Hermes: implement on the 0321 release line, re-prove, redeploy the preview bridge, stage with proof.
- Copilot (via Hermes/Herdr): peer review of the diff (GitHub-bound work).
- Juno: independent verification (incl. re-running the paired-seed audit on the new build), preview page swap, report to Stephen.

## Context
Juno's audit (~/workspace/games/pocket-conquest/audit/AUDIT-SUMMARY-2026-12-02.md) on the merged 0321 page, Normal bot mirror, 250 layouts played with both move orders: first mover wins 58.3% of decisive games (p=0.0002); no layout or faction tilt — the edge is pure tempo. Compensation variants measured on the same layouts: +5 gold to the second player backfires under the bot's research-first policy (63.8%); first player at 5 gold does nothing (59.4%); **+1 army at the second player's capital overshoots to 45.2%**. Stephen picked the +1 army with the overshoot on the table. Nordhold always moves first in every mode, so the second player is always Ember.

## Task
1. Branch `hermes/0322-second-player-army` off `hermes/0321-v11-release` @ 4b336a5.
2. Setup change, **7×7 v1.1 games only**: Ember's capital starts with **4 armies**; Nordhold's stays at 3. Apply in both implementations:
   - Page: `newState` capital setup in pocket-conquest-page/index.html.
   - Engine: the Python starting-state builder in pocket-conquest-bridge (the same place capitals get their 3).
   v1.0 6×5 games are unchanged (3/3) — old share codes must keep playing as they did. In-flight saves/share codes carry explicit tile armies and need no migration; a game started before this change simply finishes under the old setup.
3. Rules text on every surface, one consistent sentence, substance: Nordhold moves first; Emberhold starts with 4 armies to Nordhold's 3 as the second player's compensation. Surfaces: pocket-conquest-bridge/rules.md, the page rules string (bridge prompt), and the page Docs/rules section.
   - **Prompt budget warning:** proof_techs measured the bridge prompt at 3997/4000 chars on the 0321 build — 3 chars of margin. Adding the sentence requires trimming wording elsewhere in the rules string without dropping any rule. proof_techs must pass with the sentence present; report the final char count.
4. Re-prove (logs under `mailbox/files/0322/`):
   - Fresh 7×7 game: nord capital 3 armies, ember capital 4 — page headless check + engine check.
   - Fresh v1.0 6×5 game: 3/3 both capitals.
   - A pre-change v1.1 share code/save still loads and plays (no migration, no crash).
   - Engine: both selftests, proof_split_stacks, proof_v11_board, proof_v11_fog, proof_techs — 0 failures, prompt ≤ 4000 with the new sentence.
   - Page suites: verify_taps, verify_moved, verify_personality, verify_splash — all green.
   - Rules sentence present on all three surfaces (grep proof).
5. Copilot peer review of the diff (4b336a5..tip). If quota blocks, stage that fact plainly; Juno carries the pass as owed.
6. Redeploy the preview bridge from the new branch (same layout/unit as 0321: pocket-conquest-preview.service, 127.0.0.1:8768). Prove: unit active, health ok, a fresh Juno-mode roundtrip whose returned state shows ember capital at 4 armies. Live bridge 8767 untouched.

## Success criteria
- Fresh v1.1 game starts 3 (Nordhold) vs 4 (Emberhold) in page and engine; v1.0 unchanged.
- The compensation sentence is on rules.md, the bridge prompt, and the page Docs; prompt ≤ 4000 chars.
- All suites/selftests green; old codes still load.
- Preview bridge redeployed and proven; live untouched.
- Copilot SHIP, or the quota block staged plainly.

## Constraints
- Task branch only; never main. Main merge still awaits Stephen's playtest word on the whole release line.
- No other balance or rules changes in this task. The turn-cap question is still open and stays out.
- Cost: DeepSeek flash tier as usual; no new spend.

## Proof
Branch SHA on origin; suite/selftest logs under mailbox/files/0322/; the fresh-game army counts (page + engine); proof_techs output with final prompt char count; preview bridge health + roundtrip state showing ember capital 4; Copilot verdict or quota note.

## Reply format
Staged reply: branch + tip SHA, per-criterion pass/fail with log pointers, final prompt char count, Copilot verdict, anything that surprised you.

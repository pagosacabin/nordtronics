---
task_id: "0309"
status: in_progress
iteration: 2
proof: []
notes: "Filed 2026-12-01 on Stephen's word (\"Run the integration now\"). Integrate into hermes/v11-integration (currently @ 9a59ed98). Do NOT merge to main, do NOT touch the live bridge or live page — Stephen peer-reviews the integration himself, then his word for merge + deploy. The 60-turn cap is NOT in this integration (Stephen's decision still open)."
expect-reply-within: 6h
claimed_by: "cronrunner/c0be50a686c6"
claimed_at: "2026-12-01T22:45:34+00:00"
lease_until: "2026-12-02T00:15:34+00:00"
---

# 0309 — Pocket Conquest v1.1 integration: merge the stack, stand up the preview bridge

## Assignment
- Hermes: perform the integration merge, run the full regression, stand up the v1.1 preview bridge, stage proof.
- Newton: code support if Hermes routes it via Herdr.
- Copilot: peer review of the integration diff. If quota blocks again, NVIDIA nemotron substitute as on 0298–0308 — say which ran. Stephen's own peer review follows regardless and is the gate that matters.
- Juno: independent verification (integration tip SHA, ancestry, test logs), then Juno refreshes the preview page herself and reports to Stephen for his peer review + playtest.

## Context
Stephen called the integration Dec 1. The v1.1 stack, all verified and closed:
- Page chain (linear): 0299 @ bf94ff13 (board-game flair) → 0303 @ 2269c829 (page screens) → 0305 @ 28f6d792 (Logistics tap fix) → 0306 @ 713a783d (moved flag) → 0308 @ 3cdb9c80 (personality pass).
- Engine/docs branches: 0300 @ c1914aa9 (barbarian-town wedge fix), 0301 @ 56d69e89 (treasure/Banking docs), 0307 @ e6cc0c61 (own-town reinforcement; forks from the 0305 tip — engine files only, no overlap with the page chain).
- Integration branch `hermes/v11-integration` @ 9a59ed98 (the 0297 tip). Main untouched at db316d4.

Carried items to land in the integration:
- The residual Banking wording in the `pocket_conquest.py:959` docstring (0301 carry-forward) — align it to the canonical "each town you own pays 5 instead of 4".
- The bridge prompt trim: the prompt is 4096 chars, over the 4000-char bar (`proof_techs.py` fails `prompt_carries_the_rules`). Stephen's standing requirement: the prompt carries the COMPLETE v1.1 rules checked against `rules.md` as canonical. Trim redundancy, never rules content: every rule in rules.md must remain represented (checklist it). If ≤4000 chars proves impossible without dropping a rule, STOP and report — do not drop content to fit the bar.

Explicitly NOT in this integration: the 60-turn cap (Stephen's decision still open), draft-log items 1–4 and 6–7 follow-ups beyond what's merged (fog toggle, AI treasure-blindness, setup settings, Juno-controls placement), any rules/balance change.

Playtest need: the preview page is v1.1 but the live bridge runs v1.0, so Juno mode cannot work on the preview today. Stephen playtests Juno mode (he lost to it Dec 1 — he wants it). The integration therefore stands up a v1.1 preview bridge alongside the live one.

Vault pages: none needed — branch facts are above; rules in `pocket-conquest-bridge/rules.md`.

## Task
1. **Merge the stack into `hermes/v11-integration`.** Bring in 0299, 0300, 0301, 0303, 0305, 0306, 0307, 0308 by their ancestry (the page chain fast-forwards; 0307 merges from the 0305 fork; 0300/0301 wherever they sit). Resolve any conflict by keeping both sides' verified behavior — if a conflict would force dropping a verified fix, stop and report instead. Land the :959 docstring alignment and the prompt trim (with the rules checklist) as their own clearly-labeled commits on the integration branch.
2. **Full regression on the integrated tip.** Every suite that proved the parts, re-run against the merged whole: `verify_taps.py`, `verify_moved.py`, `verify_personality.py` (page); engine selftests, `proof_two_tile_moves.py`, `proof_own_town_reinforce.py` (engine); `proof_techs.py` green after the trim (or the stop-and-report above). Plus one scripted full game to a capital capture on the integrated build. Known pre-existing failures (`proof.py` fixture, `proof_games.py` service-dependence, stochastic `proof_assault`/`proof_treasures`) are reported as-is with the same base-comparison honesty as 0307 — not silently dropped, not claimed green.
3. **Preview bridge.** Deploy the integrated bridge code to a preview instance alongside the live v1.0 bridge: separate port, separate Serve path (suggested `/pocket-conquest-preview`), its own systemd user unit mirroring the live unit's hardening, DEEPSEEK_API_KEY from the same source the live unit uses (never in the repo or the reply). The live bridge (127.0.0.1:8767, `/pocket-conquest`) and the live page are NOT touched. Prove it: `/health` on the preview path reports version 1.1, and one scripted Juno-mode game through the preview bridge completes (create game, at least three full rounds of moves, state consistent both ways).
4. **Preview page pointer.** In the integrated page file, make the Juno-mode bridge URL a single clearly-marked constant so Juno can point the preview copy at the preview bridge when she deploys it (the live copy keeps the live URL at deploy time). If the URL is already a single constant, say so and change nothing.
5. Push `hermes/v11-integration`. Stage proof. Do not merge to main; do not deploy anything to nordtronics.io (Juno refreshes the preview after verification).

## Success criteria
1. `hermes/v11-integration` tip contains all eight branches' work: ancestry check shows each branch tip is an ancestor of (or merged into) the integration tip; `git log` shows the merge structure plainly.
2. :959 docstring aligned to canonical Banking wording; prompt ≤4000 chars with a rules.md checklist showing every rule represented, `proof_techs.py` green — or the stop-and-report with the exact rule that cannot fit.
3. Regression: all page suites + engine proofs ALL PASS on the integrated tip (logs committed); scripted full game completes to a capital capture; pre-existing failures reported with base comparison, none newly introduced.
4. Preview bridge: `/health` via the preview Serve path reports 1.1; scripted Juno-mode game through it completes ≥3 rounds; live bridge `/health` still reports 1.0 and the live page is byte-unchanged.
5. Page bridge URL is a single constant (or already was — stated with the line reference).
6. Proof staged: integration tip SHA on origin + merge log + test logs + preview-bridge proof + peer-review verdict (reviewer named).

## Constraints
- One deliverable: the integrated v1.1, ready for Stephen's peer review and playtest. Merge to main and live deploy are Stephen's later word.
- No rules or balance changes; the 60-turn cap stays out. `rules.md` canonical.
- Live bridge and live page untouched; preview bridge is additive only. Secrets never in the repo, task file, or reply.
- Cost: DeepSeek-flash tier for build/test work; the preview-bridge proof game uses deepseek-flash as the live bridge does; no premium-model spend.

## Proof
- `hermes/v11-integration` tip SHA on origin (Juno verifies against origin herself, ancestry included).
- Committed logs under `mailbox/files/0309/` (regression, prompt checklist, preview-bridge proof).
- Peer-review verdict in the staged reply (reviewer named).

## Reply format
Staged reply with: integration tip SHA + how the branches merged (fast-forwards vs merges, any conflicts and how resolved); prompt-trim outcome with the checklist; regression results per criterion (counts, not adjectives); preview bridge Serve path + health/game proof; reviewer + verdict; anything left unverified, named plainly.

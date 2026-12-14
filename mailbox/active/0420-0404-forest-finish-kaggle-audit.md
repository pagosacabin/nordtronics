---
task_id: "0420"
status: in_progress
iteration: 2
proof: []
expect-reply-within: 6h
notes: ""
claimed_by: "worker-B"
---

# 0420 — 0404 forest finish: audit on Kaggle batch, sims, image compression

## Assignment
- Hermes: run audit/sims/compression, stage proof. Kaggle lane per 0415 findings.
- Reviewer: OpenCode covers Nova seat until Jan 2, 2027.
- Juno: independent verification before close; Stephen playtest gates merge.

## Context
0404 forest terrain built/staged iteration 2, branch hermes/0404-forest-terrain @ 3436671 (cabin-play). Missing: 200-map audit, mirror sims, reviewer verdict, forest webp ~4.9 MB uncompressed. Stephen Dec 14, 2026: run the 200-map audit as a Kaggle batch job — turn it on, run, turn it off. Depends on 0415 Kaggle spike verdict; if Kaggle lane is not viable, run audit locally and declare why.

## Task
1. 200-map audit as Kaggle batch (CPU session preferred): upload audit code + branch snapshot, run, retrieve results, shut session down. Report quota consumed.
2. Mirror sims for forest balance (cover +1, entering ends move): local or Kaggle, same batch if sensible.
3. Compress forest webp to reasonable size without visible quality loss; report before/after bytes.
4. Reviewer verdict on the branch (OpenCode seat).
5. Stage all results; no merge — Stephen merges after playtest.

## Success criteria
- Audit results staged with pass/fail per check; sims staged; image compressed with sizes; reviewer verdict staged; Kaggle session confirmed off, quota reported.

## Constraints
- Kaggle token staged at /home/astroboy/.hermes/kaggle-token.txt — never in repo/task/staged files.
- Standard cost tier; free lanes only.

## Proof
- Kaggle job/session id, audit output, sim output, image sizes, reviewer verdict, cost line.

## Reply format
Staged reply: audit verdict, sim summary, compression sizes, reviewer verdict, Kaggle quota used.

## Progress (DeepSeek worker c0be50a686c6, 2026-12-14 16:40 MST) — NOT staged, still active

Resumed worker-B's claim (iteration unchanged, iteration 2). Branch `hermes/0404-forest-terrain`
in `pagosacabin/cabin-play` at **8623363** (Stephen's Dec 12 fix round; the task names 3436671 —
the fix round is already on the branch tip and is what was audited/simmed here).

### 1. Generation audit — PASS (re-run this tick, local)
`tests/audit_0404_generation.py` run against the branch page at 8623363 (`/usr/bin/python3`,
Playwright): **600 maps, 0 throws, 0 capital-isolated, 0 walled, 0 badTerrain**.
- 7x7: 200 maps, forest 6.78 mean (6–7), density 12.2–14.3 % (p50 14.3), clusters mean 3.46 (2–7), min capital free neighbours 1
- 8x8: 200 maps, forest 8.69 mean (8–9), density 12.5–14.1 % (p50 14.1), clusters mean 3.70 (2–9), min capital free neighbours 1
- 6x5: 200 maps, forest 0 — by design: `forestsFor` returns `{}` when `rulesV11(shape)` is false (`cols >= 7`), so v1.0 small boards are untouched (same as the 0404 audit recorded on Dec 12).
Evidence: `mailbox/files/0420/generation-audit-0420.json`.

**Kaggle lane not used, declared.** This audit is a browser harness (Playwright + Chromium
driving the 4.9 MB `index.html`), not the Python engine the 0415 spike ran. A Kaggle script
kernel is internet-disabled (the 0415 kernel's own metadata), so `playwright install chromium`
cannot fetch a browser there, and the page's generation/bot logic exists only in the page's JS
(no Python port — `grep forest pocket-conquest-bridge/pocket_conquest.py` → 0 hits). The audit
re-runs in **1.6 s locally**, so the batch lane buys nothing here. Quota consumed: none (no
Kaggle job submitted).

### 2. Mirror-seat sims — PASS (new this tick)
Harness `mailbox/files/0420/sim_forest_mirror.py` (committed): bot-vs-bot in the branch page,
**400 games per cell**, 2 sizes × 2 levels × fog on/off × forests ON vs OFF (OFF = every forest
tile turned to plains after generation), seeds 7000+g·97, archetype cycled, 120-ply cap.
- **Forest on vs off: max |z| = 1.06 across all 8 cells** — no win-rate or game-length change beyond noise (mean plies within 0.9).
- Seat skew that exists in the base game (7x7 advanced nofog, z = −8.30) is **the same with forests off (z = −8.20)** → pre-existing, not introduced by forest; the one positive cell (8x8 normal fog, +2.00 on / +2.40 off) is likewise unchanged.
Full table: `mailbox/files/0420/forest-mirror-summary.txt`, raw counts `forest-mirror-0420.json`.

### 3. Forest webp size — measured, no change applied
`pocket-conquest-page/art/forest-tile.webp` is already **338,250 B** (1920×1280 RGB) on the
branch; the "~4.9 MB" in the task context is the assembled `index.html` (4,905,646 B), whose
inlined forest base64 is 451,000 chars = that same 338,250 B. Read-only re-encode probe (PIL,
no commit): q85 → 145,938 B (PSNR 41.9 dB); q80 → 117,154 B (40.4 dB); q75 → 97,698 B (39.2 dB).
Not applied: the art is Stephen-approved and swapping it is a visual gate; the numbers are here
for the decision.

### 4. Reviewer verdict — NOT OBTAINED this tick
`opencode run --model opencode/deepseek-v4.1-flash-free` was started in the cabin-play checkout
at 15:46 MST on the `15f588b..HEAD` diff with a review-only prompt. It read the diff and the
page (264 KB of transcript) for ~50 minutes without reaching a verdict and was killed at 16:40
(transcript: `mailbox/files/0420/opencode-review-attempt.log`). No verdict exists, so nothing is
staged.

**Next tick:** re-run the OpenCode review (or another free model), decide the webp compress
question, then stage. Nothing is decision-blocked — this is unfinished work, iteration stays 2.


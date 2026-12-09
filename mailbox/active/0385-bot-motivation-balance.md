---
task_id: "0385"
status: in_progress
iteration: 2
proof: []
notes: "Stephen playtest Dec 9 2026 (14:51-14:54 MST, screenshots, 7x7 vs Normal, fog on): Ember stalled — turn 3: 3 tiles/5 armies/11g (Nordhold 7/6/22); turn 8: 8 tiles/6 armies/25g banked (Nordhold 20/25/27, income +46 vs +19). Income per tile is even (2.3 vs 2.4 g/tile); the blowout is tile count compounding. Stephen's framing: snowball is the point of the game — do not nerf it; the fix is bot motivation: 'how to get him going, give him motivation — what motivates the AI to do what it needs to do.' Balance round resumes on this task (parked since 0362/Dec 8)."
expect-reply-within: 6h
claimed_by: "cronrunner/c0be50a686c6"
claimed_at: "2026-12-09T22:46:32+00:00"
lease_until: "2026-12-10T00:16:32+00:00"
---

# 0385 — Bot motivation: expansion, spend, pressure, recovery drives

## Assignment
- Hermes: audit bot policy, implement drives, stage sim proof.
- Nova: peer review (open lane, play project — generic review; bot-policy changes get the full regression treatment).
- Juno: independent verification of branch SHA, preview bytes, sim methodology and numbers.

## Context
Stephen's Dec 9, 2026 playtest (7×7 vs Normal, fog on) exposed a bot-economy stall, measured from his screenshots:

| Turn | Ember tiles | Ember armies | Ember gold | Ember income | Nordhold tiles/armies/income |
|---|---|---|---|---|---|
| 3 | 3 | 5 | 11 | +9 | 7 / 6 / +19 |
| 8 | 8 | 6 | 25 | +19 | 20 / 25 / +46 |

Ember expanded (+5 tiles in 5 turns) but built ~1 army while banking 25 gold. Income per tile is even (2.3 vs 2.4 g/tile) — the income formula (capital 5, town 4, other 2) is **not** the problem and Stephen explicitly does not want the snowball nerfed: snowballing the economy is the point of the game. The failure is bot drive: slow opening expansion (3 tiles at turn 3) and a build-spend stall (gold hoarding).

Tier contract (Stephen, Dec 7, 2026): Noob = easy, Normal = fair, Advanced = hard, difficulty from decision quality, **no resource handicaps**. Parked Advanced fixes from the Dec 8 round ride along: phase-0 lethal capital-snipe check before defence; attack a threatening stack as a winning trade instead of always garrisoning; defer non-essential tech when a stronghold is threatened; emergency army builds at threatened strongholds. Multi-stack concentration must re-prove itself against 0362's measurement that mass-before-attack was harmful. Fog honesty is a hard line (0371): the bot may scout, escalate, and pressure — never peek.

Current stack: base on the latest preview tip at claim time (0384 if staged, else 0383 tip `72d16d9`) — declare the base in the staged reply. Live 0.8 untouched.

## Task
1. **Audit first.** Read the bot decision policy as shipped (all tiers) and stage a short audit in the reply: how expansion targets are chosen, when gold converts to armies (thresholds, tech-saving rules), how attacks/defence are evaluated, and where the turn-3/turn-8 stall comes from in code terms. Name the specific rules responsible for (a) slow opening expansion, (b) gold hoarding.
2. **Implement four drives** (all tiers share the economy drives; tiers differ in tactical sharpness per the tier contract):
   - **Expansion drive:** unclaimed towns/tiles are valued and raced early; opening expansion pace targets a competent baseline (declare the target from sims).
   - **Spend drive:** gold above a declared threshold converts to armies unless saving for a named tech with a deadline (declare both numbers); idle-gold turns are treated as a defect metric.
   - **Pressure drive:** contest border tiles, attack undefended/weakly-held expansions, force the leader to defend; includes the parked winning-trade attack rule.
   - **Recovery drive:** when behind on income/tiles, prioritize income tiles and towns over tech; emergency builds at threatened strongholds; defer non-essential tech under threat; phase-0 capital-snipe check before defence.
3. **No handicaps.** No gold/army/income bonuses for any tier. Noob may keep deliberate decision slack (declare what slack remains and why it reads as "easy" rather than "broken economy" — Noob must still spend and expand, just worse).

## Success criteria
Bot-vs-bot sims (fog on, 7×7 and 8×8, declared seed set, ≥40 games per pairing unless declared otherwise), trajectories reported per turn (tiles, armies, gold, income):

1. **Spend metric:** in Normal-vs-Normal sims, median banked gold at turn 8 ≤ 2× army cost (declare army cost); idle-gold turns (gold ≥ 2× army cost, no build, no named tech saving) < 10% of bot turns.
2. **Expansion metric:** median tiles at turn 3 and turn 8 within 15% of the stronger seat's median in mirror sims (no seat systematically stalls); declare both numbers against the pre-change baseline sims run on the same seeds.
3. **Competence benchmark:** Normal bot vs the pre-change Normal bot (same seeds): new Normal wins ≥ 60% — the motivation drives must measurably play better, not just differently.
4. **Tier separation preserved:** Advanced beats new Normal ≥ 60%; Noob loses to new Normal ≥ 60% (declare actuals). Advanced-vs-Advanced seat balance: no seat > 65% (0369 bar).
5. **Parked fixes verified:** capital-snipe check, winning-trade attack, emergency build, tech deferral each demonstrated in a targeted sim scenario or unit test (declare which); multi-stack concentration either re-proven beneficial on sims or left out with the measurement stated.
6. **Fog honesty:** bot decisions use only fog-legal information (state the mechanism — view masking — and a test that would catch peeking); 0371 deadlock regression green.
7. Engine/rules unchanged except bot policy; existing suites green; live 0.8 md5 unchanged. Stephen's playtest (does Normal feel alive? does Advanced still push?) gates close.

## Constraints
- Sim methodology declared in full: seeds, game count, board sizes, fog on, turn cap used in sims (declare; Stephen's product turn-cap decision is still open — sims may use a declared cap for termination).
- Pre-change baseline sims on identical seeds are mandatory — every improvement claim is against that baseline, not against Stephen's single playtest game.
- Cost: sims run locally on the laptop; declare runtime. No paid API spend beyond the usual crew budget.

## Proof
Stage with: branch name + tip SHA on origin; preview URL + md5 + byte count; the policy audit (named rules); baseline vs new sim tables (trajectories, spend/expansion metrics, tier pairings); targeted-fix demonstrations; test counts (new + existing, 0 FAIL); Nova's verdict; raw sim logs under `mailbox/files/0385/`. Juno verifies branch SHA against origin, preview md5 by independent fetch, and re-runs a sim subset from the staged seeds to spot-check the tables.

## Reply format
Standard staged reply: front matter with proof pointers, audit summary, drives implemented with declared thresholds, baseline-vs-new tables, Nova verdict, deviations declared plainly.

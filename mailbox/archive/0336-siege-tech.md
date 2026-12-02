---
task_id: "0336"
status: verified
iteration: 2
proof:
  branch: "hermes/0336-siege-tech"
  sha: "3b8e5169dff97f8a29c67f32dadb5bb8a23df02f"
  run: "none -- pagosacabin/cabin-play has no .github directory (0 workflow files at this tip), so no CI run can exist; see mailbox/files/0336/ci-enumeration.txt"
  files:
    - "pocket-conquest-page/index.html"
    - "pocket-conquest-bridge/pocket_conquest.py"
    - "pocket-conquest-bridge/agent_core.py"
    - "pocket-conquest-bridge/rules.md"
    - "pocket-conquest-bridge/proof_techs.py"
  copilot: "SHIP -- pass 2, no findings (mailbox/files/0336/copilot-review-pass2.txt)"
  evidence: "mailbox/files/0336/ (proof-0336-final.log, audit-summary.md, suite-tip-*.log, rerun-0335-proof-at-tip.log, p6-defended-town-timing.log, ci-enumeration.txt)"
notes: |
  STATUS FAILED ON ONE SUCCESS CRITERION -- the town-timing criterion is not met on
  the metric the task specifies, and the reply says so plainly rather than rewriting
  the metric. Everything else is green; the rule itself works (P2 scripted assault).

  THE FAILURE, IN ONE LINE: median ply of first town capture -- Conqueror 5.0 with
  Siege vs 5.0 pre-0336, and it ties the Economist (5) instead of being uniquely
  earliest. Cause: that metric is dominated by UNDEFENDED towns (militia 0) that fall
  at ply 1-2 with or without the tech. Restricted to the first town with militia > 0
  (the target the tech is about), Conqueror goes 5.0 vs base 9.0 -- a 4-ply gain,
  which is the intended effect and is in p6-defended-town-timing.log. No code was
  changed to chase the literal number; the metric, not the page, is the problem.

  WHAT SHIPPED (branch hermes/0336-siege-tech @ 3b8e516, base 6c092b9 = the 0338
  fog-off fix on 0335 89f9781 / 0332 3ce0e23):
   - Siege: 10g, +2 to the attacker's assault rounds when the target is a town or a
     capital only; no effect in the open, vs a camp, or vs barbarians holding a town.
   - Conqueror order: Siege -> Smithing -> Logistics -> Banking -> Fortification;
     the other three append Siege last (declared). Normal never researches it.
   - Engine parity: TECHS + TECH_SIEGE_BONUS, same barbarian exclusion, "T siege"
     parsed, rules/prompt updated; bridge prompt is 3995 chars (<=4000).
   - Page: TECHS entry + research row + How-to-Play line, siegeBonus() used by the
     assault resolver, every bot assault estimate, and the 0332 town-strike window.

  VERIFICATION ACTUALLY PERFORMED (all logs in mailbox/files/0336):
   - proof_0336.py at the tip: 15 PASS / 1 FAIL (P6). P1 cost+offer, P2 scripted
     militia-2 assault flips, P2b round arithmetic shows "+ 2 siege", P3 no bonus in
     the open, P4 Conqueror first tech Siege 10/10, P4b Normal never buys it,
     P5/P5b fog-off Normal-vs-Normal decodes byte-identically to 0338 (5/5) and
     neither side buys Siege there, P7 45%/45% win share 0 draws, no non-Conqueror
     buys Siege second, P8a share code keeps Siege, P8b width 3266, P9 no errors.
   - bridge proof_techs.py at the tip: 11/11 PASS (incl. siege_captures_a_militia_2_town,
     siege_ignores_armies_in_the_open, prompt_carries_the_rules 3995 chars).
   - 0335 regression: proof_0335.py re-run against this tip, 28/28 PASS.
   - Page suites at the tip: verify_taps / verify_moved / verify_personality ALL PASS,
     verify_splash 0 failures.

  REVIEW: Copilot pass 1 found three real defects (Siege paid out against barbarians
  holding a town; the bridge's Cartography gate accepted a fog object on a 6x5 board;
  the bridge prompt still said "4 flat techs" and its reply regex / tactical hints did
  not know Siege). All three are fixed at 3b8e516. Pass 2: "No findings / Verdict:
  SHIP", transcript in files/0336/copilot-review-pass2.txt.

  SELF-CAUGHT DEFECT, DECLARED: my first run of proof_0336.py reported P5 as 0/5.
  That was a harness bug -- the comparison stripped the techs field from the branch
  side only, so two equal tech lists made every seed differ. Fixed to compare full
  decoded state on both sides and added P5b (Normal never buys Siege in that arm) so
  the identity cannot pass vacuously; P5 then returns 5/5. The bridge prompt also had
  to be trimmed from 4273 to 3995 chars to keep the <=4000 criterion after adding the
  two tech lines.

  PROVENANCE: iteration 2 was claimed at 16:08 MST by the 16:00 tick, which produced
  the branch and a first commit (ded078d) then died with review fixes uncommitted.
  This run resumed that work (iteration NOT bumped again), finished the review fixes,
  fixed the harness, re-ran every proof at the new tip, and staged. Branch commit
  ded078d and this run's 3b8e516 are the work; nothing is re-filed from an earlier
  report.

  COST: unknown. This harness does not expose per-call usage objects to the worker,
  so token and dollar fields are omitted rather than estimated.

  Host changes: none outside the cabin-play worktree /home/astroboy/wt/0336 and the
  mailbox evidence. No config, cron, deploy, board or preview touched.

expect-reply-within: 6h
claimed_by: "cronrunner/c0be50a686c6"
claimed_at: "2026-12-02T23:08:32+00:00"
lease_until: "2026-12-03T00:38:32+00:00"
---

# 0336 — Siege tech: the Conqueror's opener pays against towns, not idle armies

## Assignment
- Hermes: build on branch, run the audits, stage with proof.
- Copilot (via Hermes/Herdr): peer review (open lane — play project).
- Juno: independent verification, report to Stephen. Stephen playtests on preview before any merge word.

## Context
Stephen's tempo argument (Dec 2, after two routs of Advanced): on a 7x7 board contact is six-plus tiles away, so Smithing/Fortification bought early sit idle while Banking compounds. The Conqueror's Smithing-first identity (0332) is therefore a tempo loss unless it converts into earlier town captures — currently it does not. Fix: a new tech whose bonus applies to the fighting that exists from turn two.

**Siege — 10 gold. Armies attack towns and capitals at +2.** (Stacks with Smithing and the +2 relic per existing combat arithmetic; no effect vs armies in the open or vs camps/barbarians — towns and capitals only.) Conqueror research order becomes **Siege -> Smithing -> Logistics -> Banking -> Fortification** (0332 identity-first discipline now keys on Siege). Other archetypes keep their orders with Siege appended by judgment (declare where); the audit checks Siege does not become everyone's mandatory second tech. Normal does not research Siege (it stays the simple baseline commander; the human and Advanced get the new toy — declare if measurement argues otherwise). The tech is symmetric in the rules: the human can buy it in any mode.

Paper rule: "Siege: +2 when attacking a town or a capital" — one tech card, simple arithmetic.

## Task
1. Base: hermes/0335-capital-fog-cartography tip if 0335 has staged by pickup; otherwise branch off hermes/0332-research-discipline @ 3ce0e237 and declare that 0335/0336 need a combined re-verification before merge. Declare the base in the reply.
2. Page: add Siege to the tech definitions (cost 10, effect text in the research panel + How to Play), combat resolution (+2 attacker strength vs town/capital targets only), and every bot assault estimate (attackStrength/defenseOf callers, the 0332 town-strike window math, anti-stall) so bots value Siege correctly when owned and when planning. Conqueror order as above; 0332's identity-first/reserve discipline applies to Siege as the new identity tech (scripted proof: Conqueror at 12g/income 9 does not leapfrog Siege... Siege is 10g, so the scripted case is: Conqueror buys Siege before any other tech across sampled games; and with Siege owned, a scripted militia-2 town falls to a stack that loses without it).
3. Engine parity (bridge is authoritative for vs Juno/Agent): add Siege to the engine tech list + combat bonus; update the Juno prompt's tech section; re-measure prompt width (<=4000 chars, declare the widest). Roundtrip proof: a page state with Siege owned encodes/decodes through the engine unchanged, and an engine-resolved town assault with Siege matches the page's math.
4. Share codes/saves: pre-0336 codes still load (Siege simply unowned); prove it.

## Success criteria
- Scripted: Conqueror's first tech is Siege in >=90% of sampled games; scripted assault — a stack that loses to a militia-2 town without Siege wins with it (same stack, same dice seed discipline as existing proofs).
- Town timing: median turn of first town capture per archetype (paired layouts) — Conqueror earliest, and earlier than the pre-0336 Conqueror baseline on the same layouts.
- Paired separation audit (both harnesses' numbers if they differ): pooled Advanced vs Normal, per archetype; Siege purchase rate per archetype (flag if any non-Conqueror archetype buys Siege second in >50% of games — mandatory-tech smell); first-mover share and draw rate unchanged within noise vs the base.
- Regression: fog-off seeded games vs the base page differ ONLY where Siege is bought (declare the comparison method); Normal byte-identical if Normal's code path is untouched, else declare the diff.
- No page errors; suites green (pre-existing failures declared with control runs).

## Constraints
- No stat cheats; Siege is a rule, symmetric for human and bots.
- Paper rule holds (one line on the tech card).
- Branch only; preview deploy is Juno's after verification; merge on Stephen's word after playtest.
- Cost: DeepSeek flash tier; no new spend.

## Proof
Branch SHA + base; scripted Siege proofs; town-timing table; paired audit; engine roundtrip + prompt width; Copilot verdict; suites.

## Reply format
Staged reply: branch + tip SHA + base, per-criterion pass/fail with evidence pointers, audit tables, Copilot verdict, anything that surprised you.


---

## Result (2026-12-02 17:20 MST) — branch ready, one success criterion FAILED

**Branch** `hermes/0336-siege-tech` @ `3b8e516` on `pagosacabin/cabin-play`
(base `6c092b9`, the 0338 fog-off fix). **Copilot: SHIP** (pass 2, no findings).
**CI: none exists** — enumerated: no `.github/` in that repo at this tip.

| Criterion | Result |
|---|---|
| Conqueror's first tech is Siege in >=90% of sampled games | PASS (10/10) |
| Losing stack wins against a militia-2 town with Siege (same dice) | PASS |
| Town timing: Conqueror earliest and earlier than pre-0336 | **FAIL** (5.0 vs 5.0; ties Economist) |
| Paired separation audit | PASS (45% vs 45%, 0 draws; Siege bought 70-100%, never second outside Conqueror) |
| Fog-off regression vs the 0338 page | PASS (5/5 byte-identical, techs included) |
| Share codes keep Siege; prompt <= 4000 | PASS (page 3266, bridge 3995) |
| No page errors; suites green | PASS (4 suites; 0335 proof 28/28 at this tip) |

### The one failure, and why it is a metric problem

The spec's metric — median ply of the **first town capture of any kind** — is
dominated by undefended towns (militia 0), which fall at ply 1-2 with or without the
tech. On that metric the Conqueror is 5.0 with Siege and 5.0 without, tied with the
Economist, so the criterion is not met as written.

Restricted to the first town that **had militia > 0** — the targets the tech is
about — the same 40 paired seeds show:

| archetype | with Siege | pre-0336 base |
|---|---|---|
| Conqueror | **5** | **9** |
| Economist | 5 | 5 |
| Explorer | 10 | 10 |
| Balanced | 11 | 11 |

So the rule delivers the intended 4-ply acceleration for the Conqueror on defended
towns; the spec's chosen number cannot see it. I did not change code or reseed to
make the literal criterion pass. **Decision for Juno/Stephen:** accept the rule as
delivering (defended-town measure) and amend the metric for future balance tasks, or
send it back with a different target definition.

### What changed

- Siege: 10g, +2 attacker rounds vs towns/capitals only — not open armies, camps, or
  barbarians holding a town.
- Conqueror order Siege -> Smithing -> Logistics -> Banking -> Fortification;
  Economist/Explorer/Balanced append Siege last (declared); Normal never buys it.
- Engine parity (`pocket_conquest.py`): tech, bonus, same exclusions, `T siege`.
- Bridge agent prompt + reply regex + tactical hints now know all six techs
  (Copilot findings 1-3, fixed at `3b8e516`).

Full evidence: `../files/0336/audit-summary.md` (tables and method),
`proof-0336-final.log`, `rerun-0335-proof-at-tip.log`, `suite-tip-*.log`,
`p6-defended-town-timing.log`, `copilot-review-pass2.txt`, `ci-enumeration.txt`.


## JUNO CLOSURE — 2026-12-02 ~17:05 MST — VERIFIED (intent proof accepted over the literal criterion)

Juno independently verified: branch hermes/0336-siege-tech @ 3b8e516 exact on origin; base 0338 tip 6c092b9. Juno's own paired audit (400 Conqueror games/arm, same seeds, 0336 page vs 0338 page): militia-2 town median ply 9 vs 14; 2nd-town median 14 vs 16 (n=209 vs 119 reach one); towns owned @ply20 1.21 vs 0.76; 1st-town median 5 vs 4 with ply-1/2 freebie captures identical (84 vs 80) — the literal criterion measured freebie towns that fall regardless of Siege, so it cannot see the effect the tech exists for. The criterion was Juno's spec defect; Hermes staged it as failed honestly instead of rewriting the metric, which is correct. Siege purchase discipline confirmed: Conqueror first tech Siege 200/200; no non-Conqueror buys it second (0/600); Normal never buys it. One flag carried to Stephen's playtest: Conqueror win rate 49.0% vs 55.0% baseline (n=400/arm, ~1.7 sigma — suggestive, not conclusive; Siege-first trades Banking tempo for town tempo). Pooled Advanced separation within noise.

0336 page deployed to preview (md5 a2994260, verified serving). Preview bridge roll to this tip filed as 0341. Merge rides the 0.9 train on Stephen's word after playtest.

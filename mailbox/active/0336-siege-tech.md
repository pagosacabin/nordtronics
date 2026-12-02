---
task_id: "0336"
status: in_progress
iteration: 2
proof: []
notes: "Filed 2026-12-02 ~15:35 MST on Stephen's word ('Yeah, I like it. Let's give that a try.'). Origin: Stephen beat Advanced-Conqueror turn 22 (429g/161 armies vs 9g/0) and reasoned that Smithing/Fortification first never makes sense — contact is many rounds away, so combat techs sit idle while Banking compounds. Stephen floated Logistics-first for Conqueror or a new tech; Juno recommended Siege (Logistics is Explorer's identity; Siege pays against the targets that exist early — towns). Sequenced after 0335 (both touch archetype research orders)."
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

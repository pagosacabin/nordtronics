---
task_id: "0335"
status: in_progress
iteration: 2
proof: []
notes: "Filed 2026-12-02 ~15:05 MST on Stephen's word. His two ideas, same conversation: (1) fog covers the enemy capital too — neither side knows where the other's capital is until scouted; (2) a new tech (his words: diplomacy or map making) that reveals the other side. Juno's vetting: Cartography, 10g, reveals the enemy capital + fixed terrain (towns/camps/treasures) for the buyer; enemy armies stay fogged ('a map, not spies'). Ships only if the paired audit says discovery luck doesn't coin-flip games; Stephen playtests on preview before it joins the 0.9 train."
expect-reply-within: 6h
claimed_by: "cronrunner/c0be50a686c6"
claimed_at: "2026-12-02T22:15:46+00:00"
lease_until: "2026-12-02T23:45:46+00:00"
---

# 0335 — Capital fog + Cartography: neither side starts knowing where the enemy capital is

## Assignment
- Hermes: build on branch, run the audits, stage with proof.
- Copilot (via Hermes/Herdr): peer review (open lane — play project).
- Juno: independent verification (own harness + audit replication), report to Stephen. Stephen playtests on preview before any merge word.

## Context
Today capitals are always visible: both bots read the enemy capital's location from turn one (Normal builds toward it, Advanced funnels toward it) and the human sees it too. Fog (0331 toggle) covers towns/camps/treasures only. Stephen's change: with fog ON, the enemy capital is hidden until scouted (revealed by adjacency like other tiles) — symmetric ignorance. Paired with it, a new tech that buys the knowledge: **Cartography, 10 gold** — reveals the enemy capital and all fixed terrain (towns, camps, treasures) for the buyer, permanently (fixed features don't move); enemy army positions stay fogged. The strategic fork: scout with armies (free, slow, ties up stacks) or buy the map (gold + the turn's one research slot).

Paper rule holds: fog-on, the capital tile starts face-down and flips when scouted; Cartography is a tech card — buy it and the opponent flips their capital (and terrain tiles) for you. Fog OFF (0331 toggle) = everything visible = today's game exactly, and Cartography is not offered.

## Task
1. Branch off hermes/0332-research-discipline @ 3ce0e237 (current preview tip); declare the base.
2. Capital fog (fog ON only): the enemy capital tile is fogged until revealed by the existing reveal mechanics (adjacent move etc.). The human's view and every bot read of the foe capital go through the same knowledge gate: a side may use the foe capital's location only if its fog state includes it. Audit every read site (capitalOf(foe) callers: build targeting, funnel/step scoring, attack targeting, win-path logic) — no read may use an unrevealed capital. A side's OWN capital is always known to itself.
3. Bots under capital fog: until the foe capital is revealed, bots explore (move toward unrevealed territory / board regions they have not scouted) instead of beelining. Advanced archetypes: reveal weights already exist — tune by measurement if needed; Explorer should find capitals fastest by design. Normal: same knowledge gate (it may not use an unrevealed capital) plus a simple explore fallback so it can still find and threaten the capital; Normal's fog-OFF behavior must remain byte-identical to the 0332 page.
4. Cartography tech: cost 10g; researchable once per game per side (one-research-per-turn rule unchanged); on purchase, the buyer's fog state gains the foe capital + all fixed terrain tiles (towns, camps, treasures), permanently. Enemy stacks/armies are NOT revealed. Not offered when fog is OFF. Research orders: add Cartography to each archetype's order by judgment + measurement (suggested starting point: Explorer second after Logistics; Conqueror second after Smithing; Economist after Banking; Balanced after Banking) and to Normal's preference list; the 0332 identity-first discipline still governs the first tech. Share codes/saves: no format change expected (fog state + techs already travel); prove a pre-0335 share code still loads and plays (capital visible in old codes = revealed for both, declare the handling).
5. UI: research panel shows Cartography with cost and effect text; How to Play gains one line each for capital fog and Cartography; the enemy capital renders as fog (existing fog art) until revealed.

## Success criteria
- Fog honesty, extended poison test: with fog ON, relocate the hidden foe capital (and separately poison hidden stacks as before) — every bot's first decisions (moves, builds, research) are identical across poison variants until a reveal legitimately occurs. Scripted proof.
- Scripted discovery: a bot with no Cartography finds the foe capital by scouting in sampled games (report median discovery turn per archetype); a bot that buys Cartography knows it the turn of purchase.
- Paired balance audit (report both harnesses' numbers if they differ): fog-ON capital-fog vs fog-ON visible-capital baseline — first-mover win share, mean game length, draw rate, Advanced-vs-Normal separation pooled and per archetype, Cartography purchase rate per archetype and buyer win share. The change ships to preview regardless; the audit numbers are Stephen's evidence for the merge call. If first-mover share moves outside 45-55% or draws spike, say so plainly and propose the compensation adjustment rather than silently retuning.
- Fog-OFF regression: seeded fog-off games encode identically to the 0332 page (Normal and Advanced both); Cartography absent from the research list with fog off.
- No page errors; existing suites green (declare any pre-existing failures with the control run, as 0332 did).

## Constraints
- No stat cheats: knowledge gating only; no bot may read unrevealed state.
- Paper rule: every mechanic must work face-down on a table (capital tile flips on scout; Cartography card flips it on purchase).
- Branch only; preview deploy is Juno's after verification. Merge rides Stephen's word after his playtest.
- Cost: DeepSeek flash tier; no new spend.

## Proof
Branch SHA on origin + base; poison-test log; discovery-turn stats; paired audit table; fog-off regression log; Copilot verdict; suites.

## Reply format
Staged reply: branch + tip SHA + base, per-criterion pass/fail with evidence pointers, the audit table, Copilot verdict, anything that surprised you.

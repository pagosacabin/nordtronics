---
task_id: "0350"
status: superseded
iteration: 1
proof: []
notes: "Filed 2026-12-03 ~08:15 MST by Juno on Stephen's direction (reviewer feedback he adopted): the Docs/rules become a tiered rulebook — Quick Start (60-second explanation), Basic Rules, Advanced Mechanics, Complete Rulebook — keeping the existing detailed documentation intact as the deepest tier. Mode cards get plain one-line descriptions; the Agent mode's technical explanation moves behind an expandable info section. Juno verified the companion technical question separately (fresh-session bridge pre-fill works; blank only in static HTML extraction) — no fix needed there. || SUPERSEDED 2026-12-03 08:34 MST: this file re-created 0350 in inbox/ because the worker had already moved the task to active/ when the amend landed (b1d88b1, 08:16). Its only new requirement vs the spec the worker was building — Friend card = 'Play a friend by link or share code.', no pass-and-play wording — is now implemented and staged in mailbox/staged/0350-tiered-rulebook.md at hermes/0350-tiered-rulebook @ 98c02ea. Read that reply; this file is not a separate task and must not be picked up."
expect-reply-within: 6h
---

# 0350 — Tiered rulebook + mode-card copy + Agent explainer behind expandable

## Assignment
- Hermes: page-only build (Docs restructure + play-screen copy), stage with screenshots.
- Copilot: open-lane review.
- Juno: verify (content accuracy vs engine, tiers present, expandable collapsed by default, screenshots at phone width), push to preview, report.

## Context
The current rules documentation runs ~76 lines — comprehensive, but a wall for a new player. Stephen's direction: keep the detailed documentation, give newcomers a gentler entry point. The play screen's opponent cards also need plain-language descriptions, and Agent mode (connect your own AI) is a feature most players won't understand at first sight — its technical explanation belongs behind an expandable section, not in the main flow.

## Task

### 1. Tiered rulebook (Docs screen)
Restructure the Docs screen into four tiers, in this order:
- **Quick Start** — a 60-second explanation. Short lines, plain words. Must cover: the goal (capture the enemy capital), your turn in three beats (collect gold, build/move armies, fight), one stack moves one tile, fights are dice + stack size, towns pay gold each turn. Target: readable in under a minute, roughly 8-12 short lines.
- **Basic Rules** — setup (capitals, towns, face-down tiles), turn order (Nordhold first; Emberhold starts with 4 armies to Nordhold's 3 on 7x7), gold income (capital 5, town 4, other owned tiles 2), building armies (5 gold each), moving, fighting (dice, stack size, defender bonuses: hills +1, towns/capitals defend), capturing towns, winning by taking the enemy capital.
- **Advanced Mechanics** — fog of war and scouting (move adjacent to flip a tile), barbarian camps (2 armies, hidden until revealed), treasures (gold, armies, or a +2 relic), militia growth in towns, and the six techs with costs and effects: Smithing 10 (+1 attack), Fortification 10 (+1 defense), Logistics 15 (move 2 tiles, no attack after), Banking 15 (your towns pay 5), Siege 10 (+2 attacking towns/capitals), Cartography 10 (reveal the foe capital and all fixed terrain). Research: one per turn, any time during your turn. Also: playing a friend (join link; share codes as the no-server fallback), and the paper-play note (the game is playable with dice and tokens).
- **Complete Rulebook** — the existing detailed documentation, preserved intact (move it, don't rewrite it). This is the deepest tier and the reference of record.

Content accuracy is the bar: every number and rule above must match the engine as shipped on the 0348 page. Where the spec and the code disagree, follow the code and flag the disagreement in the staged reply — do not silently pick one. Do not state a turn cap (undecided) or any rule not in the engine.

### 2. Mode-card descriptions + visual priority (play screen)
Opponent cards get these one-line descriptions, verbatim:
- Computer — Play immediately.
- Friend — Play a friend by link or share code. (Stephen, Dec 3: no pass-and-play wording — the join link is the main path, codes the fallback.)
- Juno — Play against your online AI opponent.
- Agent — Connect your own AI.

Visually prioritize the cards in that order — Computer first and most prominent (the immediate-play path), then Friend, then Juno, with Agent last and visually quieter. The four modes are not equally approachable; the layout should say so at a glance while keeping the painted look.

### 2b. Intro tagline (menu screen)
Under the intro menu buttons (New Game, Settings, How to Play), add this tagline, verbatim:
"Build your kingdom. Discover hidden treasures. Command your armies. Conquer the crown."
Styled to sit quietly under the buttons in the painted theme; it must not push the menu off a phone screen at 360-412px.

### 3. Agent explainer behind expandable
In the Agent pane, the technical explanation (bridge address, how an external agent connects, protocol details) goes inside a collapsed-by-default expandable section (details/summary or equivalent). The pane's visible surface stays plain: what Agent mode is, in one or two sentences, plus the controls. The expandable must work by tap on a phone and keep the painted look.

## Success criteria
- Docs screen shows the four tiers in order; Quick Start fits the 60-second bar (state its line/word count in the reply).
- Complete Rulebook tier contains the pre-existing detailed text intact (diff evidence: the old text present verbatim, moved not rewritten).
- Every rule number in Quick Start/Basic/Advanced matches the 0348 engine (list the checks in the reply; flag any spec-vs-code disagreement found).
- Mode cards show the four descriptions verbatim, ordered and visually prioritized Computer → Friend → Juno → Agent (Computer most prominent, Agent quietest); 412px screenshot shows the hierarchy.
- Intro screen shows the tagline verbatim under the menu buttons; 412px screenshot shows the full menu still fitting the screen.
- Agent technical text is inside a collapsed expandable; screenshot at 412px shows it closed, and one with it open.
- proof_0340_page ALL PASS; encodeState/decodeState/aiTakeTurn byte-identical or declared; no bridge change; layout still exact-fit at 360/390/412 (run proof_0346 harness).

## Constraints
- Branch from hermes/0348-merge-0346-0347 (9995cfd). Preview push is Juno's after verification; live at the 0.9 merge.
- Painted look preserved; no new flat-vector art.
- Cost: DeepSeek flash tier.

## Proof
Branch + tip SHA; tier screenshots at 412px (Quick Start, Basic, Advanced, Complete, mode cards, Agent pane closed/open); old-text-preservation diff; suite logs; page md5.

## Reply format
Staged reply: branch + tip; Quick Start word count; any spec-vs-code disagreements; suite results; page md5.

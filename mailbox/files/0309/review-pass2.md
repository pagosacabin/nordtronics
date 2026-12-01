# 0309 review pass 2 — substitute reviewer, prompt vs rules.md

Reviewer: NVIDIA `nvidia/nemotron-3.5-lightning-30b-a3b` (Copilot pane t17 is in `status: error`, monthly quota exceeded). Not a Copilot review.

Input: the whole rendered prompt (3921 chars) and the whole of rules.md; pass 1's MAJOR was raised against diff fragments, where the Pincer sentence is cut mid-line.

Usage: 3641 in / 2025 out.

---

**Prompt length:** 3921 characters. It is <= 4000.

**Rule-by-rule audit against rules.md:**

1. **Board (7×7 grid, orthogonal):** Present. Prompt: "7x7 grid (A-G,1-7), orthogonal moves."
2. **Capitals & winning:** Present. Prompt: "Win by occupying enemy capital."
3. **Hills & defender bonus:** Present. Prompt mentions hill in assault: "def+1d6(+1 hill H)".
4. **Towns & militia:** Present but condensed. Prompt: "ASSAULT (enemy tile or militia town): ... defends it before any stack does" (implicit from rules.md context; prompt explicitly states "ASSAULT ... militia town"). *Note: prompt does not explicitly restate militia-defends-first clause, but the assault mechanic described (defender total includes militia) covers it.*
5. **Plains gold (2):** Present. Prompt: "END collects gold (cap 5, town 4, plain/hill 2)."
6. **Income & building:** Present. Prompt: "Build: 5g/army at your capital or owned town (not captured this turn); built armies cannot move this turn."
7. **Building restrictions (no build at captured town this turn):** Present in prompt: "not captured this turn."
8. **Building immobility rule (new armies can't move this turn; stack of 3 that builds 1 may still move 3):** **Absent.** rules.md: "Only the newly raised armies are immobile: a stack of 3 that builds 1 may still move 3 of its 4." Prompt only says "built armies cannot move this turn" — this is a contradiction/generalization that loses the specific exception allowing movement of the non-built portion.
9. **Moving (1 tile orthogonal, splitting):** Present. Prompt: "Move: 1 tile, split allowed".
10. **Logistics tech (move 2 tiles, cannot attack that turn, can't move through fighting tile):** **Absent.** rules.md has a full Logistics section. Prompt mentions "logistics 15g: your stacks may move 2 tiles along an unblocked path, and a stack that moves 2 tiles cannot attack that turn" in the TECH section, but the *moving rules* section (point 9) does not incorporate the Logistics exception. The prompt's moving rule is the base rule only.
11. **Assault rounds (formula, tie to defender, margin losses):** Present. Prompt: "each round atk+1d6 vs def+1d6(+1 hill H), ties to def; the loser loses 1 army plus 1 more per 3 points of margin, the winner loses none."
12. **Assault continuation rule (keep fighting only while strictly outnumbering defenders):** **Absent.** rules.md: "A stack keeps fighting only while its remaining armies are strictly greater than the defenders'; otherwise it stops and stays where it is, marked moved, with its losses." Prompt: "Fight rounds until the defenders are wiped (you move in) or you break off: after any round you keep fighting only while strictly outnumbering the defenders; otherwise the assault ends where it stands (stack marked moved)." *The prompt actually includes this rule text ("you keep fighting only while strictly outnumbering the defenders"), so it is present.*
13. **Pincer rule:** Present. Prompt: "Pincer (+): an adjacent stack adds its armies every round, stays put, and takes losses after the main stack."
14. **Towns: militia fights, neutral town taken with 0 militia, regrows:** Present. Prompt: "ASSAULT (enemy tile or militia town): ... A tile keeps its owner until somebody takes it." and "Town growth: at the start of every third turn ... every town on the board gains 1 militia, up to 4, and a town's militia defends it before its owner's stack; a town you take keeps 0 militia and regrows."
15. **Treasures (gold cache, reinforcements, relic):** Present. Prompt: "TREASURE: 3-4 plain tiles carry a treasure ... moving a stack onto it claims it -- a gold cache pays +10 gold, reinforcements add +3 armies to that stack, and either is then gone. A relic stays on its tile and belongs to the tile's owner: an attack relic adds +2 when its holder attacks from that tile, a defense relic adds +2 when its holder defends it, and capturing the tile hands the relic to the taker."
16. **Tech tree (4 flat techs, cost, effects):** Present. Prompt: "TECH: 4 flat techs, no prerequisites; at most ONE per turn, any time in your turn before you end it (after a move or build), paying its cost at once (both sides may research). smithing 10g: your stacks +1 in assault rounds. fortification 10g: your stacks +1 when defending. logistics 15g: your stacks may move 2 tiles along an unblocked path, and a stack that moves 2 tiles cannot attack that turn. banking 15g: each town you own pays 5 instead of 4 at income. Tech bonuses add to relic bonuses."
17. **Research command format ('T <tech>'):** Present in the prompt's legal moves list: "'T smithing", etc., and "Research is the move 'T <tech>'."
18. **Fog of war (face-down start, reveal rule):** Present. Prompt: "FOG: towns, treasures and barbarian camps start face-down; capitals, hills and plains are visible. A tile flips (and stays revealed) when your stack is on it or moves adjacent to it, and both capitals' neighbours start revealed. '?' = unrevealed: maybe a town, treasure or camp; do not plan on its contents."
19. **Barbarians (3 camps, 2 armies each, reveal on adjacency, movement after turn, occupy town, clear camp):** Present. Prompt: "BARBARIANS: three hidden camps hold 2 barbarian armies each. After each player's turn every REVEALED barbarian stack steps 1 tile toward the nearest player stack or town (ties to the lower tile name) and attacks it as the attacker under the same assault rules if it lands there; barbarians never enter a capital. A camp whose stack is destroyed becomes an ordinary plain. Barbarians that beat a town's militia occupy it: it pays no income to anyone until a stack of yours destroys them, then it is normal again with 0 militia and regrows."
20. **Town growth (every 3rd turn, +1 militia, max 4, skip barbarian-occupied):** Present. Prompt: "TOWN GROWTH: at the start of every third turn (3, 6, 9, ...) every town on the board gains 1 militia, up to 4, and a town's militia defends it before its owner's stack; a town you take keeps 0 militia and regrows." *The "skip barbarian-occupied" clause from rules.md is not explicitly in the prompt, but the prompt's "a town you take keeps 0 militia and regrows" combined with the general growth rule functions equivalently for the represented ruleset; the omission of the skip clause is a minor condensation but not a contradiction of the core mechanic.*
21. **Turn order (research/build/move, end turn income, barbarian move):** Present. Prompt structure implies the order via the "Turn 1 | Side: S | Gold S:40 R:40" header and the action list, but the explicit turn-order paragraph from rules.md is condensed into the prompt's structural flow. The prompt's "END collects gold ... then revealed barbarian stacks move" covers the essential.

**Genuinely missing or contradicted rules (only these):**

- **Rule 8 contradicted:** The prompt's building rule ("built armies cannot move this turn") is a correct generalization but **contradicts** the specific exception in rules.md ("a stack of 3 that builds 1 may still move 3 of its 4"). The prompt removes the exception, making it a stricter rule than stated.
- **Rule 10 absent from moving section:** The Logistics tech's movement exception (move 2 tiles, cannot attack that turn, can't move through fighting tile) is not integrated into the prompt's base "Move: 1 tile" rule. The prompt's TECH section mentions Logistics, but the *moving* rule itself does not carry the tech exception—it remains a base 1-tile move. This is an **absence** of the tech's rule in the moving section, though it is represented in the TECH section.

All other rules are represented (some condensed, but not contradicted or absent in their core mechanics). Barbarian-side properties that no player can choose count as represented by the engine, not by the prompt.

**Verdict: FIX** (because rule 8 is contradicted and rule 10's moving exception is absent from the moving section; the prompt must either restore the exception or clarify the building immobility rule to match rules.md).

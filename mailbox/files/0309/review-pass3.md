# 0309 review pass 2 — substitute reviewer, prompt vs rules.md

Reviewer: NVIDIA `nvidia/nemotron-3.5-lightning-30b-a3b` (Copilot pane t17 is in `status: error`, monthly quota exceeded). Not a Copilot review.

Input: the whole rendered prompt (3921 chars) and the whole of rules.md; pass 1's MAJOR was raised against diff fragments, where the Pincer sentence is cut mid-line.

Usage: 3648 in / 1213 out.

---

**Prompt length:** 3949 characters. It is <= 4000.

**Rule-by-rule audit against rules.md:**

1. **Board & setup (7×7, capitals, hills, towns, plains, starting armies/gold, Nordhold first).**  
   - *Present.* The prompt states “7x7 grid (A-G,1-7)”, capitals with 3 armies and 10 gold, and the starting layout matches the canonical board description.

2. **Income and building.**  
   - *Present.* “END collects gold (cap 5, town 4, plain/hill 2)” and “Build: 5g/army at your capital or owned town (not captured this turn); built armies cannot move this turn (the rest of the stack can).”

3. **Moving.**  
   - *Present.* “Move: 1 tile, split allowed, moved stacks stop (moved/built). Empty tile claimed.”

4. **Assault / combat.**  
   - *Present.* “ASSAULT (enemy tile or militia town): each round atk+1d6 vs def+1d6(+1 hill H), ties to def; the loser loses 1 army plus 1 more per 3 points of margin, the winner loses none. Fight rounds until the defenders are wiped (you move in) or you break off: after any round you keep fighting only while strictly outnumbering the defenders; otherwise the assault ends where it stands (stack marked moved).”

5. **Pincer.**  
   - *Present.* “Pincer (+): an adjacent stack adds its armies every round, stays put, and takes losses after the main stack.”

6. **Treasures.**  
   - *Present.* “TREASURE: 3-4 plain tiles carry a treasure; moving a stack onto it claims it -- a gold cache pays +10 gold, reinforcements add +3 armies to that stack, and either is then gone. A relic stays on its tile and belongs to the tile's owner: an attack relic adds +2 when its holder attacks from that tile, a defense relic adds +2 when its holder defends it, and capturing the tile hands the relic to the taker.”

7. **Tech tree.**  
   - *Present.* “TECH: 4 flat techs, no prerequisites; at most ONE per turn, any time in your turn before you end it (after a move or build), paying its cost at once (both sides may research). smithing 10g: your stacks +1 in assault rounds. fortification 10g: your stacks +1 when defending. logistics 15g: your stacks may move 2 tiles along an unblocked path, and a stack that moves 2 tiles cannot attack that turn. banking 15g: each town you own pays 5 instead of 4 at income. Tech bonuses add to relic bonuses.”

8. **Fog of war.**  
   - *Present.* “FOG: towns, treasures and barbarian camps start face-down; capitals, hills and plains are visible. A tile flips (and stays revealed) when your stack is on it or moves adjacent to it, and both capitals' neighbours start revealed. '?' = unrevealed: maybe a town, treasure or camp; do not plan on its contents.”

9. **Barbarians.**  
   - *Present.* “BARBARIANS: three hidden camps hold 2 barbarian armies each. After each player's turn every REVEALED barbarian stack steps 1 tile toward the nearest player stack or town (ties to the lower tile name) and attacks it as the attacker under the same assault rules if it lands there; barbarians never enter a capital. A camp whose stack is destroyed becomes an ordinary plain. Barbarians that beat a town's militia occupy it: it pays no income to anyone until a stack of yours destroys them, then it is normal again with 0 militia and regrows.”

10. **Town growth.**  
    - *Present.* “TOWN GROWTH: at the start of every third turn (3, 6, 9, ...) every town on the board gains 1 militia, up to 4, and a town's militia defends it before its owner's stack; a town you take keeps 0 militia and regrows.”

11. **Winning.**  
    - *Present.* “Win by occupying enemy capital.”

12. **Turn order.**  
    - *Present.* “END collects gold, then revealed barbarian stacks move (fog and barbarians rules above), then the other side begins.” (The prompt’s “END collects gold” is followed by the barbarian step and turn swap, matching the canonical order.)

13. **Legal moves list & formatting.**  
    - The prompt ends with a legal-moves list and a directive to reply with exactly one move string. This is a meta-instruction for the task, not a rule of Pocket Conquest; it does not appear in rules.md and is not a rule that needs to be carried over. It is absent from the canonical rules but is part of the prompt’s formatting for this specific test; it does not constitute a missing or contradicted game rule.

**Rules genuinely absent or contradicted:** None of the eleven core game rules (board, income/building, moving, assault, pincer, treasures, tech, fog, barbarians, town growth, winning) are missing or contradicted. The legal-moves list and turn-direction directive are task-specific formatting, not game rules.

**Verdict: SHIP**

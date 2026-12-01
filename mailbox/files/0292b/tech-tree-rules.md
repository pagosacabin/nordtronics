# Pocket Conquest v1.1 — Tech tree (task 0292b)

The tech section of `rules.md`. The full v1.1 `rules.md` lands under task 0292c;
this file is the section it contributes, written from the spec text in 0292 and
0292b — no rule beyond the spec.

## Tech tree

Four techs, flat: no prerequisites, no tree depth. At **any point in your own
turn, before you end it** — after moving or building is fine — you may research
**one** tech and pay its cost at once. The effect is immediate. Both sides can
research, including Ember through the bridge. You may not research twice in a
turn, and you may not research on the other side's turn or after the game ends.

*Wording updated by task 0297, which relaxed the original start-of-turn rule.*

| Tech | Cost | Effect |
|---|---|---|
| Smithing | 10 gold | Your stacks get +1 attack in assaults. |
| Fortification | 10 gold | Your stacks get +1 defense. |
| Logistics | 15 gold | Your stacks may move up to 2 tiles in a turn; a stack that moves 2 tiles cannot attack that turn. A stack that moves 1 tile attacks as normal. |
| Banking | 15 gold | Each town you own produces +1 gold at income. |

Tech state is per side and visible: the page shows each side's researched techs
next to a research control.

**Stacking.** A tech bonus adds to a relic bonus on the same tile: an attack
relic (+2) and Smithing (+1) is +3 on that tile. Fortification (+1) and a defense
relic (+2) is +3 when defending that tile.

**Paper play.** A tech tree on paper is a small chart with a token on each tech
you have researched. Every effect is arithmetic on the same numbers the rest of
the game already uses, so nothing about it needs the app.

### Interaction with the movement rule

The engine treats a move as a stack's one action for the turn, so a stack that
moves 1 tile is already spent and cannot assault afterwards; Logistics' "a stack
that moves 2 tiles cannot attack that turn" is the same rule applied to the
longer move, and the engine enforces it by marking the destination stack spent.
A two-tile move may not end on a defended tile (that would be an attack), and its
intermediate tile must not be a fight either — a stack cannot walk through one.

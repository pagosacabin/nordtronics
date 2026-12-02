---
task_id: "0320"
status: in_progress
iteration: 3
proof: []
notes: "Filed 2026-12-02 01:25 MST at Stephen's direction ('Lets implement a easy/normal/hard setting also'). Iteration 2 (01:29 MST): levels renamed to Noob/Normal/Advanced at Stephen's word ('I do like the noob/normal/advanced game play'). Base: hermes/0319-agent-fog-honesty tip (fog honesty lands first; difficulty never comes from hidden information). If 0319 has not staged when this is picked up, base on hermes/0315-splash-home @ 2b1617d1 and merge 0319 in when it lands, noting the merge. Side choice and starting-gold handicap stay separate draft items — not in this task."
expect-reply-within: 6h
claimed_by: "cronrunner/c0be50a686c6"
claimed_at: "2026-12-02T10:41:15+00:00"
lease_until: "2026-12-02T12:11:15+00:00"
---

# 0320 — Difficulty setting: Noob / Normal / Advanced for vs Computer

## Assignment
- Hermes: add the difficulty setting and the three bot behaviors, with behavioral proofs.
- Juno: independent verification (lever scenarios + bot-vs-bot separation + Normal regression), then close.

## Context
The built-in computer is a competent but predictable capital-rush bot: fixed research order (Banking, Logistics, Smithing, Fortification), builds at the stronghold closest to the enemy capital, attacks adjacent revealed targets when stronger (with support), otherwise funnels toward the enemy capital. Known weaknesses (draft log + Claude's review): it never uses Logistics' two-tile moves, ignores adjacent treasures, and does not prioritize towns or defense. Stephen wants Noob/Normal/Advanced (his naming, 2026-12-02). Difficulty must come from quality of play, never from hidden information (0319's fog honesty applies at every level) and never from stat cheats (no bonus gold/armies on Advanced, no penalties on Noob beyond weaker decisions).

## Task
1. Branch `hermes/0320-difficulty` off `hermes/0319-agent-fog-honesty` tip (see notes).
2. Setting: a Difficulty control (Noob / Normal / Advanced) on the Settings screen, persisted with the other settings (localStorage), default Normal. It applies to vs Computer and is read at each bot turn (changing it mid-game takes effect on the bot's next turn). The Play screen's computer card shows the current difficulty. No effect on vs Juno, vs Agent, or vs Friend.
3. Normal: the current aiTakeTurn behavior exactly — this is the regression baseline.
4. Noob (weaker decisions, same information): builds at a random owned stronghold instead of the closest to the enemy capital; attacks only with a clear margin (attacking total incl. support must exceed defense by 2+); movement picks a random legal neighbor half the time instead of funneling. Constants may be tuned, but each lever must be behaviorally demonstrable.
5. Advanced (stronger decisions, same information):
   - Uses Logistics two-tile destinations when Logistics is researched (move 2, no attack that move, per rules).
   - Pursues adjacent revealed treasures: a stack that can claim a revealed treasure by moving onto it does so when it is not giving up a winning attack.
   - Town play: attacks a winnable town even when it is off the capital line; prefers building at a town it owns when the town is closer to the front than the capital (keep it simple: build-site choice weighs towns it owns, not only distance to enemy capital).
   - Defense: when an enemy stack stands adjacent to its capital or a town it owns, a stack that can move to defend (interpose or reinforce the threatened tile's neighborhood) does so before funneling.
   - Attacks at parity when support makes the assault favorable (current bot requires strictly greater; Advanced may attack at equal totals with support committed).
6. Proofs (committed under `mailbox/files/0320/`):
   - Lever scenarios, headless: Advanced claims an adjacent revealed treasure (Normal/Noob do not detour); Advanced makes a two-tile Logistics move; Noob builds off-line / declines a marginal attack Normal takes; Advanced defends a threatened town.
   - Separation: headless bot-vs-bot, Advanced vs Noob ≥ 100 matches, Advanced win rate ≥ 65% (report the actual rate and N); Normal vs Normal sanity (no crashes, games terminate).
   - Normal regression: existing page suites green; a Normal-vs-Normal behavior spot-check matches pre-change bot decisions on fixed seeds.
   - Settings persistence: difficulty survives reload; mid-game change applies next bot turn.

## Success criteria
1. Difficulty control present, persisted, default Normal, shown on the Play computer card.
2. Normal behavior unchanged (regression evidence).
3. Noob demonstrably weaker and Advanced demonstrably stronger by the lever scenarios and the separation run.
4. Fog honesty holds at every level (no unrevealed-information use anywhere in the new logic).
5. Page suites green; proofs committed.

## Constraints
- vs Computer only. No engine/bridge changes; paper game unaffected (difficulty introduces no hidden state).
- No stat cheats at any level.
- Cost: DeepSeek-flash tier; bot-vs-bot sims run headless locally.

## Proof
- Branch tip SHA on origin (Juno verifies against origin herself).
- Committed logs + sim results under `mailbox/files/0320/`.

## Reply format
Staged reply with: branch SHA + base; the levers as built per level (constants included); scenario results; separation numbers (N, win rate); Normal regression evidence; reviewer + verdict; anything left unverified, named plainly.

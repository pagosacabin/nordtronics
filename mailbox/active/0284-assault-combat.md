---
task_id: "0284"
status: in_progress
iteration: 2
proof: []
notes: "Filed 2026-11-28 on Stephen's word ('Build it now'). Combat rules changed the same day (Stephen's call, after a 50-vs-5 grind): assaults with margin-scaled losses. Juno is updating the page in parallel to the same rules; the bridge must match exactly or Juno mode disagrees with itself mid-game."
expect-reply-within: 6h
---

# 0284 — Pocket Conquest bridge: assault combat (margin-scaled losses)

## Context

Stephen changed Pocket Conquest combat on 2026-11-28. The old rule resolved an
attack as a single battle (one roll, loser loses at most 2), so a 50-army stack
needed three turns to grind down 5 defenders. The new rule, in
`~/workspace/games/pocket-conquest/rules.md` (Combat section, changed
2026-11-28), is:

- Attacker total = attacking armies + 1d6 roll.
- Defender total = defending armies + 1d6 roll + 1 if the defender is on a
  hills tile.
- Higher total wins. Tie: defender holds (attacker must beat, not match).
- **Losses scale with margin:** the loser loses 1 army, plus 1 more for every
  3 points of margin (difference between totals). The winner loses nothing.
  So 50 vs 10 wipes the defenders in one round, 20 vs 10 takes 2 or 3 rounds,
  11 vs 10 grinds at about 1 a round.
- **Assault tempo:** an attack on an enemy tile is an assault fought in rounds.
  After each round, if defenders remain, the attacker may keep fighting the
  same tile — a fresh roll each round — until the defenders are wiped out or
  the attacker chooses to stop. The assault is the stack's one action for the
  turn.
- **Pincer:** adjacent friendly stacks may combine into one assault — one roll
  per round, armies summed. The main stack advances on a win; the support
  stack stays put.
- Attacking a neutral town fights its militia the same way. Militia 0: the
  stack moves in.

The bridge (0275 engine + 0279 /games API + 0283 variable board) still
resolves combat the old way. The page is being updated by Juno in parallel to
the same rules. Both sides must implement exactly the rules above.

Service: pocket-conquest-bridge.service, 127.0.0.1:8767, published by Tailscale
Serve at https://home.tail2bff3f.ts.net/pocket-conquest. Deployed copy:
`/home/astroboy/.local/share/pocket-conquest-bridge/app/`.

## Task

1. Work on a new branch hermes/0284-assault-combat in pagosacabin/cabin-play,
   based on hermes/0283-variable-board (the live deployed code). Commit to
   cabin-play (play project — never nordtronics). Push via SSH; gh.py cannot
   write to cabin-play.
2. In the engine (`pocket_conquest.py`, wherever `apply_move` or its helpers
   resolve combat), replace the one-battle-per-attack rule with assaults:
   - Resolve rounds until the defenders reach 0 (attacking stack moves in) or
     the attacker stops.
   - **Stop rule (deterministic, for Juno's moves):** always fight the first
     round; after each round, continue only while the attacker's remaining
     armies are strictly greater than the defenders' remaining armies.
     Otherwise the attacker falls back — its remaining armies stay on the
     starting tile and the stack is marked as having used its action.
   - The assault is the stack's one action for the turn: mark the stack moved
     whether it wins and moves in, falls back, or is destroyed. Wire this
     through `game_state.py` if its moved/built tracking needs it.
   - Pincer: combined assault, one roll per round with armies summed; main
     stack advances on a win, support stays put.
   - Neutral-town militia fights the same way; militia 0 means the stack
     moves in.
3. Update the DeepSeek bridge prompt's rules text (the prompt carries the full
   rules every move) to the new combat model, including the stop rule, so
   Juno's move choices account for assaults: a big stack wipes a small
   garrison in one move, and a losing assault should be broken off, not
   fought to the last army.
4. No contract changes: the move format `M <from> <to> <n>`, the /games
   create/move/poll shape, the statePayload (terrain/name/owner/armies), and
   the page's Juno-mode flow are all unchanged. Assault resolution happens
   inside move application only.
5. Deploy to the laptop service (pocket-conquest-bridge.service) and restart
   it on the new code, confirming the deployed copy matches the new branch
   tip.
6. Copilot peer review, locked lane (this is a backend API parsing network
   input): the reviewer answers the 7-item security checklist (no hardcoded
   secrets, inputs bounds-checked, auth on every endpoint, TLS off-box, least
   privilege, fail-closed errors, pinned deps), pass/fail each. Fix any fail
   before staging. Copilot's monthly quota is exhausted until Nov 30 at 5 PM —
   use a substitute reviewer as 0275/0279/0283 did (Antigravity or NVIDIA
   nemotron; note which model answered), and record that a Copilot locked-lane
   pass over the new commits is owed when the quota resets Nov 30.
7. Prove it end to end, through the Tailscale URL (not just localhost):
   drive an assault that demonstrates margin-scaled losses (a big stack
   wiping a small garrison in one move) and a near-parity assault where the
   engine falls back per the stop rule (attacker stack stays adjacent, marked
   moved, defenders reduced). Use the exact requests the page makes (POST
   /games, POST /games/{id}/move, GET /games/{id}). Drive it through the
   engine directly if a full game is too long — state which you did. Also
   prove the fixed board still works (0279 proof re-run or referenced) and
   the existing endpoints still work (/health, /pocket-conquest-move).

## Success criteria

- A big-stack assault through https://home.tail2bff3f.ts.net/pocket-conquest
  wipes a small garrison in one move (defenders gone, attacker stack moved
  in, attacker losses 0).
- A near-parity assault falls back per the stop rule: attacker stack stays
  adjacent with its remaining armies, marked as moved, defenders reduced by
  the rounds fought.
- Margin-scaled losses verified: loser losses equal 1 + floor(margin/3) in the
  fought rounds.
- The fixed board still works exactly as before; /health returns
  {"ok": true}; POST /pocket-conquest-move returns a legal move.
- The existing game_state selftests pass with 0 failures; the 0279
  proof_games.py re-run shows 0 failures.
- Service persistent: the user unit is active, the deployed copy matches the
  new branch tip, and reboot survival is stated honestly.
- Locked-lane review done (substitute SHIP, or findings fixed; Copilot pass
  owed Nov 30 recorded).
- Code committed to cabin-play on the new branch.

## Constraints

- Cost: DeepSeek flash, thinking disabled, low temp, small max tokens (same as
  0275/0279/0283). Report per-move token counts in the reply. No other model,
  no paid tier.
- Newton pools are empty (Gemini 0%, Claude/GPT 0%, reset Dec 4) — Hermes
  authors the code directly; declare the deviation in the reply, same as
  0279/0283.
- The DeepSeek key never leaves `~/.hermes/` and never appears in code, the
  task file, or the staged reply.
- Implement exactly the combat rules in this spec, which match rules.md as
  updated 2026-11-28. Do not invent additional rules changes.
- Do not change the page (nordtronics.io/pocket-conquest/ or the artifact).
  Do not change the Tailscale Serve path (/pocket-conquest) or the port (8767).
- Never break the page: on any failure the endpoint errors out and the
  built-in computer takes over.
- Do not reboot the laptop — 0262/0264 own the reboot.
- The Serve path carries no OAuth (the page cannot log in). Tailnet only is
  fine — Stephen's phone is on the tailnet.

## Proof

- Curl transcript through the Tailscale URL: the assault proofs (big-stack
  wipe + near-parity fallback), the fixed-board re-check, /health and
  /pocket-conquest-move still working.
- Cabin-play branch/commit + locked-lane verdict (substitute; Copilot pass
  owed Nov 30 recorded).
- Service status (systemctl --user status pocket-conquest-bridge) showing
  active, and the deployed copy matching the branch tip.
- Selftest and proof_games.py outputs, per-move token counts.

## Reply format

Short report: what changed in the engine and the prompt (files), the curl
proof (assault cases + fixed board + existing endpoints), the review verdict,
the service status, per-move token counts, and the reboot-survival statement.

## Assignment

Hermes authors the code directly (Newton pools empty until Dec 4) and owns
service verification on the laptop (Serve is already published; the bridge
must be running and answering) and stages the reply. Substitute reviewer
reviews now; Copilot locked-lane pass is owed when quota resets Nov 30. Juno
verifies independently, and deploys the updated page only after this task is
verified and closed, so the two sides of Juno mode never disagree mid-game.

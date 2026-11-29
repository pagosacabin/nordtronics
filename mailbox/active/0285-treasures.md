---
task_id: "0285"
status: in_progress
iteration: 2
proof: []
notes: "Filed 2026-11-28 on Stephen's word ('Build treasures'). Depends on 0284: builds on the assault-combat engine. The page is being updated in parallel by Juno to the same rules; the bridge must match exactly or Juno mode disagrees with itself mid-game."
expect-reply-within: 6h
---

# 0285 — Pocket Conquest bridge: treasure tiles (gold, reinforcements, relics)

## Context

Stephen added treasures to Pocket Conquest on 2026-11-28. The rules are in
`~/workspace/games/pocket-conquest/rules.md` (Treasures section, decided
2026-11-28):

- A few tiles per board (2 or 3) hold a treasure, placed on random plains
  tiles — never on a capital, town, or hills tile. Treasure tiles are marked
  on the board.
- Each treasure is one of three kinds, random per tile: a **gold cache**
  (+10 gold when claimed), **reinforcements** (+3 armies joining the claiming
  stack), or a **relic**.
- **Relics:** each relic is randomly attack or defense. It grants **+2** to
  its holder's stacks fighting on that tile — an attack relic adds +2 to your
  attack rolls from the tile, a defense relic adds +2 to your defense rolls
  on the tile. The bonus lasts only while you hold the tile; lose the tile,
  lose the bonus. Relics are placed remotely: at least **2 spaces (Manhattan
  distance)** from any capital or town.
- Gold and reinforcements pay out once when a stack first moves onto the
  tile; the treasure is then gone and the tile is an ordinary owned plain. A
  relic stays on its tile and changes hands with it.

The bridge (0275 engine + 0279 /games API + 0283 variable board + 0284
assault combat) knows nothing about treasures. The page is being updated by
Juno in parallel to the same rules. Both sides must implement exactly the
rules above.

Payload contract (the page sends this; the bridge must accept it): each tile
may carry `treasure: {"kind": "gold"|"armies"|"relic", "bonus":
"attack"|"defense"|null}`. Gold and reinforcements remove the field once
claimed; a relic keeps it, and the tile's owner is the holder.

Service: pocket-conquest-bridge.service, 127.0.0.1:8767, published by Tailscale
Serve at https://home.tail2bff3f.ts.net/pocket-conquest. Deployed copy:
`/home/astroboy/.local/share/pocket-conquest-bridge/app/`.

## Task

1. This task builds on 0284's assault-combat engine. Work on a new branch
   hermes/0285-treasures in pagosacabin/cabin-play, based on
   hermes/0284-assault-combat once it exists. If 0284 is not yet staged when
   you pick this up, complete 0284 first, then this one on its branch. Commit
   to cabin-play (play project — never nordtronics). Push via SSH; gh.py
   cannot write to cabin-play.
2. In the engine (`pocket_conquest.py`, `game_state.py` adapter), accept
   treasure tiles from the page payload and carry them through the position:
   - When a stack moves onto an unclaimed gold tile, add +10 gold to that
     side and remove the treasure from the tile. When a stack moves onto an
     unclaimed armies tile, add +3 armies to the arriving stack and remove
     the treasure from the tile. The tile becomes an ordinary owned plain.
   - A relic stays on its tile. In combat resolution (0284's assault rounds),
     add +2 to the attacker's total when the attacking stack stands on an
     attack-relic tile it owns, and +2 to the defender's total when the
     defending stack stands on a defense-relic tile it owns. The holder is
     the tile's owner; capturing the tile transfers the relic.
   - Do not hardcode treasure locations. The page generates placement (2 or
     3 treasure tiles, plains only, relics at least 2 spaces from any capital
     or town); the bridge accepts what the page sends.
3. Update the DeepSeek bridge prompt's rules text (the prompt carries the
   full rules every move) to include treasures, so Juno's move choices value
   them: go claim them, defend a held relic, and account for the +2 in
   assault odds.
4. No contract changes beyond the tile `treasure` field: the move format
   `M <from> <to> <n>`, the /games create/move/poll shape, and the page's
   Juno-mode flow are all unchanged. Treasure resolution happens inside move
   application only.
5. Deploy to the laptop service (pocket-conquest-bridge.service) and restart
   it on the new code, confirming the deployed copy matches the new branch
   tip.
6. Copilot peer review, locked lane (this is a backend API parsing network
   input): the reviewer answers the 7-item security checklist (no hardcoded
   secrets, inputs bounds-checked, auth on every endpoint, TLS off-box, least
   privilege, fail-closed errors, pinned deps), pass/fail each. Fix any fail
   before staging. Copilot's monthly quota is exhausted until Nov 30 at 5 PM —
   use a substitute reviewer as 0275/0279/0283/0284 did (Antigravity or NVIDIA
   nemotron; note which model answered), and record that a Copilot locked-lane
   pass over the new commits is owed when the quota resets Nov 30.
7. Prove it end to end, through the Tailscale URL (not just localhost):
   drive a gold claim (+10 gold shows in the poll), a reinforcements claim
   (+3 armies on the claiming stack), and a relic combat round (attacker or
   defender total carries the +2, and the relic changes hands when the tile
   is captured). Use the exact requests the page makes (POST /games, POST
   /games/{id}/move, GET /games/{id}). Drive it through the engine directly
   if a full game is too long — state which you did. Also prove the fixed
   board still works (0279 proof re-run or referenced) and the existing
   endpoints still work (/health, /pocket-conquest-move).

## Success criteria

- A gold claim through https://home.tail2bff3f.ts.net/pocket-conquest adds
  exactly +10 gold and the treasure is gone from the tile.
- A reinforcements claim adds exactly +3 armies to the claiming stack and
  the treasure is gone.
- A relic combat round carries the +2 in the winning/losing totals, and
  capturing the relic tile transfers the relic to the new owner (the next
  combat on that tile shows the new holder's +2).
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
  0275/0279/0283/0284). Report per-move token counts in the reply. No other
  model, no paid tier.
- Newton pools are empty (Gemini 0%, Claude/GPT 0%, reset Dec 4) — Hermes
  authors the code directly; declare the deviation in the reply, same as
  0279/0283/0284.
- The DeepSeek key never leaves `~/.hermes/` and never appears in code, the
  task file, or the staged reply.
- Implement exactly the treasure rules in this spec, which match rules.md as
  updated 2026-11-28. Do not invent additional rules changes.
- Do not change the page (nordtronics.io/pocket-conquest/ or the artifact).
  Do not change the Tailscale Serve path (/pocket-conquest) or the port (8767).
- Never break the page: on any failure the endpoint errors out and the
  built-in computer takes over.
- Do not reboot the laptop — 0262/0264 own the reboot.
- The Serve path carries no OAuth (the page cannot log in). Tailnet only is
  fine — Stephen's phone is on the tailnet.

## Proof

- Curl transcript through the Tailscale URL: the treasure proofs (gold claim,
  reinforcements claim, relic combat + transfer), the fixed-board re-check,
  /health and /pocket-conquest-move still working.
- Cabin-play branch/commit + locked-lane verdict (substitute; Copilot pass
  owed Nov 30 recorded).
- Service status (systemctl --user status pocket-conquest-bridge) showing
  active, and the deployed copy matching the branch tip.
- Selftest and proof_games.py outputs, per-move token counts.

## Reply format

Short report: what changed in the engine and the prompt (files), the curl
proof (treasure cases + fixed board + existing endpoints), the review verdict,
the service status, per-move token counts, and the reboot-survival statement.

## Assignment

Hermes authors the code directly (Newton pools empty until Dec 4) and owns
service verification on the laptop (Serve is already published; the bridge
must be running and answering) and stages the reply. Substitute reviewer
reviews now; Copilot locked-lane pass is owed when quota resets Nov 30. Juno
verifies independently, and deploys the updated page only after this task and
0284 are both verified and closed, so the two sides of Juno mode never
disagree mid-game.

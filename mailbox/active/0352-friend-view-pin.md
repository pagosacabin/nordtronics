---
task_id: "0352"
status: in_progress
iteration: 2
proof: []
notes: "Fog-leak bug found by Stephen in friend play 2026-12-03 ~10:00 MST (screenshot on file). Playtest-critical: the Bethany playtest runs tonight (Thu Dec 3) in friend mode. Root cause identified by Juno before filing (see Context) — verify, don't re-derive."
expect-reply-within: 6h
claimed_by: "cronrunner/c0be50a686c6"
claimed_at: "2026-12-03T17:15:57+00:00"
lease_until: "2026-12-03T18:45:57+00:00"
---

# 0352 — Friend mode fog leak: board flips to opponent's view after End turn

## Assignment

- **Hermes:** implement the fix, run harnesses + new fog-view cases, stage proof.
- **Copilot:** peer review (GitHub-bound work; the bridge is untouched, but the page change is GitHub-bound).
- **Juno:** independent verification — reproduce the leak on the 0350 page, prove it closed on the fix, check online mode too.

## Context

Stephen found this playing friend-vs-friend (share-code flow) on the preview, Dec 3
~10:00 MST: after pressing End turn, the page shows **the opponent's board** — their fog
view, their revealed tiles, their capital. He can't act on it (controls are locked), but
he can *see* it. His words: "you always see just your view of the world, not your
opponent's view." There is no pass-and-play in Pocket Conquest (Stephen, Dec 3) — each
player is on their own phone, so the local view must never flip.

**Root cause (Juno, verified in the 0350 page source):**

```js
function humanSide() { return ui.mode === "friend" ? S.turn : "nord"; }  // line 1108
```

In friend mode the rendered view follows `S.turn` — a pass-and-play leftover. Everything
visual routes through `humanSide()`: fog rendering (`isRevealed(humanSide(), id)`, line
1662), the tech bar and panels (`var side = humanSide()`, line 1579). After End turn,
`S.turn` is the opponent, so the whole board re-renders as the opponent's view.

Input gating is already correct (`isHumanTurn()`, line 1113, checks `ui.online.side` and
`ui.locked`) — this is a *rendering* leak only. It affects **both** friend flows:

- **Code mode:** after End turn, you see the opponent's fog view while the "Your turn is
  done — send the code" field orders show. (Stephen's screenshot.)
- **Online mode:** `ui.online.side` already records your side, but `humanSide()` ignores
  it — after you submit a move, `S.turn` flips and the waiting board renders the
  opponent's view. Same leak; fix both.

Base: branch `hermes/0350-tiered-rulebook` @ `98c02eabcb19f4abba21c5f283ac8eb35a1fb272`
(the preview serves this page; 0351 is docs-only and may land in either order — if 0351
has landed when you pick this up, base on its tip instead and say so). New branch:
`hermes/0352-friend-view-pin`.

## Task

Pin the friend-mode rendered view to the local player's side:

1. **`humanSide()` in friend mode returns the local side, never `S.turn`:**
   - Online (`ui.online` set): return `ui.online.side`.
   - Code mode: return a pinned `ui.localSide`.
2. **Establish `ui.localSide` in code mode:**
   - When a friend game is created locally: the creator's side (the side to move first,
     unless the UI offers a side choice — if it does, the chosen side).
   - When a share code is loaded: `S.turn` after decode (the side about to move is you).
   - Persist it with the saved game so a page reload mid-game keeps your view. Legacy
     saves without it fall back to `S.turn` (today's behavior) until the next code load.
   - Ending your turn must NOT change `ui.localSide`.
3. **Endgame text stays correct:** the winner banner logic (lines ~1495, ~1853) keys off
   mode, not `humanSide()` — verify both code and online endgames name the winner
   correctly from the local player's seat, and that the final board renders from the
   local view.
4. **No other modes change:** computer/juno/agent keep `humanSide() === "nord"`.

## Success criteria

- Code mode: after End turn, the board, fog, tech bar, and panels render the **local
  side's** view (the side that just moved); the opponent's unrevealed tiles stay `?` and
  their capital stays hidden unless the local side has revealed it.
- Code mode: loading the opponent's returned code flips the view to the new side to move
  (that side is now local), and play proceeds normally.
- Online mode: after submitting a move, the waiting board keeps rendering
  `ui.online.side`'s view.
- Reload mid-game (code mode) restores the same local view.
- Computer/juno/agent rendering unchanged. `proof_0340_page.py` ALL PASS,
  `proof_0346_layout.py` 0 FAIL.

## Constraints

- Page-only change; bridge untouched. No engine/rules changes — `isRevealed`, `view_for`,
  and move legality are correct as-is; only the choice of *whose* view renders changes.
- Do not add a pass-and-play toggle. Stephen's call: one view per device, always your own.
- Cost: DeepSeek Flash is fine.

## Proof

- Branch `hermes/0352-friend-view-pin` with tip SHA.
- Headless cases (extend the existing proof style): (1) code mode end-turn keeps local
  fog set — assert rendered revealed-set equals the mover's, and the foe capital tile is
  not rendered revealed; (2) code load flips view to the side to move; (3) online
  post-move render stays on `ui.online.side`; (4) computer mode render unchanged.
- 412px screenshot: code-mode board right after End turn, "Your turn is done" field
  orders visible, board showing the mover's own view.
- Both harness logs.

## Reply format

Standard staged reply: front-matter with branch/SHA/files, notes naming the fix and the
base used (0350 tip or 0351 tip), proof pointers to the evidence files.

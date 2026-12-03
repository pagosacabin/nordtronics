---
task_id: "0347"
status: in_progress
iteration: 2
proof: []
notes: "Filed 2026-12-03 ~04:30 MST by Juno from Stephen's report: 4 started games, same capital spot (G2) every time. Amended ~04:35 after Stephen clarified he means plain local new games, not online: the MENU 'New Game' button (introPlayBtn) only navigates to opponent select, and pickMode() re-deals only when S.winner — so MENU -> New Game -> opponent card reuses the on-screen board indefinitely. Juno reproduced headlessly: randomLayout is healthy (19 distinct Nord capitals in 40 deals); repeated starts adopt the boot board; only the in-game two-tap New game button (resetGame) re-deals. Stephen's expectation: New Game = a new random spot."
expect-reply-within: 6h
claimed_by: "cronrunner/c0be50a686c6"
claimed_at: "2026-12-03T11:39:47+00:00"
lease_until: "2026-12-03T13:09:47+00:00"
---

# 0347 — Fresh random board on Start (stop reusing the on-screen layout)

## Assignment
- Hermes: page-only change + proof, stage.
- Copilot: open-lane review.
- Juno: verify (headless: repeated starts deal distinct layouts; in-progress board still adopted; finished board still resets), push to preview, report.

## Context
newState() with no layout calls randomLayout(V11_SHAPE) — capitals in the top/bottom bands, sides shuffled, towns shuffled; Juno measured 19 distinct Nord capitals across 40 deals, so the dealer is fine. The bug is in the start paths. The reported flow is local: MENU "New Game" (introPlayBtn) navigates to the play/opponent screen without dealing, and pickMode() — the opponent-card handler, whose own 0314 comment calls the cards "a start-a-game control" — re-deals only `if (S && S.winner)`. So MENU -> New Game -> opponent reuses the on-screen board forever until a game finishes. onlineStart and the vs Juno start use the same adopt-unless-finished pattern. Adoption is only meaningful for a genuinely in-progress game; for an untouched board it just looks like the game forgot how to randomize. The in-game New game button (two-tap confirm -> resetGame) already re-deals and stays as the explicit throw-away control.

## Task
1. Add a boardTouched() check: true if any move/build/research/end-turn has happened on the current board (ply > 1, or any tile spent/immobile > 0, or gold != 10/10, or any tech owned, or winner set — implement it robustly, e.g. a touched flag set by the action paths, or a state inspection; declare which).
2. Start paths — pickMode (opponent cards, the reported case), onlineStart, and the vs Juno start: if the board is untouched OR finished, deal a fresh random board (newState()) before starting; if genuinely in progress, keep today's adoption/continuation behavior (a mid-game opponent switch keeps the game). Do NOT deal on the introPlayBtn navigation tap itself — backing out of opponent select must not destroy a game.
3. The New game button behavior is unchanged (always fresh).

## Success criteria
- Headless: MENU New Game -> pickMode three times from an untouched board deals three independently-random layouts (assert the dealer ran each time / layouts not all identical under seed); same for three consecutive online starts.
- Headless: an in-progress board (a move played) is adopted unchanged by online start (payload layout == board layout).
- Headless: a finished board (winner set) still resets to a fresh deal on start.
- proof_0340_page ALL PASS; encodeState/decodeState byte-identical or declared; no bridge change.

## Constraints
- Branch from hermes/0345-bridge-prefill (130c6e2) — or from 0346's tip if it lands first; declare the base. Preview push is Juno's; live at the 0.9 merge.
- Cost: DeepSeek flash tier.

## Proof
Branch + tip SHA; headless case log (three starts, in-progress adopt, finished reset); proof log; page md5.

## Reply format
Staged reply: branch + tip; how touched is detected; case results; page md5.

---
task_id: "0347"
status: filed
iteration: 1
proof: []
notes: "Filed 2026-12-03 ~04:30 MST by Juno from Stephen's report: 4 started games, same capital spot (G2) every time. Juno reproduced headlessly: randomLayout is healthy (19 distinct Nord capitals in 40 deals), but onlineStart (and the vs Juno / vs Computer starts) adopt the current on-screen board unless S.winner — so repeated starts from one sitting reuse one layout. Only resetGame (New game button) re-deals. Stephen's expectation: a new start = a new random spot."
expect-reply-within: 6h
---

# 0347 — Fresh random board on Start (stop reusing the on-screen layout)

## Assignment
- Hermes: page-only change + proof, stage.
- Copilot: open-lane review.
- Juno: verify (headless: repeated starts deal distinct layouts; in-progress board still adopted; finished board still resets), push to preview, report.

## Context
newState() with no layout calls randomLayout(V11_SHAPE) — capitals in the top/bottom bands, sides shuffled, towns shuffled; Juno measured 19 distinct Nord capitals across 40 deals, so the dealer is fine. The bug is in the start paths: onlineStart does `if (S && S.winner) resetGame();` then posts statePayload of the CURRENT board; vs Juno start (line ~2742) and vs Computer start (line ~3578) use the same adopt-unless-finished pattern. Starting four online games from one sitting therefore creates four matches on one layout — Stephen saw G2 four times. Adoption is only meaningful for a genuinely in-progress local game; for an untouched board it just looks like the game forgot how to randomize.

## Task
1. Add a boardTouched() check: true if any move/build/research/end-turn has happened on the current board (ply > 1, or any tile spent/immobile > 0, or gold != 10/10, or any tech owned, or winner set — implement it robustly, e.g. a touched flag set by the action paths, or a state inspection; declare which).
2. Start paths (online, vs Juno, vs Computer): if the board is untouched OR finished, deal a fresh random board (newState()) before starting; if genuinely in progress, keep today's adoption/continuation behavior.
3. The New game button behavior is unchanged (always fresh).

## Success criteria
- Headless: three consecutive online starts from an untouched board produce three matches whose layouts are independently dealt (capitals/towns from randomLayout each time; assert the create payloads' layouts are not all identical — with a seeded run, assert each start called the dealer).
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

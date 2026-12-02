---
task_id: "0314"
status: in_progress
iteration: 2
proof: []
notes: "Filed 2026-12-01 from Stephen's playtest: after winning, starting again showed all treasures and towns exposed 'right off the bat'. Juno reproduced the fog paths headlessly (node, page JS from ad7ecefc) and against the live preview bridge: fresh newState, save/load roundtrip, computer turn, adoptState, and a full Juno-mode create+move roundtrip ALL keep fog correct (rings only; bridge reply fog.nord identical to the page's). The exposure path is re-entry after a finished game: pickMode (Play-screen opponent cards), junoStart, and Resume/Continue never reset S, so 'starting' again lands on the finished board — fully revealed because Stephen had conquered 48 tiles. Base: hermes/0310-painted-art @ ad7ecefc. 0312/0313/0315 fork from the same tip; integrate by merge."
expect-reply-within: 6h
claimed_by: "cronrunner/c0be50a686c6"
claimed_at: "2026-12-02T04:45:21+00:00"
lease_until: "2026-12-02T06:15:21+00:00"
---

# 0314 — Starting again after a finished game must start a fresh, fogged board

## Assignment
- Hermes: make every "start again" entry point begin a fresh game when the current one is finished; prove fog is intact on the new board.
- Newton: code support if Hermes routes it via Herdr.
- Copilot: peer review. If quota blocks again, NVIDIA nemotron substitute as on 0298–0310 — say which ran.
- Juno: independent verification (branch SHA, proof logs, a scripted finish→restart check), then refresh the preview.

## Context
Stephen won his playtest game (turn 26, 48 tiles), then started again and found every treasure and town exposed immediately. Juno traced it: the fog machinery itself is sound (fresh games, save/load, computer turns, and the Juno bridge roundtrip all preserve fog — verified by running the page JS headlessly and by a live create+move against the preview bridge, fog.nord byte-identical both ways). The defect is game-flow: after a game finishes (`S.winner` set), the entry points that promise a new game never reset state —

- Play-screen opponent cards (`pickMode`): sets mode, navigates to the board — the finished board, fully revealed from the conquest.
- Juno start (`junoStart`/`junoStartBtn`): creates the bridge game from the finished state and lands on it.
- Continue/Resume (`resumeSavedGame`, `syncChrome`): the save written at game end resurrects the finished board as if playable; Continue shows whenever any save exists, finished or not. A reload landing on #/game likewise resumes the finished save.

The in-game "New game" button (`resetGame`) is the only path that starts fresh today.

## Task
1. **Branch** `hermes/0314-fresh-start-after-finish` off `hermes/0310-painted-art` @ ad7ecefc.
2. **Opponent-card pick with a finished game starts fresh**: in `pickMode` (or the card handler), if `S.winner` is set, `resetGame()` before entering the board. Mid-game opponent switching (no winner) keeps the current board exactly as today.
3. **Juno start with a finished game starts fresh**: `junoStart` resets first when `S.winner` is set, so the bridge game is created from the fresh state (fog rings only).
4. **Finished saves do not resurrect**: when a game finishes, clear the saved game (the fall overlay and "View the field" keep working on the live board; only persistence ends). `hasSavedGame`/Continue/Resume and the #/game reload-resume then naturally treat a finished game as no save. If clearing at finish conflicts with any existing flow, the alternative is: treat a save whose decoded state has a winner as no save everywhere it is consulted — state which was chosen.
5. **Proofs** (committed under `mailbox/files/0314/`): scripted checks that (a) finish a game, pick an opponent card, and the new board has fog.nord = capital rings with 0 treasures/towns/camps visible; (b) finish, start Juno mode, the created bridge game's fog is rings-only; (c) finish, reload on #/game — lands on title, no Continue offered; (d) mid-game opponent switch still keeps the board (no reset when no winner); (e) the three page suites stay green (verify_taps, verify_moved, verify_personality).

## Success criteria
1. After a finished game, every start path (opponent card, Juno start, Continue/Resume, reload) begins or offers only a fresh game — never the finished board.
2. The fresh board's fog is rings-only: 0 treasures, towns, or camps visible to Nordhold at turn 1 (proof log shows counts).
3. Mid-game opponent switching is unchanged (board preserved when no winner).
4. The finished board remains viewable in-session (fall overlay → View the field) after the fix.
5. Page suites green; proof staged with branch SHA + logs + reviewer verdict (reviewer named).

## Constraints
- Game-flow only: no fog-mechanics, rules, engine, bridge, or art changes (0312 owns movement semantics; do not touch it).
- A finished game the player is still looking at must not vanish under them — clearing persistence must not clear the live board.
- Cost: DeepSeek-flash tier; no premium-model spend.

## Proof
- Branch `hermes/0314-fresh-start-after-finish` tip SHA on origin (Juno verifies against origin herself).
- Committed logs under `mailbox/files/0314/`.
- Peer-review verdict in the staged reply (reviewer named).

## Reply format
Staged reply with: branch SHA + base; which finished-save approach was chosen (clear at finish vs treat-as-no-save) and why; per-criterion results with counts; reviewer + verdict; anything left unverified, named plainly.

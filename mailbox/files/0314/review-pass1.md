**Findings**  
Every change in the diff is a targeted flow adjustment that satisfies the stated criteria:

- `saveGame()` now refuses to persist a finished game and removes the stored save; the live board, fall overlay and “View the field” remain untouched (they read `S`, not the save).  
- `hasSavedGame()` returns `false` for any decoded save that carries a `winner`, so resumed paths treat a finished game as no save.  
- `resumeSavedGame()` clears the save and does not replace `S` when the stored state has a `winner`.  
- `pickMode()` calls `resetGame()` when the current state has a `winner`, forcing a fresh board; mid‑game switches (no `winner`) keep the board as‑is.  
- `junoStart()` calls `resetGame()` first when `S.winner` is set, so a new Juno game starts from a fresh state.  
- `resetGame()` clears the fall‑overlay timer/key and hides the overlay, preventing a finished banner from outliving the new game.  
- `syncChrome()` stops offering **Continue**/Resume when the live game has ended (`S.winner`), while still showing them for valid mid‑game saves.  
- `bootScreens()` routes a `#/game` deep link with no resumable save to the title (`#/intro`) instead of opening an unintended fresh board.  
- `verify_personality.py` adapts the test to the new deep‑link behaviour: it enters the board via `pickMode('computer')` before measuring, ensuring the board screen (not the title) is evaluated.  

All proof‑log entries report **PASS**, including the 20 scripted finish→restart checks across four consecutive runs, the fresh‑board fog being rings‑only, mid‑game opponent switching unchanged, and the finished board remaining viewable via fall overlay → **View the field**. No selector or line introduces a violation of the criteria; the constraints (game‑flow only, no fog/mechanics/engine/bridge/art changes, finished board must not vanish while in‑session) are fully respected.

**Verdict: SHIP**

---
model: nvidia/nemotron-3.5-lightning-30b-a3b usage: {'prompt_tokens': 3540, 'completion_tokens': 12194, 'total_tokens': 15734, 'prompt_tokens_details': {'cached_tokens': 2112}, 'completion_tokens_details': {'reasoning_tokens': 11717}}

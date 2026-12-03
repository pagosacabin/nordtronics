---
task_id: "0347"
status: verified
iteration: 2
proof:
  branch: hermes/0347-fresh-board
  sha: 22446cb5c16c8c30015cd2471aec9f2b82432c2c
  run: >-
    none — cabin-play has no CI at all, enumerated rather than assumed:
    `git ls-tree -r --name-only HEAD | grep -c '^.github/workflows'` = 0,
    `gh workflow list -R pagosacabin/cabin-play` = empty,
    `gh run list --branch hermes/0347-fresh-board -R pagosacabin/cabin-play` = empty.
    The acceptance evidence is the page's own proof suites, run below.
  files:
    - pocket-conquest-page/index.html
    - pocket-conquest-page/proof_0347_fresh_deal.py   (new harness, drives the page's own start paths)
  base: "130c6e2 = hermes/0345-bridge-prefill tip (0346 has not landed on main yet, so this branches from the same base and is independent of it)"
  page_md5: "0a7015a740b54195939cf5338c18a90e  pocket-conquest-page/index.html"
  headless_cases:
    before: ../files/0347/proof_0347_before.log   (18 checks, 7 FAIL — the reported symptom)
    after:  ../files/0347/proof_0347_after.log    (18 checks, 0 FAIL)
    json:   [../files/0347/proof_0347_before.json, ../files/0347/proof_0347_after.json]
  regressions:
    - ../files/0347/proof_0340_run1.log   30 PASS, 0 FAIL, step G winner=nord  plies=20
    - ../files/0347/proof_0340_run2.log   30 PASS, 0 FAIL, step G winner=ember plies=17
  codes: "encodeState, decodeState, aiTakeTurn, randomLayout, newState, statePayload byte-identical to 130c6e2 (sha256 of each function body); pickMode is the only changed function, plus the new boardTouched"
  bridge_unchanged: "server.py 8ee4a74c30802257082995c0042dd26d, game_state.py d6263968026596241f9af0f789d1ae21"
notes: |
  Fixed on `hermes/0347-fresh-board` @ 22446cb. Page-only; no bridge change.

  ROOT CAUSE, confirmed against the code and reproduced headless: `pickMode()` (the
  opponent cards — the reported flow MENU "New Game" -> card) called `resetGame()`
  only `if (S && S.winner)`. Boot creates a complete but untouched deal, so every
  start before the first finished game adopted the boot board — same capitals for
  ever, exactly as Stephen saw (4 starts, G2 each time). `onlineStart()` and
  `junoStart()` had the same `if (S && S.winner)` guard.

  TOUCHED DETECTION — state inspection, not a flag: `boardTouched()` is true when
  winner is set, ply > 1, either side owns a tech, gold is not 10/10, or any tile has
  spent/immobile > 0. Declared because the task allowed either; inspection is also
  right for a board restored from a save or share code, and it cannot drift when a new
  action path is added without remembering to set a flag. A boot board measures
  false (ply 1, 10/10, no techs, nothing spent), a real move + End turn measures true.

  START PATHS: `pickMode`, `onlineStart` and `junoStart` now re-deal when
  `S.winner || !boardTouched()` and adopt the board only when a game is genuinely in
  progress. The intro New Game button still only navigates (backing out of the
  opponent screen destroys nothing), and the in-game New game button (two-tap ->
  `resetGame`) is unchanged and always deals.

  HEADLESS CASES (`proof_0347_fresh_deal.py`, the page's own code in Chromium):
    A  boot board: ply 1, 10/10 gold, no techs -> boardTouched() false
    B  MENU New Game tap alone: deals 0 -> 0, capitals unchanged
    C  MENU New Game -> opponent card, three times from untouched boards:
       deals +1 each time; capitals E2/A6, G2/F6, A1/E6 (not all identical);
       each start landed on a fresh untouched board
    D  three consecutive online starts: deals +1 each; POSTed capitals
        D2/A7, G7/A1, G6/G1 (not all identical)
    E  a real move + End turn (ply 2, gold 17/10, spent 1) -> onlineStart does not
       deal and POSTs a state byte-equal to the board's own statePayload('nord')
    F  a finished board (winner set) -> opponent-card start deals fresh, winner null
    G  the in-game New game button still deals
    H  no page errors
  Before/after discriminates: the same 18 checks on the base page give 7 FAIL —
  three untouched opponent-card starts all reuse one board (E7/C1, deals 0) and three
  online starts POST the same E7/C1 layout.

  REGRESSION: `proof_0340_page.py` (friend sessions, create/join/turns/refusals/
  restart/play-to-a-capital) 30 PASS / 0 FAIL twice, step G finishing both times.
  encodeState/decodeState/aiTakeTurn/randomLayout/newState/statePayload are
  byte-identical to the base, so codes and the payload shape did not move.

  NOT DECLARED AS A FIX: the boot still creates one throw-away board at load
  (`S = newState()` at the bottom of the script). It is now always discarded by the
  first start from an untouched board, so it costs one deal and no visible board; I
  left it alone rather than change boot semantics this task did not ask for.

  No ntfy receipt: no compiled artifact and no build workflow in this repo (see
  proof.run). The preview push is Juno's; the deployed preview tree and the live
  bridge were not touched — the proof bridge was a scratch instance on
  127.0.0.1:8771 with a scratch state file, and the /friends POSTs in the 0347 cases
  were answered by a Playwright route stub, no network.

  COST NOTE: the harness exposes no per-call usage objects to this tick, so token and
  cost fields are `unknown` rather than estimated. Model: deepseek-flash, off-peak.
cost:
  model: deepseek-flash
  api_calls: unknown
  input_tokens: unknown
  input_cache_hit_tokens: unknown
  input_cache_miss_tokens: unknown
  output_tokens: unknown
  total_tokens: unknown
  search_requests: 0
  rate_window: off-peak
  rates_used: unknown
  cost_usd: unknown
expect-reply-within: 6h
claimed_by: "cronrunner/c0be50a686c6"
claimed_at: "2026-12-03T11:39:47+00:00"
lease_until: "2026-12-03T13:09:47+00:00"
---

# 0347 — Fresh random board on Start (stop reusing the on-screen layout)

## Result: fixed on `hermes/0347-fresh-board` @ `22446cb5c16c8c30015cd2471aec9f2b82432c2c`

Page-only. `index.html` md5 **`0a7015a740b54195939cf5338c18a90e`** (base 130c6e2 =
`e92b32ed358b7bb6a89da763da09a48c`); 31 added / 3 removed lines.

## Root cause

`pickMode()` — the opponent cards, i.e. the reported MENU "New Game" -> card flow —
re-dealt only `if (S && S.winner)`. The boot board is a complete but untouched deal,
so before the first finished game every start adopted it: the same capital spot, over
and over. `onlineStart()` and `junoStart()` carried the identical `if (S && S.winner)`
guard, which is why all three start paths looked frozen.

## Touched, by inspection

`boardTouched()` returns true when: a winner is set; `ply > 1`; either side owns a
tech; gold is not 10/10; or any tile has `spent`/`immobile` above 0. I chose state
inspection over a flag (the task allowed either) because it is also correct for a
board restored from a save or a share code, and it cannot be forgotten by a future
action path. Measured: a boot board is `false` (ply 1, 10/10, no techs, nothing
spent); a real move + End turn is `true` (ply 2, gold 17/10, spent 1).

## Behaviour now

- **`pickMode`** (opponent cards): untouched or finished -> `resetGame()` (fresh deal);
  genuinely in progress -> adopted, as before.
- **`onlineStart`** and **`junoStart`**: same rule; an in-progress board is still what
  gets POSTed.
- **The intro New Game button** still only navigates to the opponent screen — backing
  out destroys nothing.
- **The in-game New game button** is unchanged: always a fresh deal.

## Headless cases (`proof_0347_fresh_deal.py`, page's own code, 412x915)

| case | result |
|---|---|
| A boot board | `boardTouched()` false; ply 1, 10/10, no techs |
| B MENU New Game tap alone | deals 0 -> 0, capitals unchanged |
| C three MENU New Game -> card starts | deals +1 each; capitals E2/A6, G2/F6, A1/E6 |
| D three consecutive online starts | deals +1 each; POSTed caps D2/A7, G7/A1, G6/G1 |
| E in-progress board (real move + End turn) | no deal; POSTed state byte-equal to `statePayload('nord')` |
| F finished board (winner set) | deals fresh, winner cleared |
| G in-game New game button | deals fresh |
| H page errors | none |

Same 18 checks on the base page: **7 FAIL** — the three card starts all reuse one
board (E7/C1, zero deals) and three online starts POST that same E7/C1 layout. That
is the reported bug reproduced and then removed.

## Regressions

`proof_0340_page.py` (friend sessions over a scratch bridge: create, join, two turns,
refusals, restart, play to a capital, no page errors) — **30 PASS / 0 FAIL** twice
(winners nord 20 plies, ember 17 plies). `encodeState`, `decodeState`, `aiTakeTurn`,
`randomLayout`, `newState` and `statePayload` are byte-identical to the base by
function-body sha256; `server.py` / `game_state.py` md5s unchanged.

## For Juno's push

Branch `hermes/0347-fresh-board` @ `22446cb`; base 130c6e2 (0346 has not landed on
main yet, so the two branches are independent — both touch `index.html` in different
places). Preview push and live are Juno's; neither was touched here.


## JUNO CLOSURE (2026-12-03 ~05:55 MST)
Verified by Juno's own headless cases on the 0347 page (0a7015a7): three untouched pickMode starts = 3 deals, 3 distinct layouts; a real doMove and an endPly both mark the board touched and pickMode keeps it; a research-only touch (tech + gold) keeps it; a finished board re-deals. All three start paths (pickMode, onlineStart, junoStart) gate on `S.winner || !boardTouched()`. The 0347 page branched from 130c6e2 and lacked the 0346 CSS, so it was not pushed alone; its JS shipped via the 0348 merge (combined page 2d57d5f8, JS byte-identical to this branch's page by Juno's sha256). Preview push 2026-12-03 ~05:55 MST. Live 0.8 untouched; bridge untouched.

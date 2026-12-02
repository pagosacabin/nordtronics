---
task_id: "0314"
status: verified
iteration: 2
proof:
  branch: hermes/0314-fresh-start-after-finish
  sha: b192b5b44982753d0965ceb79b50ba4b9976c25e
  base: hermes/0310-painted-art @ ad7ecefc455e599710e9a2f87c9a56ece42a9b07
  run: none
  files:
    - pocket-conquest-page/index.html
    - pocket-conquest-page/verify_personality.py
  logs: mailbox/files/0314/
  reviewer: nvidia/nemotron-3.5-lightning-30b-a3b (NVIDIA API substitute; Copilot pane t17 is quota-exceeded)
  verdict: SHIP
notes: |
  Game-flow only: index.html (39 insertions, 5 deletions) plus one test edit, declared below.
  No fog, rules, engine, bridge or art code touched; 0312's movement semantics untouched.

  APPROACH CHOSEN: treat-as-no-save. saveGame() refuses to persist a finished game AND removes
  the stored save; hasSavedGame() and resumeSavedGame() treat any decoded save carrying a winner
  as no save. Chosen over "clear only where the game ends" because (a) render() calls saveGame()
  on every frame, so a finished board would be re-saved by the very next render unless saveGame
  itself refuses, and (b) a save written by an older build, or by any path that writes before
  the winner is known, would otherwise still resurrect a finished board. Persistence ends with
  the game; the live board, the fall overlay and "View the field" read S, not the save, so they
  are untouched (criterion 4 proved).

  Changes: saveGame refuses+clears on S.winner; hasSavedGame/resumeSavedGame treat a winner as
  no save (and resume clears it); pickMode resets first when S.winner is set (mid-game switch
  unchanged); junoStart resets first so the bridge game is created from a fresh state;
  resetGame clears the fall timer/key and hides the overlay so a finished board's announcement
  cannot outlive it; syncChrome stops offering Continue once the game has ended; a #/game deep
  link with nothing resumable now lands on the title (#/intro).

  PER-CRITERION:
  1. Start paths after a finish: opponent card -> winner null, fresh ply, rings-only fog;
     Juno start -> POST body reads turn 1, gold 10/10, winner null, fog identical to the live
     fresh board; Continue -> hidden on the title and resumeSavedGame refuses; reload on #/game
     -> #/intro with no Continue and no save left behind. (proofs.log)
  2. Fresh fog is a capital-ring set: every revealed tile is a capital or orthogonally adjacent
     to one (checked against the board's own neighbours), 0 treasures, 0 camps. CORRECTION to
     the criterion's wording: a town that sits inside a capital's ring is revealed on ANY fresh
     board, because the ring rule reveals whatever is adjacent; the proof therefore asserts
     "no town outside the rings, and the revealed towns are exactly the ring towns" instead of
     an absolute zero. In the recorded run: 0 towns, 0 treasures, 0 camps on the restarted board.
  3. Mid-game opponent switch: S.ply and every tile's owner/armies are identical before and
     after the switch (byte-identical signature in the log).
  4. The finished board stays viewable in-session: the fall overlay is up on it, "View the
     field" closes the overlay and S.winner stays 'nord'.
  5. Suites: verify_taps 42 PASS, verify_moved 42 PASS, verify_personality 45 PASS, exit 0, no
     JS errors. proofs_0314.py: 20 checks, four consecutive runs all PASS.

  SCOPE EXTENSION, declared: verify_personality.py's 390/320 px board-overflow probe navigated
  to "#/game" directly; with the new deep-link rule that now lands on the title, so the probe
  would have measured the title screen and proved nothing about the board. It now enters the
  board through pickMode('computer') and asserts location.hash == '#/game' before measuring.
  Two assertions added (43 -> 45), none removed or weakened.

  Reviewer: Copilot pane t17 is live but quota-exceeded ("You have exceeded your monthly
  quota"), so the card's named substitute ran: nvidia/nemotron-3.5-lightning-30b-a3b (the
  0298-0310 substitute). One pass, no findings, Verdict: SHIP (review-pass1.md). A reviewer that
  finds nothing is weak evidence by itself; the scripted proofs and suite logs are the proof.

  No CI and no ntfy receipt, earned rather than assumed: cabin-play carries no workflow files at
  all (`ls .github/workflows` -> no such directory), so no run can fire on any branch and there
  is no compiled artifact to publish.

  Not verified: nothing was run against a live Juno bridge endpoint -- the Juno proof stubs fetch
  and inspects the exact POST body the page builds (statePayload), which is the page's own
  payload and makes no network call. Whether the deployed bridge accepts that fresh payload is
  Juno's side and is unchanged by this diff (same payload shape as today's first game).

  Cost: the harness did not expose per-call DeepSeek usage for this run, so the cost block is
  unknown rather than estimated (protocol: never present an estimate as API usage). The review
  calls were on NVIDIA's free endpoint and cost nothing.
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
---

# 0314 — Starting again after a finished game starts a fresh, fogged board

Branch `hermes/0314-fresh-start-after-finish` @ `b192b5b44982753d0965ceb79b50ba4b9976c25e`,
base `hermes/0310-painted-art` @ `ad7ecefc`. `pocket-conquest-page/index.html` (39 insertions,
5 deletions) plus one test edit, declared below.

## What was wrong

Juno's diagnosis reproduces exactly: the fog machinery is sound and the defect is game-flow.
After a finish, the opponent cards, Juno start and Continue/reload all re-entered the finished,
fully-revealed board — Stephen's 48-tile conquest.

## Approach: treat-as-no-save

- `saveGame()` refuses to persist a finished game **and removes** the stored save.
- `hasSavedGame()` / `resumeSavedGame()` treat any decoded save carrying a winner as no save
  (resume also clears it) — so a save from an older build cannot resurrect a won board either.
- `pickMode()` resets first when `S.winner` is set; mid-game switches are untouched.
- `junoStart()` resets first, so the bridge game is created from a fresh state.
- `resetGame()` clears the fall timer/key and hides the overlay, so a finished board's
  announcement cannot outlive the game it belonged to.
- `syncChrome()` withdraws Continue once the live game has ended.
- A `#/game` deep link with nothing resumable lands on the title (`#/intro`).

The live finished board, the fall overlay and "View the field" are untouched: they read `S`,
not the save.

## Per-criterion results

1. **Every start path after a finish begins fresh** — opponent card → winner `null`, fresh ply,
   rings-only fog; Juno start → POST body `turn 1`, `gold 10/10`, `winner null`, fog identical
   to the live fresh board; Continue hidden and `resumeSavedGame()` refuses; reload on `#/game`
   → `#/intro`, no Continue, no save left behind.
2. **Fog is rings-only** — every revealed tile is a capital or orthogonally adjacent to one
   (checked against the board's own `neighbors()`), 0 treasures, 0 camps, 0 towns outside the
   rings. *Correction to the criterion's wording:* a town that sits inside a capital's ring is
   revealed on **any** fresh board, because the ring rule reveals whatever is adjacent; the
   proof asserts "no town outside the rings, and the revealed towns are exactly the ring
   towns". The recorded run's restarted board: 0 towns, 0 treasures, 0 camps.
3. **Mid-game switch unchanged** — tile-by-tile signature identical before and after.
4. **Finished board still viewable** — fall overlay up, "View the field" closes it, `S.winner`
   stays `nord`.
5. **Suites green** — verify_taps 42, verify_moved 42, verify_personality 45, exit 0, no JS
   errors. `proofs_0314.py`: 20 checks, four consecutive runs, all PASS (random layouts differ
   between runs, so the checks are structural, not a lucky board).

## Declared test edit

`verify_personality.py`'s 390/320 px board-overflow probe fetched `#/game` directly; with the
new deep-link rule that lands on the title, so the probe would have measured the title and
proved nothing about the board. It now enters the board through `pickMode('computer')` and
asserts `location.hash == '#/game'` before measuring. Two assertions added (43 → 45); none
removed or weakened.

## Reviewer

Copilot pane t17 is live but quota-exceeded ("You have exceeded your monthly quota"), so the
card's named substitute ran: **nvidia/nemotron-3.5-lightning-30b-a3b**, one pass, no findings,
**Verdict: SHIP** (`mailbox/files/0314/review-pass1.md`). It found nothing, which is weak
evidence by itself; the scripted proofs and suite logs are the actual proof.

## Not verified

- **No CI evidence, and it is not attainable:** cabin-play has no `.github/workflows`, so no
  workflow can fire on any branch; no compiled artifact exists, so there is no ntfy receipt.
- **No live Juno bridge call.** The Juno proof stubs `fetch` and inspects the exact POST body
  the page builds (`statePayload`) — the page's own payload, no network. The payload shape is
  unchanged from today's first game, so the deployed bridge is not affected by this diff.

## JUNO CLOSURE (2026-12-01 22:2x MST) — VERIFIED

Juno verified independently: branch tip b192b5b44982753d0965ceb79b50ba4b9976c25e confirmed on cabin-play origin (base 0310 @ ad7ecefc). JS diff against the 0310 page is confined to the declared paths (saveGame refuse+clear, hasSavedGame/resumeSavedGame winner checks, pickMode/junoStart reset-on-winner, resetGame fall-overlay cleanup, syncChrome Continue withdrawal, #/game deep-link to title). Juno drove the branch page headlessly: finished game cannot be saved or offered as resumable; opponent card after a finish starts fresh (ply 1, fog rings-only); an old-build finished save is refused and cleared by resume; mid-game opponent switch leaves the board identical; Juno start after a finish posts a fresh payload (turn 1, gold 10/10, fog = 6 ring tiles). The live leg Hermes declared unverified is now verified: Juno POSTed that exact payload to the preview bridge — HTTP 200, game 7c7768fccccd9d27, reply winner null, ply 1, fog identical rings, 0 treasures/camps revealed. Nemotron SHIP noted; Copilot pass still owed at quota reset, carried to the release step. Preview refresh waits for 0315 + integration (page and bridge together).

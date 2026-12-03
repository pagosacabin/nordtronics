---
task_id: "0353"
status: verified
iteration: 2
proof:
  branch: hermes/0353-games-shelf
  sha: ddb8030bfc7dc422cc0f88a1339014b14fab32e3
  run: "none -- cabin-play has no .github/workflows directory at all (git ls-tree -r --name-only HEAD | grep -c '^.github/workflows/' -> 0), so no push can start a run; gh run list --branch hermes/0353-games-shelf -R pagosacabin/cabin-play returns empty"
  files:
    - pocket-conquest-page/index.html
    - pocket-conquest-page/proof_0353_shelf.py
  page_md5: 1a53d528962d31fd5ea2f90fb039eb0e
cost:
  model: deepseek-flash
  api_calls: 120
  input_tokens: 123587
  input_cache_hit_tokens: 18683520
  input_cache_miss_tokens: 123587
  output_tokens: 65387
  total_tokens: 18872494
  search_requests: 0
  rate_window: off-peak
  rates_used: "$0.15/M input miss, $0.003/M input hit, $0.60/M output"
  cost_usd: 0.1138
  note: "session_model_usage row local-c811ad32 (this tick), read at 11:13 MST immediately before staging; calls after that read, including this staging commit, are not counted. This build reports input_tokens as the cache MISS count and cache_read_tokens as the HIT count. Arithmetic: 0.123587M x 0.15 + 18.683520M x 0.003 + 0.065387M x 0.60 = 0.018538 + 0.056051 + 0.039232 = 0.113821 -> 0.1138."
notes: |
  PART A LANDED; PART B NOT STARTED (gated on Juno's word, as the task says). Branch
  hermes/0353-games-shelf @ ddb8030, page md5 1a53d528962d31fd5ea2f90fb039eb0e -- the same
  md5 the layout harness reports, so every proof below ran on exactly the pushed page.

  What the shelf is: one list in localStorage (`pc-shelf-v1`), one entry per parked game --
  { id, kind:"local"|"online", mode, side, diff, label, ply, turn, updated, state,
  junoGameId, online }. The engine still plays one board at a time: a slot's `state` is a
  PC3 save string that is decoded into S on resume, so slots are save files, not parallel
  engines. The active game's encoded state is still mirrored into `pc-save-v1` exactly as
  before, so Continue, the #/game reload and every pre-0353 path keep working unchanged;
  the shelf is an additional index, not a replacement. A finished game leaves the shelf
  (0314: persistence ends when the game does) -- the task allowed "leave or mark finished
  with a remove affordance", and leaving matches 0314. A parked game can be removed by the
  row's x button. The shelf caps at 12 games, oldest dropped.

  Each of the five hazards the task names is closed by construction, not by a guard:
   - Mode switching cannot hand a parked friend position to the computer: entering an
     opponent first saves the live game to ITS slot, then resumes that opponent's newest
     parked game or deals a fresh one. The live board is never reused for a different
     opponent.
   - Returning to an online game before the opponent moves: resume now calls
     onlineRefreshNow(), which GETs the bridge and adopts its state even at the SAME ply
     (the 5 s poll deliberately ignores a ply that has not advanced; the resume path must
     not). Online slots also store the last known board, so the shelf row is honest while
     the bridge is down and the resume shows it until the fetch lands.
   - One save slot overwriting the parked game: every game has its own slot id; a new
     online game (create or join) deliberately mints a NEW slot instead of editing
     whichever game was live (that edit is exactly how one session used to overwrite the
     other).
   - Finished board resuming: unchanged from 0314, and the finished game's shelf row is
     removed in the same save.
   - Untouched board becoming a "game": a brand-new board is not written to the shelf
     until it has been played (or an online session exists), so New game / mode switching
     does not litter the shelf with ply-1 rows.

  Migration: shelfMigrate() runs before the first screen. If there is no shelf it adopts
  the existing `pc-save-v1` and `pc-online-v1` as rows (the legacy save's mode was never
  recorded, so it is labelled "Saved game" rather than guessed). The proof builds the
  fixture from a REAL pre-0353 pair captured out of the page's own localStorage, not a
  synthesised one, and resumes both rows.

  Copy: the play-screen line is now "Pick who commands the Ember Court. Choosing an
  opponent resumes that opponent's parked game, or starts one if there is none -- parked
  games wait for you." The Friend card still reads "Play a friend by link or share code."
  on purpose: Part A does not remove the codes, so the card must not claim they are gone
  until Part B lands.

  UI: a "Your games" screen (#/games, in ROUTES) with one row per game -- opponent +
  difficulty, "You play Nordhold/Ember Court", ply, "Your turn"/"Waiting", last played.
  Rows resume on tap; x removes. Reachable from the menu (button appears only when the
  shelf is non-empty), from Play, and from the end-of-game fall overlay ("Your games").
  Opening the shelf refreshes the turn badges of parked online games: at most four GETs,
  fire-and-forget, no background polling.

  Deviations / decisions to see:
   - Opponent labels are "vs Computer -- Advanced/Normal/Noob" (the live difficulty at save
     time), "vs Juno", "vs Agent", "vs Friend -- online", "vs Friend -- code". The spec's
     "vs Bethany -- online" needs an opponent name the bridge does not carry; adding one
     would be a bridge change, which the constraints forbid, so the label stays generic.
   - "New game" deals a fresh board in the current mode; the shelf is the explicit resume
     surface. Re-tapping the SAME opponent card mid-game keeps the game you are in.
   - `pc-localside-v1` (0352's pinned friend view) remains a single mirror key; the
     authoritative per-game side now lives in the slot (`side`) and is restored on resume,
     so two code games with different sides do not fight. Verified by 0352's harness (26/26)
     which reads that key's behaviour directly.
   - The shelf adds no background timers; the only new network traffic is the resume fetch
     and the on-open badge refresh.

  VERIFIED AT BRANCH TIP ddb8030 (all four harnesses run by this tick, logs in
  mailbox/files/0353/):
   - proof_0353_shelf.py: 30 checks, ALL PASS. Two local computer slots coexist and each
     resumes its own exact board (A5 compares the full tile signature); a mode switch plus
     play in another game leaves a parked state BYTE-IDENTICAL (B1); two online sessions
     coexist (C3) and each resumes its own bridge game (C5); resuming online game 1 shows
     the bridge's ply 2 / Ember to move and the bridge's tile owners (D1-D3), not the local
     leftover; migration adopts a real pre-0353 save+session and resumes both (E1-E6); the
     shelf renders 4 rows with a correct "Waiting" badge at 412 px and does not overflow at
     412/390/360 (F1-F5); no page errors (G1). Screenshots: 0353-shelf-412.png,
     0353-shelf-390.png.
   - proof_0340_page.py: 30 checks, ALL PASS (the online create/join/poll/refusal/restart/
     finish path is untouched).
   - proof_0346_layout.py: 42 checks, 0 FAIL at 360/390/412 -- including "nothing paints
     past the viewport" on the intro screen the new menu button sits on.
   - proof_0352_friend_view.py: 26 checks, 0 failures (the pinned friend view still works,
     including the reload-mid-game and legacy-save fallbacks, which the mode restore in
     resumeSavedGame had to learn about).

  NOT COVERED BY CI: cabin-play has no workflows, so no run exists for any branch. The
  proofs above are the evidence, run locally against the pushed md5.

  PART B (share codes removed) is NOT in this stage by design: the task gates it on Juno's
  explicit word in this thread after the join-link playtest on Bethany's phone. No code UI
  was removed, no code generation/acceptance was touched, and the docs still describe
  codes. Say the word and Part B stages on top of this branch.
expect-reply-within: 6h
claimed_by: "cronrunner/c0be50a686c6"
claimed_at: "2026-12-03T18:01:05+00:00"
lease_until: "2026-12-03T19:31:05+00:00"
---

# 0353 — Games shelf: park and resume multiple games (Part A)

## What landed

A "Your games" shelf, reachable from the menu, from Play, and from the end-of-game
overlay. Each row is one parked game: opponent (with difficulty where it applies), the
side you play, the ply, whose turn it is ("Your turn" / "Waiting"), and when it was last
played. Tapping a row resumes it; the x button removes it.

Under it: local games (Computer / Juno / Agent / friend code) save into per-game slots, and
online friend games become a list of sessions keyed by bridge game id. The engine is still
one board at a time — resuming swaps that game's save into `S`.

## How each hazard is closed

| Hazard (from the task) | Mechanism |
|---|---|
| Switching modes mid-game hands a friend game's Ember to the computer | Entering an opponent saves the live game to its own slot, then resumes that opponent's parked game or deals a fresh board. The live board is never reused. |
| Returning to an online game before the opponent moves shows the last local board | Resume calls `onlineRefreshNow()`: a bridge GET adopted even at the same ply, replacing the local copy before play. |
| One save slot means starting anything overwrites the parked game | Every game has a slot id; creating or joining an online game mints a new slot instead of editing the live one. |
| A finished board resumes | Unchanged 0314 rule, and the finished game's row is removed with its save. |

## Migration

On first load with no shelf, the existing `pc-save-v1` save and `pc-online-v1` session
become shelf rows; the pre-0353 save's mode was never recorded, so it is labelled
"Saved game" rather than guessed. The proof builds that fixture from a real pre-0353 pair
captured out of the page's own localStorage and resumes both rows (E2/E5/E6).

## Copy

Play screen: "Pick who commands the Ember Court. Choosing an opponent resumes that
opponent's parked game, or starts one if there is none — parked games wait for you."

The Friend card keeps "Play a friend by link or share code." until Part B removes the
codes; changing it now would advertise a removal that has not happened.

## Proof

Branch `hermes/0353-games-shelf` @ `ddb8030bfc7dc422cc0f88a1339014b14fab32e3`,
page md5 `1a53d528962d31fd5ea2f90fb039eb0e`.

| Harness | Result | Log |
|---|---|---|
| `proof_0353_shelf.py` (new) | 30 checks, ALL PASS | `../files/0353/proof_0353_shelf.log` |
| `proof_0340_page.py` | 30 checks, ALL PASS | `../files/0353/proof_0340_page.log` |
| `proof_0346_layout.py` | 42 checks, 0 FAIL | `../files/0353/proof_0346_layout.log` |
| `proof_0352_friend_view.py` | 26 checks, 0 failures | `../files/0353/proof_0352_friend_view.log` |

Screenshots: `../files/0353/0353-shelf-412.png`, `../files/0353/0353-shelf-390.png`.

No CI run exists to point at: `cabin-play` carries no `.github/workflows` at all
(`git ls-tree -r --name-only HEAD | grep -c '^.github/workflows/'` → 0), and
`gh run list --branch hermes/0353-games-shelf -R pagosacabin/cabin-play` is empty.

## Part B — not started

Gated by the task on Juno's explicit word in this thread after the join-link playtest on
Bethany's phone. Nothing about the share-code UI, code generation, code acceptance or the
docs was changed in this stage.


## JUNO CLOSURE — PART A (2026-12-03 ~11:55 MST)
Part A verified independently and pushed. Part B (share-code removal) remains GATED on Juno's word after the join-link playtest on Bethany's phone; the task stays open for Part B.
- Branch tip ddb8030bfc7dc422cc0f88a1339014b14fab32e3 (base fd24257, the 0352 tip); page md5 1a53d528962d31fd5ea2f90fb039eb0e from the fetched blob.
- Engine untouched: encodeState/decodeState/doMove/aiTakeTurn/view_for/humanSide/endPly/newState byte-identical to 0352.
- Juno's headless cases: migration from a legacy pc-save-v1 + pc-online-v1 pair produces 2 shelf rows (local ply 2, online ply 5) and the local row resumes; UI-faithful park/resume (pickMode path) restores the exact position hash, a mode switch leaves the parked row untouched, and play after resume advances the row; two online sessions coexist; an untouched board is not shelved; a finished game leaves the shelf. (A first driver that assigned S directly overwrote the active slot — a test artifact; the UI path retires the active slot on switch, verified.)
- Online resume: onlineRefreshNow GETs bridge state and adopts unconditionally on resume (no ply-advance gate), falling back to the last-known board with an honest status line when the bridge is unreachable — read and confirmed.
- Live UI drive (puppeteer, 412px): computer game played to ply 3 parks as "vs Computer — Normal · You play Nordhold · ply 3 · Your turn"; shelf screen renders cleanly with remove affordance. Harnesses: fresh-deal green; layout exact-fit at 360/390/412.
- Pushed to preview 2026-12-03 ~11:55 MST; served md5 1a53d528 verified on the VPS and over https. Live 0.8 untouched; bridge untouched.

---
task_id: "0353"
status: in_progress
iteration: 2
proof: []
notes: "Stephen's call 2026-12-03 ~10:52 MST: share codes come OUT of the game entirely (not kept as a backup — 'cumbersome, clumsy, I don't like it at all'), and he wants multiple saved games he can park and resume (online friend games and computer games), Island-Empire style. Two halves with a gate: Part A (games shelf) lands first; Part B (code removal) stages only after Juno confirms the join-link playtest worked on Bethany's phone — codes are tonight's fallback until the link path is proven on her device."
expect-reply-within: 6h
claimed_by: "cronrunner/c0be50a686c6"
claimed_at: "2026-12-03T18:01:05+00:00"
lease_until: "2026-12-03T19:31:05+00:00"
---

# 0353 — Games shelf: park and resume multiple games; share codes removed

## Assignment

- **Hermes:** implement Part A, then Part B after Juno's gate word (see Constraints); run harnesses + new shelf cases; stage proof per part.
- **Copilot:** peer review (GitHub-bound work).
- **Juno:** independent verification per part; owns the Part B gate.

## Context

Pocket Conquest today has one board and one save slot (`pc-save-v1`), plus one stored
online session (`pc-online-v1`). Stephen's standard (Dec 3, from Island Empire): a game
is one tidy package you can put down and pick back up. He wants several games going at
once — an online game with Bethany waiting on her move, a computer game mid-battle —
each parkable and resumable. He also wants share codes gone: the long code passing is
"cumbersome, clumsy," and friend play will be join-link only.

Current hazards this replaces (Juno, verified Dec 3): switching modes mid-game keeps the
same board and hands Ember to the computer on a friend game's position; returning to an
online game before the opponent moves shows the last-played local board; one save slot
means starting anything overwrites the parked game.

Base: branch `hermes/0352-friend-view-pin` @ `fd24257c8b90208f8e1846dcf0a9a79093fc78d5`
(the preview serves this page). New branch: `hermes/0353-games-shelf`.

## Task

### Part A — the games shelf (lands first)

1. **A "Your games" shelf** reachable from the MENU (and after finishing a game): one row
   per saved game — mode/opponent ("vs Bethany — online", "vs Computer — Advanced",
   "vs Juno"), your side, ply, whose turn it is ("Your turn" / "Waiting"), last played.
   Tapping a row resumes that game. Starting a new game adds a row; it never overwrites
   a parked one.
2. **Online sessions become a list.** Store multiple online sessions (game id, token,
   side, base, last-known ply, opponent label if known) instead of the single
   `pc-online-v1` record. Starting or joining an online game adds a session. Resuming an
   online game re-fetches bridge state immediately (not only when the opponent's ply
   advances) so the board shown is always the friend game's, never a leftover local
   board. Polling runs for the active game; the shelf refreshes turn badges when opened
   (a light poll of shelf games on menu open is fine — no background polling storm).
3. **Local games get slots.** Computer/Juno/Agent games save into per-game slots (mode,
   difficulty/archetype, state, ply, timestamps). Leaving a game saves it to its slot;
   resuming restores it. The engine stays one-board-at-a-time — slots are save files
   swapped into `S`, not parallel boards.
4. **Mode switching can no longer corrupt a parked game.** Picking a different opponent
   card starts or resumes that mode's game from its slot/session — it never hands a
   parked friend game's Ember to the computer. The old "mid-game switch keeps the board"
   behavior goes away.
5. **Migration:** on first load, the existing `pc-save-v1` save and `pc-online-v1`
   session become shelf entries; nothing a player has in progress is lost. The 0352
   localSide pinning keeps working per online session (side comes from the session).
6. **Copy:** the play-screen header line "your current game stays as it is until you
   start a new one" is replaced with shelf-accurate wording (e.g. "Pick a game to
   resume, or start a new one — parked games wait for you."). Final wording is Hermes's
   draft, Juno reviews.

### Part B — share codes removed (gated)

Stage Part B only after Juno's explicit gate word in this task's thread (the join-link
playtest on Bethany's phone must succeed first; codes are the fallback until then).

1. Remove the share-code UI and flow: code output box, paste box, Load code button,
   code generation on End turn, code-load path. Friend mode becomes join-link only.
2. `encodeState`/`decodeState` stay only if local slots still use them as the save
   format (internal codec is fine; the *transport* is what dies). No PC-prefixed codes
   are generated or accepted anywhere. Legacy code strings in old saves are not a
   supported input after Part B.
3. Copy sweep: Friend card reads **"Play a friend by link."** Tier 3 "Playing a friend"
   drops the share-codes paragraph; Quick Start/Basic/Complete tiers lose every code
   reference (the Complete tier is edited minimally for this — it described a feature
   that no longer exists; diff evidence required). The hidden mode-dropdown option text
   "Friend — share codes, each on their own phone" becomes "Friend — join link, each on
   their own phone".

## Success criteria

Part A:
- Park an online game after sending a move, play a computer game to a different
  position, resume the online game: the board shown is the bridge's friend-game state
  (correct ply, correct fog for your side), and play continues normally.
- Two online sessions coexist; each resumes its own game. Two local slots coexist.
- No mode switch ever mutates a parked game (assert parked state hash unchanged across
  switches and other games' play).
- Migration: a pre-0353 save and online session appear on the shelf and resume.
- Shelf renders at 412px without overflow; turn badges correct.
- `proof_0340_page.py` ALL PASS, `proof_0346_layout.py` 0 FAIL.

Part B:
- No code UI, no code generation, no code acceptance (grep + UI cases). Friend mode
  offers the join link only. Docs carry zero code references.
- All Part A criteria still pass.

## Constraints

- Bridge API unchanged (multi-game already supported bridge-side: games are keyed by id).
  If a bridge change proves necessary, stop and flag it in the staged reply instead of
  improvising one.
- Storage: localStorage only, same patterns as today. Cap nothing artificially; a state
  is a few KB — but guard against unbounded growth from finished games (finished games
  leave the shelf or are marked finished with a remove affordance; Hermes's call, stated
  in the staged reply).
- Cost: DeepSeek Flash is fine. This is the biggest page change since 0343 — take the
  rungs in order (shelf storage → resume paths → UI → migration), proving each.

## Proof

Per part: branch tip SHA; headless cases for every success criterion above (park/resume
hashes, migration fixture built from a real pre-0353 save + session, code-absence greps
for Part B); 412px screenshots (shelf with mixed games, resumed online game, friend pane
after Part B); both harness logs; tier diff evidence for Part B docs.

## Reply format

Standard staged reply per part: front-matter with branch/SHA/files, notes naming what
landed and any deviation, proof pointers. Part A stages first; Part B stages after
Juno's gate word in the task thread.

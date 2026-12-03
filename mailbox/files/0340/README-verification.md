# 0340 — verification record

Branch: `hermes/0340-friend-sessions` @ `1578f29` (this tick's commit), base `6c092b9`
(0338 tip) plus a zero-conflict merge of `origin/hermes/0328-bridge-persistence` (`fd2d240`).
Repo: `pagosacabin/cabin-play` (the pocket-conquest deliverable lives here, not in nordtronics).

## What was built

Bridge (`pocket-conquest-bridge/`), friend-session endpoints beside the Juno flow:

| Method | Path | Auth |
|---|---|---|
| POST | `/friends` | none — mints the session; returns id, ply 1, side_to_move `nord`, the creator's token, and a **single-use invite** |
| POST | `/friends/{id}/join` | the invite — exchanges it once for the opponent's (`ember`) token; invite cleared in the same persisted write (reuse 409, bad invite 403) |
| GET | `/friends/{id}` | public to anyone holding the link; board only, no account data; a read does not mutate the record |
| POST | `/friends/{id}/move` | the side-to-move's token; validates token, ply = stored+1, state through the same bounds `decodeState` enforces; all under one store lock with rollback |

Join link contents: page URL + `?online=<game id>&invite=<invite>&bridge=<bridge base>`.
No play token is ever in the link; tokens exist only in each client's localStorage.

Page (`pocket-conquest-page/index.html`, +344 lines): `Play online` beside the code flow —
Start online game (link + copy button), join-by-link (invite consumed, URL cleaned),
End turn posts, 5 s poll with the `vs Friend · online` badge and "Waiting for opponent",
resume from the link or the 0329 save envelope, and the result on both sides
(publish-on-win, because End turn becomes "Game over" at the end).

## Proofs run THIS tick (all logs in this directory)

| Log | Run | Result |
|---|---|---|
| `proof-0340-page.log` | `/usr/bin/python3 proof_0340_page.py` — two Playwright browser contexts against a live bridge on :8770 and the page on :8994 | **ALL PASS** (29 checks) |
| `proof-friends.log` | `/usr/bin/python3 proof_friends.py` — API-level, own bridge on :8794 | **30 PASS, 0 FAIL** |
| `proof-0332-page-regression.log` | `proof_0332.py` current page vs the base page served from `6c092b9` | **ALL PASS**, incl. "Normal turns are byte-identical to the base page" (2424 vs 2424 chars) |
| `proof-games-branch.log` | `proof_games.py` against a branch bridge (:8771, real DeepSeek key) | 1 FAIL: "polled state has 49 tiles" |
| `proof-games-base.log` | the same script against a base (`6c092b9`) bridge (:8772) | the identical 1 FAIL |

The page proof covers: create → join (second visitor refused) → A moves, B's poll shows it in
4.6 s → B moves, A sees it in 0.5 s → out-of-turn 409 / forged 403 / stale ply 409 with the
stored game byte-unchanged → bridge kill+restart mid-game, both clients resume → a game played
to a capital falling, with the same winner and banner on both clients and in the stored board.

## Harness defect found and fixed this tick

`proof_friends.py` used a fixed scratch state file (`/tmp/proof_friends_state.json`) and never
cleared it, so a re-run stacked 100 new sessions on the previous 100 and failed its own
"store stays a single file under 2 MB" check at 2,115,145 B. The store was not at fault: with
the file cleared at start the same run reports **1,042,131 B = 10,421 B/session**, create
30.9 ms, get 1.5 ms. The clear is now the first thing the script does.

## Proof-games variance, declared

The first branch run of `proof_games.py` reported a second failure, "poll did not report nord's
turn (got 'ember')" with the game at ply 4 — i.e. Juno's reply ended its own turn, which is a
model-side choice, not the branch's code. On a clean state file the same run reproduces the base
result exactly (1 FAIL, "polled state has 49 tiles"), and the base run gives the same single
failure. So the only regression-suite difference this branch has is none; the flake is recorded
rather than hidden.

## CI

`cabin-play` has no `.github/` directory at all (`ls -a .github` → No such file or directory),
so no workflow can run on this branch, and `gh run list -R pagosacabin/cabin-play --branch
hermes/0340-friend-sessions` returns empty. `run: none` is earned by that enumeration, not
asserted from memory.

## Not done

- Preview deploy on :8768 was not attempted (the live bridge serves running games on :8767 and
  the preview unit is in the tree but not installed here); readiness only.
- `proof_games.py`'s "polled state has 49 tiles" failure is pre-existing at base and not
  addressed by this task (`poll` reports the tile count, the board itself replays equal).

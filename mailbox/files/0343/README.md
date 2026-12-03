# 0343 — preview integration: Siege + friend sessions on one tree

## Branch

`hermes/0343-preview-integration` @ `c118fdfe07db4e02fa214bf8228bbaff5c0e561d`
= `hermes/0340-friend-sessions` (`1578f298`) + `git merge hermes/0336-siege-tech`
(`3b8e5169`).

Merge commit `c118fdf` — **zero manual hunks**, five files auto-merged:

| file | what came from 0336 |
|---|---|
| `pocket-conquest-bridge/pocket_conquest.py` | `siege` in `TECHS` (cost 10), `TECH_SIEGE_BONUS = 2`, town/capital-only gate, barbarian exclusion |
| `pocket-conquest-bridge/agent_core.py` | siege in the agent's r-str alternation and in the prompt text; the siege branch in the bot's assault estimate |
| `pocket-conquest-bridge/rules.md` | siege row in the rules table |
| `pocket-conquest-bridge/proof_techs.py` | siege/tech proof cases (branch copy; the runnable 0335/0336 proofs live in the mailbox, per 0318) |
| `pocket-conquest-page/index.html` | page `TECHS.siege`, `siegeBonus()`, the `+ 2 siege` round line, Conqueror's research order |

Everything 0340 added is untouched by the merge and still present: `/friends`,
`/friends/{id}/join`, `/friends/{id}/move` in `server.py` (byte-identical to 0340),
`GameStore` persistence in `game_state.py` (byte-identical to 0340, which already
carried 0328 at its tip `9237f40`), and the page's Play-online UI
(`Start online game`, `onlineJoinLink`, `ONLINE_KEY`, the 5 s poll).

Base lineage of the result: 0335 Cartography + capital fog, 0338 fog-off fix and
0328 store all arrive through 0340 (`1578f298`), 0336 adds Siege on top.

## Deployed

| item | value |
|---|---|
| app tree | `/home/astroboy/.local/share/pocket-conquest-preview/app` |
| `.integration-sha` | `c118fdfe07db4e02fa214bf8228bbaff5c0e561d` |
| backup | `app.bak-0343` (taken before any file was replaced) |
| unit | `pocket-conquest-preview.service` active, MainPID 2679243, `NRestarts=0` |
| `/health` :8768 | `{"ok": true, "version": "1.1"}` |
| deployed md5 | `agent_core 003dedf5` / `game_state d6263968` / `pocket_conquest 7c2db46a` / `server 8ee4a74c` / `rules.md 000e504d` |

Preview store: `games.json` md5 `fab2a8947ed9682f2a9966fbd0b32d37` **before** the
roll, still `fab2a894…` **after the restart with no new game** (the restart alone
did not rewrite it), and `21e5644e…` after the deployed checks created their proof
games. All 15 records present, including the two named pre-existing games.

Live bridge (8767): `games.json` md5 `84b458b38293722db4fd603cc0c94fb9` —
identical to the value 0341 declared — `/health` 200, unit active, MainPID unchanged.

## Deployed-endpoint checks (deployed-checks.py, 18/18 PASS)

```
PASS deployed /health is 200
PASS deployed engine carries siege  [banking, cartography, fortification, logistics, siege, smithing]
PASS deployed engine applies TECH_SIEGE_BONUS = 2
PASS deployed game_state carries the 0328 store
PASS pre-existing preview game a0f3ce7f11becda1 loads  [HTTP 200 ply=3]
PASS pre-existing preview game 9ec0f786efd64e17 loads  [HTTP 200 ply=1]
PASS vs Juno game create -> 200  [HTTP 200 id=ae2bf6ae58b8a2f6]
PASS Siege roundtrip: POST /games echoes techs.nord == ['siege']
PASS friend create -> 201
PASS friend create returns one token + a single-use invite
PASS friend join -> 200 with the ember token
PASS friend join twice -> 409 (single use)
PASS A's move 'M B2 B1 1' accepted at ply 2
PASS B's poll sees ply 2 with ember to move  [ply=2 turn=ember]
PASS out-of-turn post (nord again) -> 409
PASS stored ply unchanged after the refusal  [ply=2]
PASS B's move 'M F6 F5 1' accepted at ply 3
PASS A's poll sees ply 3 back with nord to move  [ply=3 turn=nord]
```

(The ids printed by the last run are `3fa487d345c85694` / `e70d4b6ca2457e32`;
earlier identical runs used different ids — each run creates its own games.)

## Regression on the integration tree

| proof | result |
|---|---|
| `proof_techs.py` | 0 failures (11 checks), prompt 3995 chars |
| `proof_0328.py` | `RESULT: ALL PASS` (torn-file, restart, StateDirectory, 0600) |
| `proof_friends.py` | 30 PASS, 0 FAIL (invite single-use, 0600, restart, 24 plies, 100 sessions) |
| `proof_0335.py` | **28/28, FAILS: none** (page served from the worktree; base = 0332 page) |
| `proof_0336.py` | 15 PASS, 1 FAIL — the **declared** P6 town-timing literal, unchanged |
| `proof_0340_page.py` | **ALL PASS (30 checks)** on retry, see the flake note |

Base pages used: 0335's D-checks need the 0332 page (`/home/astroboy/wt/0332`),
0336's P5 needs the 0338 page (`6c092b9`). Serving 0338 for 0335 makes D3/D4 fail —
verified identical on the un-merged 0340 tree, so that is the base choice, not the
merge.

## Flake declared: proof_0340_page step G

Step G scripts turns with the page's own AI until a capital falls. On one integration
run the bridge refused a post with

```
Couldn't send your turn (tile E7 spent must be between 0 and 3).
```

i.e. a page-generated payload whose `spent` exceeds the tile's armies. It is
**intermittent, and pre-existing in 0340**: the same class of refusal was seen once on
the un-merged 0340 tree (page from `wt/0338`, bridge from `wt/0338`, message "tile A4
spent must be between 0 and 1"), and every repeat attempt — one integration run and one
0340-baseline run — passed all 30 checks. So step G is a flaky proof, not a merge
regression; the friend-session criteria (A–F: create, join, turn visibility, refusals,
restart survival) passed on every run, including the failing one. Logs:
`proof-0340-page.log` (green integration run, 30/30), `proof-0340-page-flake.log` (the
integration failure, A–F green), `proof-0340-page-baseline-0340.log` (green repeat on
the un-merged 0340 tree). The failing baseline attempt itself was filtered through
`grep` and is not archived; its message is quoted above.

## Page for Juno to push

`pocket-conquest-page/index.html` on the branch:
**md5 `7c5eb9369b159e600f3ca75383b74859`, 2,397,387 bytes**.

Currently served preview page is `a2994260decae69fac81c921846a09ec` (2,381,803 B =
the 0336 page), so until the page push lands the preview URL carries Siege but no
Play-online section. The friend UI and the deployed bridge were proved together
against a byte-identical local copy of this file (served at
`http://127.0.0.1:8995/index.html`, md5 checked) and the deployed bridge on :8768.

Live page `https://nordtronics.io/pocket-conquest/` untouched: `f39b193b…` (200).

## What Stephen taps

Play → **Play online — Friend mode** → **Start online game** (creates the session and
shows the join link) → send the link to Bethany → she opens it and plays Ember; the
board polls every 5 s and locks the side that is not to move.

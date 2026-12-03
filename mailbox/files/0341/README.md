# 0341 — preview bridge rolled to the 0336 siege engine (with 0328 persistence kept)

## What was rolled

Deployed tree: `/home/astroboy/.local/share/pocket-conquest-preview/app`
Source: branch `hermes/0341-preview-roll` @ `2cca918` on origin = `hermes/0336-siege-tech`
@ `3b8e516` + a clean auto-merge of `origin/hermes/0328-bridge-persistence`.

**Why not the literal 3b8e516:** the 0336 tip has **no persistent store** — `grep -c _save_locked
game_state.py` is 0 on 0336, 0338 and 0336's ancestors, and the pre-roll deployed preview app had
22 hits (`__init__(..., state_path=None)`). Deploying 3b8e516 as-is therefore does not merely roll
the engine: it removes 0328 persistence, so the process starts with an empty in-memory table and
the store file is never read or written. That was not a theory — after the first (literal) roll the
existing preview game `a0f3ce7f11becda1` returned **404**, and `games.json`'s md5 never changed,
proving nothing read it. Criterion 2 forbids exactly that ("existing preview games still load —
do not wipe games.json"), so the roll was redone on the merged tree and the criterion went to 200.

The conflict is in the task's own inputs, not in the code: 0336's engine and 0328's store are on
separate lineages (the same split the 0340 tick had to merge for its base). The merge is one
commit (`2cca918`), auto-resolved with no manual hunks, 6 files / +606 lines, all of it 0328's
own store work plus its proof.

## Deployed files (md5)

`pocket_conquest.py`, `agent_core.py` and `game_state.py`, `server.py` — see `deploy-state.txt`
for the before/after md5s and the `app.bak-0341` backup made before any file was replaced.

## Verification on the deployed tree

| Check | Result |
|---|---|
| unit active, `/health` on :8768 | `active`, `{"ok": true, "version": "1.1"}` |
| siege present in the running engine | `siege in pc.TECHS` → True; TECHS = banking, cartography, fortification, logistics, siege, smithing |
| prompt width (0336's marker) | `proof_techs` "rules present, **3995 chars**" |
| siege tech suite on the deployed files | `proof_techs.py` → 0 failures (incl. militia-2 town falls with Siege, holds without; open-field assault unchanged) |
| 0328 persistence on the deployed files | `proof_0328.py` → `RESULT: ALL PASS` |
| live POST /games with Siege owned | 200, state echoes `{"nord": ["siege"], "ember": []}` |
| existing preview game readable | `GET /games/a0f3ce7f11becda1` → **200** (404 under the literal 0336 roll) |
| preview store untouched pre/post | `games.json` md5 `318d1d6…` both sides |
| live bridge (8767) untouched | `games.json` md5 `84b458b…` before and after; `/health` 200 |

## Mechanism for the parity check

- Siege ownership: built the page-shaped payload locally from the **deployed** engine
  (`page_state_from_engine` with `techs.S = ["siege"]`), converted back with the deployed
  `engine_position_from_page` (accepted), then POSTed it to the live preview service — the
  service echoed the tech, so the running process knows it.
- The +2 assault: `proof_techs.py` was run twice — first with the deployed files on
  `PYTHONPATH` from a scratch dir, then copied into the app dir and run there — its
  `siege_captures_a_militia_2_town` check drives `apply_move` on a militia-2 town with a 2-army
  stack and asserts the town falls with Siege and holds without. No model call is needed for
  either half; `proof_0328.py` does make model calls (its own /games roundtrip), as it always has.

## Not done

- No live deploy, no merge to main: preview only, as constrained.
- No new branch was needed in `cabin-play` beyond `hermes/0341-preview-roll`, which exists only to
  carry the 0336+0328 tree that the preview now runs.

---
task_id: "0344"
status: verified
iteration: 2
proof:
  branch: hermes/0344-spent-clamp
  sha: cd6c30e761306eb588ebb94e5f66adab5b7c9f37
  run: >-
    none — cabin-play has no CI at all, enumerated rather than assumed:
    `git ls-tree -r --name-only cd6c30e | grep -c '^.github/workflows'` = 0,
    `gh workflow list -R pagosacabin/cabin-play` = empty,
    `gh run list --branch hermes/0344-spent-clamp -R pagosacabin/cabin-play` = empty.
    The acceptance evidence for this task is the page proof suite, run below.
  files:
    - pocket-conquest-page/index.html
    - pocket-conquest-page/proof_0340_page.py   (harness only: PC_BRIDGE_CWD override, default unchanged)
  repro:
    prefix: ../files/0344/repro-prefix.log       (page+bridge at 0343 c118fdf -> HTTP 400)
    postfix: ../files/0344/repro-postfix.log     (this branch -> HTTP 200)
    driver: ../files/0344/repro_spent_clamp.py
  page_proof:
    - ../files/0344/proof_0340_page-run1.log     30 PASS, 0 FAIL, step G winner=ember plies=15
    - ../files/0344/proof_0340_page-run2.log     30 PASS, 0 FAIL, step G winner=nord  plies=26
    - ../files/0344/proof_0340_page-run3.log     30 PASS, 0 FAIL, step G winner=ember plies=11
  regressions:
    - ../files/0344/proof_friends.log            30 PASS, 0 FAIL
    - ../files/0344/proof_techs.log              "proof_techs total failures: 0"
    - ../files/0344/proof_0335.log               28 PASS, "FAILS: none"
  codes:
    - ../files/0344/compare_codes.log            PC3 codes byte-identical on 5 crafted valid positions; fixed page decodes the base code
  page_md5: "index.html 3204ae780c9194a6584ebfad15350da3"
  bridge_unchanged: "server.py 8ee4a74c30802257082995c0042dd26d, game_state.py d6263968026596241f9af0f789d1ae21 — byte-identical to the 0343 tip quoted in 0343's README"
notes: |
  Root cause, named: `spendAll(t)` sets spent = armies when a stack fights, and
  endPly() then runs barbarianPhase() AFTER that (line ~2564) while resetting the
  counters only for the side whose turn is BEGINNING (~2571). So the ending
  side's stacks keep spent = armies and are then wounded by the barbarian round
  — spent > armies, refused by game_state.py:299-304. Two more loss paths reach
  the same state: a defender that had already acted on its own turn, and a stack
  raised this turn (immobile) that is then wounded (immobile + spent > armies).
  In friend mode the resend re-serialises the same tile from S, so the turn
  strands exactly as Juno described.

  Sites changed (page only):
   1. clampStack() added next to spendAll()/movable().
   2. applyDefenseLoss() — clamps on all three loss branches (barbarian garrison,
      town militia, plain stack).
   3. finishAssault() — capture path clamps each source tile after armies leave
      it; hold path replaces the old immobile-only cap with clampStack().
   4. barbarianAssault() — the defender-loss branch (the reported site) and the
      capture branch both clamp.
   5. barbarianPhase() — the march branch that empties a tile clamps it.
   6. statePayload() and viewTile() — belt-and-braces clamp before the payload
      is built, so no future path can emit an invalid tile. It only ever reduces
      a count to what the tile's armies support, so a valid position is byte-
      unchanged (proved by the code-parity run below) and movable() is unchanged
      for valid states.

  DECLARED SCOPE EXTENSION: proof_0340_page.py hardcodes BRIDGE_CWD to
  /home/astroboy/wt/0338, whose pocket_conquest.py predates Siege; the proof has
  to run against the tree under test. It now reads PC_BRIDGE_CWD with the old
  path as the default (2-line diff, default behaviour unchanged). Every proof
  log here was produced with PC_BRIDGE_CWD=<this branch's pocket-conquest-bridge>.

  A SECOND SHAPE the repro found beyond the reported one: scenario B, a stack of
  4 raised this turn (immobile 4) wounded to 3 armies by the barbarian phase,
  emitted `tile D4 immobile must be between 0 and 3`. Same fix, and the reply's
  repro log carries both.

  Cost/tokens: the harness exposes no per-call usage objects to this tick, so the
  token and cost fields are `unknown` rather than estimated (protocol: never
  present an estimate as API usage). Model: deepseek-flash, off-peak window
  (04:30-05:00 UTC, verified by the pre-run PEAK line).

  No ntfy receipt: no compiled artifact and no build workflow exists in this repo
  (see proof.run), and the preview push is Juno's after verification. Live was
  not touched; the preview tree at ~/.local/share/pocket-conquest-preview/app was
  not touched either.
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
claimed_at: "2026-12-03T04:30:56+00:00"
lease_until: "2026-12-03T06:00:56+00:00"
---

# 0344 — spend clamped to survivors; the ended turn's payload is legal now

## Result: fixed on `hermes/0344-spent-clamp` @ `cd6c30e761306eb588ebb94e5f66adab5b7c9f37`

Page-only fix (plus the proof harness path override declared above). `server.py`
and `game_state.py` are byte-identical to the 0343 tip — the validation is right
and was not touched.

## Root cause

`spendAll(t)` marks every army on a fighting stack spent (`spent = armies`). The
barbarian phase then runs **inside `endPly()`**, after that point, and `endPly()`
resets `spent`/`immobile` only for the side whose turn is *beginning* — so the
side that just ended keeps `spent = armies` and is then wounded by the barbarian
round. `spent` outlives the armies it counted, and `statePayload()` copies it
verbatim, so the bridge refuses with `tile E7 spent must be between 0 and 3`.
Pressing End turn again re-serialises the same tile out of `S`, so the resend is
refused identically and the friend-mode turn strands. Two sibling loss paths
reach the same state: a defender that had already acted on its own turn, and a
stack raised this turn (`immobile`) that is then wounded.

## Repro (deterministic, both directions)

`../files/0344/repro_spent_clamp.py` drives the page's own code paths
(`doMove` → assault → `finishAssault`, then `endPly` → `barbarianPhase` →
`barbarianAssault`) with the dice fixed by an injected `d6`, so the position is
repeatable. It posts the page's own `statePayload('nord')` to a live bridge.

```
pre-fix  (page+bridge at 0343 c118fdf)          post-fix (this branch)
SCENARIO A  captured, then barbarian wound       SCENARIO A  spent clamped 8 -> 7
  tile C3 armies 7 spent 8  -> 400                 tile C3 armies 7 spent 7 -> 200
  "tile C3 spent must be between 0 and 7"
SCENARIO B  stack raised this turn, wounded      SCENARIO B  immobile clamped 4 -> 3
  tile D4 armies 3 immobile 4 -> 400               tile D4 armies 3 immobile 3 -> 200
  "tile D4 immobile must be between 0 and 3"
  same position with the count clamped -> 200      (and the clamped copy is still 200)
```

The pre-fix run's clamped copy returning 200 is what proves the count — and
nothing else in the position — is the cause. Full logs: `repro-prefix.log`,
`repro-postfix.log`.

## Acceptance runs (on the fixed page)

`proof_0340_page.py` three consecutive full runs, step G included (A create,
B join, C/D turns, E refusals, F bridge restart, G play to a capital, H no page
errors):

| run | result | step G |
|---|---|---|
| 1 | 30 PASS, 0 FAIL | capital fell, winner=ember, 15 plies |
| 2 | 30 PASS, 0 FAIL | capital fell, winner=nord, 26 plies |
| 3 | 30 PASS, 0 FAIL | capital fell, winner=ember, 11 plies |

Regressions on the same tree: `proof_friends` 30 PASS / 0 FAIL (invite single
use, 0600, restart, 24 plies, 100 sessions); `proof_techs` total failures 0;
`proof_0335` 28 PASS, "FAILS: none".

## Semantics kept

- Survivors who fought stay spent: the clamp caps `spent` at the survivors, it
  does not clear it.
- `movable()` is untouched and identical for any valid state (it reads `armies`,
  `immobile`, `spent`, all unchanged by the clamp when the invariant already
  holds).
- PC3 codes: `encodeState`/`decodeState` are not modified. `compare_codes.log`
  shows byte-identical codes on five crafted valid positions (spent 0, all-spent,
  partial+immobile, all-spent-no-immobile, all-raised) and the fixed page
  decoding the base page's code.

## For Juno's push

`pocket-conquest-page/index.html` md5 **`3204ae780c9194a6584ebfad15350da3`**
(as opposed to `7c5eb9369b159e600f3ca75383b74859` at 0343). Bridge md5s unchanged:
`server.py 8ee4a74c…`, `game_state.py d6263968…`.

The deployed preview tree and the live bridge were not touched; both proof runs
used scratch bridges on private ports with scratch state files.


## JUNO CLOSURE — 2026-12-02 ~21:55 MST — VERIFIED

Juno verified: branch hermes/0344-spent-clamp @ cd6c30e7 exact on origin; page md5 3204ae78 exact; server.py/game_state.py md5s match the 0343 tip (bridge untouched); encodeState/decodeState/aiTakeTurn byte-identical to the 0343 page (Juno diff). clampStack inspected: spent clamped to [0, armies], immobile to armies - spent; 11 call sites. Juno's deterministic repro (crafted tiles, both pages): 0343 payload carries spent 4>3, immobile 4>3, spent+immobile 6>4 (3 violating tiles); 0344 payload clamps all three, zero violations. Bridge acceptance on the deployed preview: 0343 payload -> 400 "tile D4 immobile must be between 0 and 3"; 0344 payload -> 200. Fixed page pushed to preview; served md5 3204ae78 confirmed over HTTP. Root-cause naming (barbarianPhase inside endPly wounding the ending side after spendAll) accepted; the second shape (immobile) covered by the same clamp.

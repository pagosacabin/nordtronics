---
task_id: "0368"
status: verified
iteration: 2
proof:
  branch: "hermes/0368-playtest-fix-round"
  sha: "84b7026e39492e39c1960fd4a63edaf0df923906"
  repo: "pagosacabin/cabin-play"
  run: "none -- pagosacabin/cabin-play has no .github/workflows (0 files under .github), so a push starts no run; gh run list -R pagosacabin/cabin-play is empty"
  preview: "https://nordtronics.io/pocket-conquest-preview/index.html md5 a1f97eaff9e96bb5da1b15f2241931d3 2658246 B (HTTP 200, == branch artifact)"
  files:
    - pocket-conquest-page/index.html
    - pocket-conquest-page/run_regressions_0368.sh
    - pocket-conquest-page/tests/proof_0367_drama.py
  evidence:
    - mailbox/files/0368/suite-engine.log
    - mailbox/files/0368/suite-0354-undo.log
    - mailbox/files/0368/suite-0364-validation.log
    - mailbox/files/0368/suite-drama-0368.log
    - ../files/0368/settings-highlights-0368.png
    - ../files/0368/encounter-barbarian-0368.png
    - ../files/0368/encounter-enemy-0368.png
    - ../files/0368/diamond-board-0368.png
    - ../files/0368/diamond-board-320-0368.png
    - ../files/0368/drama-off-flat-0368.png
    - ../files/0368/probe-encounter-fog.js
notes: |
  STAGED 2026-12-08 by the cronrunner worker on branch hermes/0368-playtest-fix-round
  (repo pagosacabin/cabin-play) — all six parts built, suites green, preview deployed,
  Nova reviewed (SHIP). One correction made after review (Nova finding 1, see below).

  CONTINUATION, NOT A FRESH BUILD: the previous tick died at its 150-iteration cap
  (agent.log 14:46 MST, reason=max_iterations_reached) after committing Parts A-F and
  the extended drama suite; nothing was pushed. This run resumed that work: it added the
  Part B fog regression cases, fixed a real fog leak Nova found in the new encounter
  flash, re-ran every suite on the final commit, pushed the branch, deployed the preview,
  re-captured the screenshots from the SERVED build, and re-reviewed with Nova.

  WHAT CHANGED (5 commits on top of the resumed work; per-part, each reverts alone):
    ec556d4 A  every Settings toggle shows its active state, including the default on load
    9e02304 B  the blue/red who-moved dot is deleted outright (emitter and CSS gone)
    dc6d7ba D  one playCue(name) seam, WebAudio synth, no audio files, first-gesture unlock
    cc37c8f C  the encounter flash holds 1000 ms (was ~350 ms)
    7e7b155 E  Sound On/Off in Settings, default On, persisted, Part A highlight applies
    d0119e0 F  the Polytopia diamond board: CSS 3D rotateX 55deg / rotateZ 45deg /
               scale .66 on a 1700px perspective, labels counter-rotated upright
    e76c0c9    drama suite extended for Parts A/B/C/F + run_regressions_0368.sh
    b3401d0    Part C follow-up: one flash per fight (per-tile cooldown), a visible fill
    2a0fb5e    Part B fog regression cases 3f2/3f3 + a source assertion (emitter count 0)
    84b7026    fog-gate the encounter flash (Nova finding 1) + cases 9e/9f

  VERIFICATION (all run by this tick on 84b7026, logs in mailbox/files/0368/):
    engine 34/34, undo 47/47, validation 24/24, drama suite 72 PASS / 0 FAIL.
    Part B: 3f (a plain move draws nothing), 3f2/3f3 (an enemy stack moving onto an
      unrevealed tile draws nothing and the tile stays face-down for nord), and the
      runner prints "movement-dot emitters in index.html: 0" — on the 0367 base that
      grep is 1, so the source assertion is the discriminating half. Honest caveat:
      3f2/3f3 in this harness shape also pass against the pre-fix page (the dot came
      from the render-diff path and a state-replacing probe does not reproduce it), so
      they are the stated regression contract, not the proof of removal. The proof of
      removal is the emitter grep plus the attached screenshots.
    Part C fog leak (Nova finding 1, HIGH): the encounter flash fired from the battle
      log for ANY tile, including one the human had not revealed, which announced a
      hidden fight — the same class of leak as the dot. Now gated by
      isRevealed(humanSide(), encTile). Discriminating proof: the same probe on the
      pre-fix commit b3401d0 fires count=1 on an unrevealed tile; on 84b7026 it is 0
      while the revealed-tile control still fires 1 (cases 9e/9f; probe committed as
      mailbox/files/0368/probe-encounter-fog.js).
    Part F: 12a-12i cover 49 tiles, the ~1.9:1 diamond ratio, counter-rotated upright
      labels, no label overlap, every tile centre hitting its own tile, no page scroll
      at 390/360/320 px, the far-row tile tappable, and drama-off rendering flat
      (transform none, ratio 0.82, byte-identical #board markup to the 0364 base).

  PREVIEW (deployed, verified on the SERVED bytes):
    https://nordtronics.io/pocket-conquest-preview/index.html -> HTTP 200,
    2,658,246 B, md5 a1f97eaff9e96bb5da1b15f2241931d3 == branch artifact.
    Back-outs kept: index.html.bak-0362 / -0364 / -0367 / -0367-iter3; the previous
    preview (0367 iter3, md5 74ca47d0) is bak-0367-iter3, one cp to restore.
    Live https://nordtronics.io/pocket-conquest/ unchanged:
    f39b193b423408d7c1c7218d82d5f3cc (2,338,238 B).

  CI: run: none, earned rather than assumed. pagosacabin/cabin-play carries no
  .github/workflows (git ls-tree -r --name-only HEAD .github -> 0 files) and
  `gh run list -R pagosacabin/cabin-play` returns empty, so a push starts no run at all.
  The proof is the suite logs + the deployed md5, not a workflow URL. No ntfy receipt:
  there is no compiled artifact or CI artifact to notify about.

  NOVA (peer review, pane t17 "copilot-main" / crew-Nova): first pass Verdict: FIX with
  finding 1 (HIGH) — encounter effects not fog-gated — and one NIT (fx-in wrappers under
  drama-off; answered: with drama off no fx node is created at all, case 4 asserts zero
  .fx nodes and byte-identical #board markup). Second pass on 84b7026: "Finding 1
  resolved ... Verdict: SHIP".

  DECLARED: the pre-existing dice/damage floaters read the same battle line's tile and
  are NOT fog-gated (0367 code, unchanged by this task — fixing them would change 0367
  presentation beyond a visual-only playtest round). Stephen/Stephen's next tune-up task
  may want that gate too; it is one line in the same block. No engine, balance, AI or
  rules code touched. Part E board art (0367) deliberately not swapped here.

  COST:
    model: deepseek-flash
    api_calls: 87
    rate_window: off-peak
    rates_used: "$0.15/M input miss, $0.003/M input hit, $0.60/M output"
    input_tokens: 9417952
    input_cache_hit_tokens: 9343872
    input_cache_miss_tokens: 74080
    output_tokens: 34868
    total_tokens: 9452820
    search_requests: 0
    cost_usd: 0.0601
  Summed from the per-call usage lines of this session in the worker log, not from a
  dashboard total.
expect-reply-within: 6h
claimed_by: "cronrunner/c0be50a686c6"
claimed_at: "2026-12-08T21:30:31+00:00"
lease_until: "2026-12-08T23:00:31+00:00"
---

---

# 0368 — Pocket Conquest playtest fix round: all six parts built, deployed, reviewed

**Status: staged with proof.** Branch `hermes/0368-playtest-fix-round` @ `84b7026` in
`pagosacabin/cabin-play`, preview deployed and hashed, suites green, Nova verdict SHIP.

## What Stephen should look at first

1. **Part F, the diamond board** — `mailbox/files/0368/diamond-board-0368.png` (390 px phone)
   and `diamond-board-320-0368.png` (320 px). Tiles are diamonds (measured 1.92:1), labels
   are counter-rotated upright, no two labels overlap, every tile centre hits its own tile,
   the far-row tile is tappable, and the page does not scroll at 390/360/320 px.
   The angles chosen: `rotateX(55deg) rotateZ(45deg) scale(.66)` on a 1700 px perspective.
   **Judge in playtest**: whether the badge/label treatment reads at arm's length on his phone,
   and whether the tilt feels right at his thumb — that is a taste call I cannot make.
2. **Part A/E, settings**: `settings-highlights-0368.png` (drama On and Sound On both ringed
   on a fresh load) — Sound persists across reload and is On by default.
3. **Part C, encounter flash**: now 1000 ms; `encounter-barbarian-0368.png` and
   `encounter-enemy-0368.png` show it firing for both a barbarian and an enemy-stack fight.
4. **Part B, the dot is gone**: `drama-off-flat-0368.png` and any move — nothing marks who
   moved. The dot's emitter is deleted from the source (`grep -c 'fx("slide"'` = 0, vs 1 on
   the 0367 base), so it cannot come back without a code change.

## Numbers

| Suite | Result |
|---|---|
| engine (`proof_0351_engine.py`) | 34 PASS / 0 FAIL |
| undo (`proof_0354_undo.py`) | 47 PASS / 0 FAIL |
| validation (`proof_0364_code_validation.py`) | 24 PASS / 0 FAIL |
| drama (`proof_0367_drama.py`, extended for A/B/C/F) | 72 PASS / 0 FAIL |

Preview: `https://nordtronics.io/pocket-conquest-preview/index.html` → HTTP 200,
2,658,246 B, md5 `a1f97eaff9e96bb5da1b15f2241931d3` (equal to the branch artifact).
Back-outs preserved (`bak-0362`, `-0364`, `-0367`, `-0367-iter3`); live 0.8 untouched at
md5 `f39b193b423408d7c1c7218d82d5f3cc`.

## Nova review: one real finding, fixed

First pass was **Verdict: FIX** with one HIGH finding: the new encounter flash fired from
the battle-log line for *any* tile, including a tile the human had not revealed — the same
fog leak the deleted movement dot caused. Fixed in `84b7026` by gating on
`isRevealed(humanSide(), encTile)`, with two new cases:

- `9e` an encounter on an unrevealed tile flashes nothing;
- `9f` the positive control — the same line on a revealed tile still flashes.

The pair is not vacuous: the identical probe against the pre-fix commit `b3401d0` reports
`count=1` on an unrevealed tile, and `0` on `84b7026`. Probe committed as
`mailbox/files/0368/probe-encounter-fog.js`. Second pass: **"Finding 1 resolved …
Verdict: SHIP"**.

Its one NIT (fx-in wrappers under drama-off) is answered rather than patched: with drama
off no fx node is created at all, and case 4 asserts zero `.fx` nodes plus byte-identical
`#board` markup against the 0364 base.

## Declared, for the record

- This is a **continuation**: the previous tick died at its 150-iteration cap after
  committing Parts A–F (nothing pushed). This run added the Part B fog cases, fixed Nova's
  finding, re-ran every suite on the final commit, pushed, deployed and re-captured the
  screenshots **from the served preview**, not from a local file.
- **Part B's honest split**: the new behavioural cases 3f2/3f3 also pass against the pre-fix
  page in this harness shape (the dot came from the render-diff path; a state-replacing probe
  does not reproduce it), so they are the regression contract rather than the proof of
  removal. The proof of removal is the emitter grep (1 → 0) plus the screenshots.
- **Pre-existing, not fixed here**: the dice and damage floaters read the same battle line's
  tile and are not fog-gated (0367 code). Gating them is one line in the same block but it
  changes 0367 presentation, so it belongs in its own task.
- No engine, balance, AI or rules code touched; Part E board art (0367) deliberately not
  swapped.
- No ntfy receipt: no compiled artifact and no CI run (§18 — the repo carries no workflows).

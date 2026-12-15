---
task_id: "0364"
status: verified
iteration: 2
expect-reply-within: 6h
proof:
  repository: pagosacabin/cabin-play
  branch: hermes/0364-review-upgrades
  sha: 4e10cee270b4869f0106ef907f1f0b3235dcff7f
  base: 0cfeacb11ed86e19ce92246f7b2f5084507f89b4
  run: none
  run_reason: >-
    cabin-play carries no CI at all: `ls -a .github` in the worktree returns
    "No such file or directory" -- the repo has no `.github` directory, so there
    is no workflow, no trigger list and no branch allow-list to miss. There is
    nothing to run and no green run to cite; the proof is the branch tip above,
    the four suite logs below, and the served-bytes md5s.
  files:
    - .gitignore
    - pocket-conquest-page/index.html
    - pocket-conquest-page/README.md
    - pocket-conquest-page/art/board-backdrop.webp
    - pocket-conquest-page/art/emblem-phoenix.webp
    - pocket-conquest-page/art/emblem-wolf.webp
    - pocket-conquest-page/art/fall-emberhold.webp
    - pocket-conquest-page/art/tile-camp.webp
    - pocket-conquest-page/art/tile-town.webp
    - pocket-conquest-page/art/tile-treasure.webp
    - pocket-conquest-page/run_regressions_0361.sh
    - pocket-conquest-page/run_regressions_i2.sh
    - pocket-conquest-page/tests/  (18 scripts moved here; + proof_0364_code_validation.py)
  tests:
    engine: 34 PASS / 0 FAIL
    undo: 47 PASS / 0 FAIL
    0332_archetypes: 15 PASS / 2 FAIL (both pre-existing on 0362, see notes)
    code_validation_0364: 24 PASS / 0 FAIL
  preview:
    url: https://nordtronics.io/pocket-conquest-preview/
    md5: 60afe2e6365b89d35e2e6ca131724910
    bytes: 2615015
    verified_over_https: true
    backout_file: index.html.bak-0362
    backout_md5: 923e3aa59be7f1531ceb9caf02ad10b9
    previous_md5: 923e3aa59be7f1531ceb9caf02ad10b9
    live_0_8_md5_unchanged: f39b193b423408d7c1c7218d82d5f3cc
  art_md5:
    tile-treasure.webp: c00dd88aa5d22bfa58f7cb9b1ab71112
    tile-camp.webp: 9aa4665092dc6b06d3c52bf399f19548
    tile-town.webp: 9a32e43608cbf7aa7773710cd17b1d33
    emblem-phoenix.webp: 3c981f294a9e544c246957f699a11856
    emblem-wolf.webp: bcfe849106ab341df2630654150b96cd
    board-backdrop.webp: 0443d07a92113f31e76f98f11cc660de
    fall-emberhold.webp: ae03411e30b7db92789c29396425e829
  nova:
    verdict: SHIP
    passes: 2
    first: "FIX @ 87b4bd3: 2 MAJOR (winner, unbounded counts) + 1 MINOR (runner base path)"
    second: "SHIP @ 4e10cee: no findings; MINOR answered, not patched"
  ntfy: none
  ntfy_reason: >-
    no compiled artifact -- a single static page deployed by scp and verified by
    md5 over HTTPS, so the build-receipt topic has nothing to carry.
  evidence:
    - mailbox/files/0364/suite-engine.log
    - mailbox/files/0364/suite-0354-undo.log
    - mailbox/files/0364/suite-0332.log
    - mailbox/files/0364/suite-0332-0362base-control.log
    - mailbox/files/0364/suite-0364-validation.log
    - mailbox/files/0364/art-md5.txt
    - mailbox/files/0364/page-md5.txt
    - mailbox/files/0364/preview-splash-0364.png
    - mailbox/files/0364/preview-board-0364.png
notes: |
  STAGED on branch hermes/0364-review-upgrades, tip 4e10cee (pushed, verified with
  `git ls-remote --heads origin`). Parts A, B and C all land on that one branch, in
  four commits (hygiene 539e04f, validation 4f81eab, README ae5e828, art 87b4bd3)
  plus the Nova-fix commit 4e10cee, so any part can be reverted on its own.

  PART A: 18 proof/verify/screens scripts moved `pocket-conquest-page/*.py` ->
  `pocket-conquest-page/tests/` with `git mv` (rename-only, R100 in the diff); both
  runners cd to their own directory, take repo-relative script paths, claim two
  distinct free ports from the kernel at runtime, and keep the comparison-base
  worktree as a single variable at the top (`PC_BASE_PAGE_DIR`, default
  /home/astroboy/wt/0354/pocket-conquest-page, allowed by spec item 3) that now
  fails loudly (exit 2) instead of serving an empty directory. `proof-logs/` is in
  the root .gitignore and its 20 tracked files were `git rm --cached` (directory
  kept on disk; `git check-ignore -v` confirms the rule).

  decodeState() hardening, all behaviour-preserving for valid codes: board shape
  must be an integer 4..12 in both axes (a crafted 10000x10000 code is rejected in
  ~2 ms with the friendly "Pocket Conquest plays boards from 4 to 12 columns and
  rows" error, and so is a shape inferred from out-of-range tile ids); tile owner
  whitelisted; gold clamped 0..9999; treasure kind whitelisted to gold/armies/relic
  (bonus to attack/defense/null); winner whitelisted to nord/ember; ply a positive
  integer; per-tile armies/acquiredPly/militia/barbarians clamped. Proof
  `tests/proof_0364_code_validation.py` covers all of it, 24 checks, including a
  byte-identical round trip for a valid PC3 (7x7) and a legacy PC1 (6x5) code.

  PART B: staged README committed at pocket-conquest-page/README.md, md5
  4570732415b27de7bfe1079126285ea7 as staged; three lines adjusted against the
  post-A layout -- the layout block now shows tests/ (and proof-logs/ as generated
  and gitignored), the Testing command is `python3 tests/proof_0351_engine.py`, and
  the runner paragraph states the runtime ports and PC_BASE_PAGE_DIR.

  PART C: the seven staged .webp files fetched from
  https://nordtronics.io/art-staging-0364/, all seven md5s matched the spec before
  use, copied into art/ and re-embedded in index.html as base64 in the same slots
  (9 slots: the two emblems appear twice, as emblem and as banner frame). The three
  files not in the staged set (splash, splash-alt, fall-frosthold) are untouched.
  Verified on the SERVED bytes: each new payload's md5 equals its art file's md5
  (1 slot per tile/backdrop/fall, 2 per emblem), and the deployed page md5 matches
  the branch artifact byte for byte.

  DEPLOY: preview only. Previous preview (md5 923e3aa5, the 0362 build) copied
  to index.html.bak-0362 with `sudo cp -p` BEFORE the install, then
  `install -o www-data -g www-data -m 0644`. Served and hashed:
  https://nordtronics.io/pocket-conquest-preview/index.html -> HTTP 200,
  2,615,015 B, md5 60afe2e6365b89d35e2e6ca131724910 (== branch artifact).
  Back-out is one step: re-install index.html.bak-0362 (md5 923e3aa5...).
  Live https://nordtronics.io/pocket-conquest/ still f39b193b423408d7c1c7218d82d5f3cc
  (2,338,238 B): 0.8 untouched.

  REGRESSIONS: engine 34/34, undo 47/47, new validation proof 24/24. 0332 reports
  15 PASS / 2 FAIL, and BOTH failures are pre-existing on the base revision, proven
  by a control run of the same harness against the 0362 page: the control log is
  byte-identical to the branch log (md5 731dde3ca0a42a5f96776f2e3f95ed4b for both),
  same two failures, same figures (conqueror identity tech 0.0%, economist 50.0%
  vs the 55.0% 0331 baseline, pooled 69%). 0361's own staged reply already recorded
  the conqueror failure as pre-existing; 0364 changes no AI, engine or balance code
  (`git diff --stat 0cfeacb..HEAD` touches only art payloads and decodeState inside
  index.html, plus hygiene/README/tests).

  DECLARED CORRECTION to the spec (owner whitelist): item 4 says "anything else
  decodes as neutral". The engine writes `null` for an unowned tile and `"neutral"`
  for a town, so treating "anything else" as neutral would repaint every unowned
  tile on every valid code and break the round trip. Built to the code: null is
  preserved, unknown strings decode as neutral. Declared rather than asked, because
  the same item also says "behaviour-preserving for every valid code".

  NOVA REVIEW: first pass FIX at 87b4bd3 with two MAJORs -- `slim.winner` unwritten
  (any string reached the banner, which indexes FACTION by it) and numeric fields
  unbounded/sign-permissive -- both fixed in 4e10cee with the 4b proof cases; the
  MINOR (absolute comparison-base default) is answered rather than patched, since
  spec item 3 explicitly allows that path to stay as one overridable variable, and
  the runners now fail loudly if it does not resolve. Second pass: no findings,
  verdict SHIP.

  DEVIATIONS: (1) the owner-null correction above; (2) the treasure `bonus` is also
  whitelisted (attack/defense/null), one step past the spec's kind-only wording;
  (3) the hygiene commit also touched the two runners' path/port handling, which is
  Part A item 3's own scope; (4) cost is `unknown` -- this tick exposes no per-call
  DeepSeek usage object, so token and cost fields cannot be stated as usage.

  NOT DONE, deliberately: Stephen's playtest is the final gate (criterion 6); keep or
  back out is his call, not a merge instruction here. No index.html split, no build
  step, no engine/AI/balance change.
claimed_by: "cronrunner/c0be50a686c6"
claimed_at: "2026-12-08T15:45:40+00:00"
lease_until: "2026-12-08T17:15:40+00:00"
---

# 0364 — Review upgrades: repo hygiene, decodeState hardening, README, art refresh (one branch, back-out-able)

## Assignment

- Hermes: build all three parts on one branch off 0362, run regressions,
  deploy to preview, stage proof. Fast route is fine; deep only if a
  regression fight needs it.
- Nova: peer review. Part A touches `decodeState`, which parses external
  pasted input — review it with the locked-lane input-validation eye
  (bounds-checked inputs, fail-closed on malformed codes). Rest is open
  lane generic review.
- Juno: independent verification (branch SHA vs origin, preview md5,
  regression rerun, art file md5s) before close. Stephen playtests the
  preview and decides keep or back out — his verdict is the final gate.

## Context

Stephen received an external review of the Pocket Conquest repo
(`pocket-conquest-review.md`, Dec 8) and accepted its recommendations
with one condition, in his words: test them, and be able to "back out of
the content if we want to and then merge it back in if we need to." Juno
vetted every claim against the code and the art files before filing;
this spec carries only what survived vetting.

Verified facts the spec rests on (Juno, Dec 8, branch
`hermes/0362-advanced-hard` @ `0cfeacb11ed86e19ce92246f7b2f5084507f89b4`):

- `index.html` is 2,483,978 bytes, of which 85% is 12 embedded base64
  images; code+CSS+SVG ≈ 370 KB. The single-file design is load-bearing
  (file:// play, one-file md5-verified deploy). **Splitting index.html is
  explicitly OUT of scope** — deferred post-1.0 by Stephen's review
  acceptance.
- 17 `proof_*.py`/`verify_*.py` scripts plus `screens_0351.py` sit in
  the `pocket-conquest-page/` root; `proof-logs/` output is committed;
  `run_regressions_0361.sh` hardcodes ports 8995/8996 and
  laptop-absolute paths.
- `decodeState()` already rejects bad prefixes, requires tiles/gold,
  copies only known tile IDs, and clamps spent counts. The real gaps:
  board shape from a code is not bounds-checked (`cols: 10000` would
  make `newState` try to build a giant board), tile `owner` strings are
  not whitelisted, gold amounts are not bounded, treasure `kind` is not
  validated.
- No README in `pocket-conquest-page/` or the cabin-play root (bridge
  has one). Juno drafted one; staged with the art (below).
- Art: all 10 assets are opaque RGB (no alpha). `tile-treasure` is 3/4
  isometric against two overhead tiles; `board-backdrop` carries a
  baked-in ~14×14 dashed grid that misaligns with the 6×5/7×7 game
  grid; phoenix wingtips cross the emblem rim while the wolf is
  contained. Juno generated replacement candidates and post-processed
  them (alpha on emblems, feathered tile edges); Stephen accepts them
  sight-unseen for preview testing and will judge them in play.

Staged inputs (VPS, fetch by URL; md5s are the integrity check):

Base: `https://nordtronics.io/art-staging-0364/`

- `tile-treasure.webp` — `c00dd88aa5d22bfa58f7cb9b1ab71112` (overhead redo, feathered)
- `tile-camp.webp` — `9aa4665092dc6b06d3c52bf399f19548` (same art, feathered edges)
- `tile-town.webp` — `9a32e43608cbf7aa7773710cd17b1d33` (same art, feathered edges)
- `emblem-phoenix.webp` — `3c981f294a9e544c246957f699a11856` (phoenix contained in rim, transparent corners)
- `emblem-wolf.webp` — `bcfe849106ab341df2630654150b96cd` (same art, transparent corners)
- `board-backdrop.webp` — `0443d07a92113f31e76f98f11cc660de` (grid removed, softened, smaller compass)
- `fall-emberhold.webp` — `ae03411e30b7db92789c29396425e829` (ice conquers fire)
- `README.md` — `4570732415b27de7bfe1079126285ea7`

## Task

One branch: `hermes/0364-review-upgrades`, based on
`hermes/0362-advanced-hard` @ `0cfeacb`. All three parts land on this
branch; the branch point is the back-out point.

**Part A — hygiene + validation hardening**

1. Move `proof_*.py`, `verify_*.py`, `screens_0351.py` from
   `pocket-conquest-page/` root into `pocket-conquest-page/tests/`.
   Update `run_regressions_0361.sh` and `run_regressions_i2.sh` paths to
   match. No pytest rewrite — move only.
2. Add `proof-logs/` to `.gitignore` (repo root or page dir, whichever
   the repo convention prefers) and `git rm --cached` the tracked logs
   so they stop being committed. Keep the directory on disk.
3. Dynamic ports in both regression runners: pick free ports at runtime
   (e.g. bind port 0 via python to claim one, or scan for a free port)
   instead of hardcoded 8995/8996. Replace laptop-absolute paths with
   paths relative to the script/repo where the runner allows; where a
   comparison-base worktree path is genuinely needed, keep it but make
   it a single overridable variable at the top.
4. `decodeState()` hardening, behavior-preserving for every valid code:
   - Clamp/reject board shape: cols and rows each within 4–12; a code
     outside that fails with the existing friendly error style.
   - Whitelist tile owner to `ember` / `nord` / `neutral`; anything
     else decodes as `neutral`.
   - Bound gold values to 0–9999 (clamp).
   - Whitelist treasure kind to the kinds the engine itself produces;
     unknown kind decodes as no treasure.
   - Add a proof (`tests/proof_0364_code_validation.py`) covering:
     giant-shape code rejected without hanging, unknown owner → neutral,
     negative/huge gold clamped, unknown treasure kind dropped, and a
     valid current code still round-trips identically.

**Part B — README**

5. Commit the staged `README.md` at `pocket-conquest-page/README.md`
   (fetch from staging, verify md5). Adjust only if a path or command in
   it is wrong against the post-Part-A layout (tests/ move) — flag any
   such adjustment in the staged reply.

**Part C — art swap**

6. Fetch the seven staged `.webp` files, verify md5s, replace the
   same-named files in `pocket-conquest-page/art/`, and re-embed them
   into `index.html` exactly the way the current art is embedded
   (base64 data URIs, same slots). No other page changes in this part.
7. Run the full regression suite against the new page (0361 suite +
   the new 0364 validation proof). All green or stop and report.
8. Deploy to preview (`/pocket-conquest-preview/`). Before overwriting,
   preserve the current 0362 preview file as the back-out copy
   (`index.html.bak-0362` pattern — refresh it to the exact file now
   serving). Report the new preview md5 and the back-out file's md5.

## Success criteria

- Branch `hermes/0364-review-upgrades` on origin, based on `0cfeacb`,
  containing Parts A+B+C and nothing else (no engine/AI/difficulty
  changes; the only behavior change is malformed-code handling).
- `pocket-conquest-page/` root holds no `proof_*.py`/`verify_*.py`;
  runners work from `tests/` with dynamically chosen ports;
  `proof-logs/` untracked and gitignored.
- `proof_0364_code_validation.py` passes all five cases above; the
  0361 regression suite passes against the new page.
- Preview serves the new art build; reported md5 matches the deployed
  file; back-out copy of the 0362 preview exists on the server.
- README present at `pocket-conquest-page/README.md`, md5 matches the
  staged file (or deviations flagged).
- Nova review staged: SHIP, or findings fixed in a follow-up iteration
  on this same branch.

## Constraints

- No `index.html` module split, no build step, no engine/AI/balance
  changes. Stephen's 0362 difficulty playtest must stay valid against
  this build.
- Live 0.8 untouched. Preview only.
- Back-out must remain one step: redeploy the preserved 0362 preview
  file. Do not delete or overwrite the back-out copy.
- Art files come only from the staging URLs with md5 verification; if
  an md5 mismatches, stop that part and report — do not substitute.
- Commit in logical slices (hygiene / validation / README / art) so any
  one part can be reverted alone if Stephen wants a partial back-out.

## Proof

- Branch name + tip SHA (Juno checks against origin).
- Regression results: suite names with PASS/FAIL counts, including
  `proof_0364_code_validation.py` case-by-case.
- Preview URL + md5 of deployed `index.html`; md5 of the back-out copy.
- Art md5s as committed in `art/` (must match staging md5s above).
- Nova verdict (SHIP/FIX) with findings if any.

## Reply format

Staged reply with: branch + tip SHA, per-part summary (A/B/C), test
results with counts, preview md5 + back-out md5, Nova verdict, and any
deviation from this spec named plainly. Stephen playtests the preview
after Juno verifies; keep/back-out is his call, not a merge instruction
in this task.

---

## Reply — STAGED (branch tip 4e10cee, preview md5 60afe2e6)

One branch, five commits, three parts, back-out one step. Numbers first, then what
each part did, then what did not.

### Numbers

| suite | result |
|---|---|
| engine (`tests/proof_0351_engine.py`) | 34 PASS / 0 FAIL |
| undo (`tests/proof_0354_undo.py`) | 47 PASS / 0 FAIL |
| code validation (`tests/proof_0364_code_validation.py`, new) | 24 PASS / 0 FAIL |
| 0332 archetypes | 15 PASS / 2 FAIL — **both pre-existing on 0362**, see below |

0332's two failures are not this branch's: the same harness on the 0362 page
(0cfeacb) produces a byte-identical log — same two failures, same figures
(conqueror identity tech 0.0% [firsts all `siege`]; economist 50.0% vs the 55.0%
baseline; pooled Advanced-vs-Normal 69%). Both logs hash
`731dde3ca0a42a5f96776f2e3f95ed4b`. 0361's staged reply recorded the conqueror
failure as pre-existing when it landed; this branch touches no AI, engine or
balance code at all — the only index.html changes are the embedded art payloads
and `decodeState`.

### Part A — hygiene and validation

- 18 scripts moved `pocket-conquest-page/` → `pocket-conquest-page/tests/`
  (`git mv`, rename-only: R100 for every file).
- Runners: cd to their own directory, repo-relative script paths, two distinct
  free ports claimed from the kernel at run time (a single python call binds both
  and prints them, so they cannot collide with each other), comparison base as one
  `PC_BASE_PAGE_DIR` variable at the top, and an exit-2 guard if it does not
  resolve. Verified by running both end to end.
- `proof-logs/` added to the root `.gitignore` and `git rm --cached` for its 20
  tracked files; the directory stays on disk.
- `decodeState()` (pasted codes are untrusted input):
  - board shape must be an integer 4..12 per axis — a 10000×10000 code is refused
    in ~2 ms with "That code asks for a 10000x10000 board; Pocket Conquest plays
    boards from 4 to 12 columns and rows." (pre-fix, that code reaches `newState`);
    a shape inferred from out-of-range tile ids is refused the same way;
  - owner whitelisted (nord/ember/neutral, plus the engine's own `null` for an
    unowned tile — see the correction below);
  - gold clamped 0..9999; treasure kind whitelisted to gold/armies/relic, bonus to
    attack/defense/null; winner whitelisted to nord/ember; ply a positive integer;
    per-tile armies/militia/barbarians/acquiredPly clamped.
- New proof `tests/proof_0364_code_validation.py`: 24 checks over the giant-shape
  refusal (named and inferred), owner/treasure/winner whitelists, gold and count
  clamps, and a byte-identical round trip for a valid PC3 7×7 code and a legacy
  PC1 6×5 code.

### Part B — README

Committed at `pocket-conquest-page/README.md` (staged md5 4570732415b27de7bfe1079126285ea7).
Three places adjusted for the post-A layout: the repository-layout block now shows
`tests/` and marks `proof-logs/` as generated and gitignored; the Testing command
is `python3 tests/proof_0351_engine.py`; the runner paragraph states the runtime
ports and `PC_BASE_PAGE_DIR`. Nothing else was changed in it.

### Part C — art

Seven staged files fetched from `https://nordtronics.io/art-staging-0364/`, all
seven md5s matched the spec before use, copied into `art/` and re-embedded in
`index.html` as base64 in the same slots (9 slots — the two emblems are embedded
twice, as emblem and as banner frame). The three assets not in the staged set
(splash, splash-alt, fall-frosthold) are untouched. Verified on the served bytes:
every new payload's md5 equals its art file's md5, and the deployed page md5 equals
the branch artifact.

| asset | md5 as committed |
|---|---|
| tile-treasure.webp | c00dd88aa5d22bfa58f7cb9b1ab71112 |
| tile-camp.webp | 9aa4665092dc6b06d3c52bf399f19548 |
| tile-town.webp | 9a32e43608cbf7aa7773710cd17b1d33 |
| emblem-phoenix.webp | 3c981f294a9e544c246957f699a11856 |
| emblem-wolf.webp | bcfe849106ab341df2630654150b96cd |
| board-backdrop.webp | 0443d07a92113f31e76f98f11cc660de |
| fall-emberhold.webp | ae03411e30b7db92789c29396425e829 |

### Preview and back-out

- Preview: HTTP 200, 2,615,015 B, md5 `60afe2e6365b89d35e2e6ca131724910`.
- Back-out copy refreshed before the install: `index.html.bak-0362`, md5
  `923e3aa59be7f1531ceb9caf02ad10b9` (the exact file that was serving).
- Live 0.8 untouched: `f39b193b423408d7c1c7218d82d5f3cc`, 2,338,238 B.

### Nova

Two passes on the branch (pane t17): first `FIX` at 87b4bd3 with two MAJORs —
`slim.winner` not whitelisted (a crafted string reached the banner, which indexes
`FACTION` by it) and numeric fields unbounded/sign-permissive — plus one MINOR on
the absolute comparison-base default. Both MAJORs fixed in 4e10cee, with proof
cases 4b; the MINOR is answered rather than patched (spec item 3 explicitly allows
that path as one overridable variable, and the runners now exit 2 if it does not
resolve). Second pass: **no findings, Verdict: SHIP**.

### Declared corrections and deviations

1. **Owner whitelist wording.** The spec says "anything else decodes as neutral".
   The engine writes `null` for an unowned tile, so "anything else -> neutral"
   would repaint every unowned tile on every valid code and break the round trip.
   Built to the code: `null` preserved, unknown strings -> neutral. The same item
   requires behaviour preservation for every valid code.
2. The treasure `bonus` is whitelisted too (attack/defense/null), one step past the
   spec's kind-only wording.
3. The hygiene commit also carries the runners' path/port change, which is Part A
   item 3's own scope.
4. Cost: **unknown** — this tick exposes no per-call DeepSeek usage object, so the
   token/cost fields cannot be stated as API usage rather than an estimate.

### Not done, deliberately

Stephen's playtest is the final gate (criterion 6): the build is on the preview and
this reply says plainly that it is ready to play. Keep or back out is his call, not
a merge instruction here. No `index.html` split, no build step, no engine/AI/balance
change.

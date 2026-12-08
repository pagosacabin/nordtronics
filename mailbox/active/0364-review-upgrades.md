---
task_id: "0364"
status: in_progress
iteration: 2
proof: []
expect-reply-within: 6h
notes: ""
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

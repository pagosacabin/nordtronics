---
task_id: "0370"
status: verified
iteration: 2
proof:
  branch: "hermes/0370-advanced-nova-fixes"
  sha: "d72ddb2f0579c3081ff1f8b3abaa51ffecbc27a8"
  base: "6b05f308d95d1a9fbc794e733d815b718fc2217b"
  repo: "pagosacabin/cabin-play"
  sha_verified: >-
    git ls-remote --heads git@github.com:pagosacabin/cabin-play.git
    refs/heads/hermes/0370-advanced-nova-fixes -> d72ddb2f0579c3081ff1f8b3abaa51ffecbc27a8,
    re-read at staging time and equal to the worktree HEAD. Base 6b05f30 is 0369's
    tip and an ancestor of the branch (one commit, d72ddb2).
  run: "none"
  run_reason: >-
    cabin-play has no CI. `git ls-tree -r --name-only d72ddb2 | grep -c '^\.github/'` -> 0
    and the same on origin/main -> 0; `gh run list -R pagosacabin/cabin-play --limit 5
    --json databaseId,headBranch,conclusion` -> [] (0 runs, ever). Every check below was
    run by hand against this SHA.
  files:
    - pocket-conquest-page/index.html
    - pocket-conquest-page/tests/proof_0370_advanced_fixes.py
  diffstat: "index.html 16 insertions / 2 deletions in 3 hunks; tests/proof_0370_advanced_fixes.py 174 insertions"
  evidence:
    - ../files/0370/suite-0370-fixes.log
    - ../files/0370/negative-control-0369.log
    - ../files/0370/suite-engine.log
    - ../files/0370/suite-0354-undo.log
    - ../files/0370/suite-0364-validation.log
    - ../files/0370/suite-drama-0368.log
    - ../files/0370/suite-board-0369.log
    - ../files/0370/remeasure-0370.log
    - ../files/0370/nova-review-0370.txt
  deploy:
    preview_url: "https://nordtronics.io/pocket-conquest-preview/index.html"
    preview_md5: "dc555be9d50759626fba1b4313b91603"
    preview_bytes: 2684872
    preview_on_disk_md5: "dc555be9d50759626fba1b4313b91603"
    branch_artifact_md5: "dc555be9d50759626fba1b4313b91603"
    backouts_kept: 10
    live_08_md5: "f39b193b423408d7c1c7218d82d5f3cc"
    live_08_unchanged: true
  review: "Nova (Copilot t17), one pass at d72ddb2: SHIP, no findings (transcript ../files/0370/nova-review-0370.txt)"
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
  rates_used: "$0.15/M input miss, $0.003/M input hit, $0.60/M output (off-peak DeepSeek flash as published 2026-09-25)"
  cost_usd: unknown
  cost_note: "This harness does not expose per-call usage objects to the worker; reported as unknown rather than estimated."
notes: |
  STAGED. Branch hermes/0370-advanced-nova-fixes is on origin at d72ddb2 (one commit off
  0369's tip 6b05f30), both MAJORs fixed and pinned, 230 suite cases pass at the tip, the
  pre-fix build fails both new cases, preview serves the fixed bytes, live 0.8 untouched,
  Nova SHIP.

  WHO DID WHAT. The fix, the test file and the commit are the 16:43 tick's work; that tick
  ran the suites, the sweep and the deploy but ran out of time before writing the reply. This
  tick resumed the claim (iteration stays 2, no re-claim) and re-verified everything itself on
  the same tree: it re-ran all six suites at d72ddb2, re-ran the negative control on 6b05f30,
  re-read the branch tip on origin, re-read the preview over HTTPS *and* on the host disk, and
  read Nova's verdict out of her pane. The re-measure sweep is the one artifact carried over
  from the earlier run — its log is committed as ../files/0370/remeasure-0370.log and its
  thin-attack figure is corroborated by this tick's own F1 run (see below).

  FIX 1 — town strike respects minRatio. index.html:6424-6432. The 0332 strike pass gated on
  expected value alone, so a town that had grown past militia 1 could still be hit under
  minRatio (1.5x) times its defence. The pass now returns early for any non-capital target
  whose force is below minRatio x defence, with the militia-1 opening grab (town, defence <= 1,
  ply <= 6) the only exception — the same exception the generic assault path already carries.

  FIX 2 — EV evaluates the sent force. index.html:6472-6482 and 6511. aimStack modelled
  `myCount` and dispatched `garrisonCount(...)`, which differ by one for a garrisoning
  archetype leaving an owned town. The stack now computes `send = garrisonCount(...)` before
  the loop, feeds `send` into advOdds/EV and the ratio gate, and dispatches exactly `send`.

  TESTS. tests/proof_0370_advanced_fixes.py (new, 174 lines):
    F1 across 80 seeded Advanced games, no assault launched under minRatio x defence from the
       gated assault/strike paths, militia-1 grab / capital kill / end-of-ply town growth the
       only exemptions -> PASS [assaults=1054, gated-thin=[]].
    F2 for the garrisoning archetype, the count entering the EV model equals the count
       dispatched -> PASS [forces=[6] sent=6 garrison=6].
    Z  no page errors.
  Negative control, same file against the pre-fix 0369 build (6b05f30): F1 FAIL (3 thin
  assaults under the ratio, all stacked on the strike path) and F2 FAIL (modelled 7, sent 6);
  exit 1. So the cases discriminate rather than merely passing.

  SUITES at d72ddb2, all re-run by this tick: engine 34, undo 47, validation 24, drama 72,
  board 50, 0370-fixes 3 = 230 PASS / 0 FAIL. The undo suite's case 3b (the one that was
  layout-flaky for the earlier tick) passed here on the first run.

  RE-MEASURE vs 0362's declared baseline (all cells 80 games):
    mirror pooled (Advanced new vs old)   0362 58.7%  ->  0370 59.5% (94/158)    +0.8 pts
      fog on 56.4%, fog off 62.5%
    tier separation vs Normal, fog on     0362 72.0%  ->  0370 73.8% (59/21)     +1.8 pts
    tier separation vs Normal, fog off    (not declared in 0362)  57.5% (46/34)
    thin attacks                          0362  5.3%  ->  0370  4.5% (49/1086)   -0.8 pts
  Nothing moved more than 5 points, so no swing triggers the task's own flag rule. Two cells
  are worth Stephen's eye anyway, and neither is a regression this task could have caused:
    (a) tier separation is 16 points softer with fog OFF than with fog ON (57.5% vs 73.8%),
        and inside that fog-off block the economist inverts (Advanced 7 / Normal 13 = 35.0%)
        while conqueror only manages 55.0%. Fog-on is the mode Stephen plays and it improved.
    (b) thin attacks improved slightly overall but the F1 run counts 14 thin assaults per 80
        games arriving through the *logistics two-step* path (index.html ~6619), which moves a
        stack to an intermediate tile and then assaults from there without re-running the
        ratio gate. That path is pre-existing, is not one of the two 0362 MAJORs, and was not
        touched here — it is reported, not fixed, as the task's constraint requires. It is a
        clean candidate for the next task.

  DEPLOY. Preview https://nordtronics.io/pocket-conquest-preview/index.html -> HTTP 200,
  2,684,872 B, md5 dc555be9d50759626fba1b4313b91603. That md5 equals the branch artifact at
  d72ddb2 and equals the file on the host (deploy@89.117.21.105:
  /var/www/nordtronics/pocket-conquest-preview/index.html), so the served page is the
  reviewed bytes. Ten back-outs are kept beside it (0359, 0361, 0362, 0364, 0367, 0367-iter3,
  0368, 0369, 0369-iter2, 0369-iter3 — the last of which is the pre-0370 build). Live 0.8
  https://nordtronics.io/pocket-conquest/ is unchanged at md5
  f39b193b423408d7c1c7218d82d5f3cc, identical to the value 0369 recorded and to the host copy.

  NO RETUNE was made: index.html differs by 16 added / 2 removed lines in three hunks, all
  inside the two functions above. No balance constant, rule string or Normal/Noob code path
  changed.

  WHAT TO WATCH IN THE SPOT-CHECK: the Advanced bot should now decline towns it cannot take at
  1.5x unless it is the opening militia grab — if it suddenly looks passive in the first six
  plies on a town-heavy map, that is the gate being slightly too strict, not a crash. Everything
  else (difficulty, reactive pressure, 49-stack races) measures at least as strong as the build
  Stephen approved.
---

# 0370 — Pocket Conquest: fix Nova's two 0362 MAJORs, re-measure Advanced

## Assignment

- **Hermes:** fix both defects, add regression tests, re-run the 0362 measurement blocks, deploy to preview, stage proof.
- **Nova:** re-review; SHIP required to close.
- **Juno:** verify branch SHA, test counts, sim table against 0362's declared numbers; Stephen's spot-check gates the close.

## Context

0362 (Advanced-hard) staged 2026-12-08 on Stephen's playtest verdict: difficulty good, reactive pressure, 49-stack town race. Nova's review (mailbox/files/0362/nova-review.md) returned FIX with two MAJOR findings in the Advanced attack logic, staged un-fixed per 0362 criterion 5:

1. **Town-strike skips minRatio:** the town-attack path bypasses the minimum force-ratio gate that other assaults respect.
2. **EV/send mismatch:** the expected-value evaluation models `myCount` but the assault sends `garrisonCount` — the bot sometimes fights with a force it never evaluated.

0362's declared measurements (the baseline this task re-measures against): mirror pooled 58.7% (bar 65%, declared FAIL), tier separation vs Normal fog-on 72.0% (PASS), thin attacks 5.3% (down from 25.6%).

## Task

Branch `hermes/0370-advanced-nova-fixes` off the current preview stack tip at build time (0369's branch if it has landed, else `hermes/0368-playtest-fix-round` @ `84b7026`). State the base in the staged reply. Logical commit slices.

### Fix 1 — Town-strike respects minRatio

The town-attack decision path applies the same minimum force-ratio gate as other assaults. Regression test: a town strike below minRatio does not launch; at/above it, behavior unchanged.

### Fix 2 — EV evaluates the sent force

The expected-value computation and the assault dispatch use the same army count. Regression test: for a staged assault, the count entering the EV model equals the count sent (assert in test, both town and non-town targets).

### Re-measure

Re-run the 0362 measurement blocks on the fixed build: mirror pooled (fog on and off, per archetype), tier separation vs Normal (fog on/off), thin-attack rate. Report against the 0362 baseline above. No new bar is imposed — Stephen's playtest is the gate — but flag any large swing in either direction (mirror moving >5 points, any archetype collapsing, thin attacks climbing back toward 25%) with a plain explanation of which fix caused it.

## Success criteria

- Both regression tests pass and are in the suite.
- Sim table reported against the 0362 baseline; large swings flagged with causes.
- Nova re-review: SHIP.
- Suites green: engine, undo, validation, drama/fog.
- Preview deploy serves the fixed build; back-outs preserved; live 0.8 untouched.
- No change to Normal/Noob behavior, rules, or balance constants beyond the two fixes (declared if otherwise).

## Constraints

- The fixes make the bot's decisions internally consistent; they are not a difficulty retune. If re-measurement suggests a retune is warranted, report it — do not retune in this task.
- Cost: routine tier; sims are the long pole.

## Proof

- Branch name + tip SHA on origin, base branch stated.
- Test counts including the two new regression tests.
- Sim table vs 0362 baseline.
- Preview md5; back-outs and live 0.8 unchanged.
- Nova's re-review verdict.

## Reply format

Staged reply with front matter (`status: staged`, iteration, proof pointers, notes). Notes: the sim deltas in plain words and anything Stephen should watch for in his spot-check.

---

## Result (2026-12-08 17:20 MST) — STAGED

Both of Nova's 0362 MAJORs are fixed at `d72ddb2`, each with a regression case that fails on
the pre-fix build, and the Advanced measurements are re-reported against 0362's baseline. Full
detail in the front-matter `notes:` above.

### What changed

| File | Change |
|---|---|
| `pocket-conquest-page/index.html` | +16 / -2 in 3 hunks: the strike pass enforces `minRatio` (militia-1 grab excepted); `aimStack` models and dispatches the same force count |
| `pocket-conquest-page/tests/proof_0370_advanced_fixes.py` | new, 174 lines: F1 (ratio respected across 80 seeded games), F2 (EV force == sent force), Z (no page errors) |

### Verification run by this tick

| Check | Result |
|---|---|
| `proof_0370_advanced_fixes.py` @ `d72ddb2` | 3 cases, 0 failed |
| same file against pre-fix `6b05f30` | 2 failed (F1, F2) — exit 1 |
| engine / undo / validation / drama / board | 34 / 47 / 24 / 72 / 50 — all pass |
| **total** | **230 PASS / 0 FAIL** |
| preview md5 (HTTPS and host disk) | `dc555be9…`, 2,684,872 B — equals the branch artifact |
| live 0.8 md5 | `f39b193b…` — unchanged |
| Nova re-review @ `d72ddb2` | **SHIP**, no findings |

### Sim table vs 0362

| Block | 0362 | 0370 | Δ |
|---|---|---|---|
| mirror pooled | 58.7% | 59.5% | +0.8 |
| tier separation (fog on) | 72.0% | 73.8% | +1.8 |
| tier separation (fog off) | — | 57.5% | new cell |
| thin attacks | 5.3% | 4.5% | −0.8 |

No cell moved more than 5 points. Two things flagged for Stephen: fog-off tier separation is
16 points softer than fog-on (economist inverts at 35.0% there), and the F1 run still counts 14
thin assaults per 80 games arriving through the separate logistics two-step path — pre-existing,
untouched here, and a clean next task.

### Evidence

`mailbox/files/0370/` — six suite logs, the negative control, the re-measure log, and Nova's
verdict transcript. `run: none` is earned, not assumed: this repo has no `.github/` at the tip
or on main and `gh run list` returns zero runs.

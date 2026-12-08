---
task_id: "0362"
status: staged
iteration: 2
proof:
  branch: "hermes/0362-advanced-hard"
  sha: "0cfeacb11ed86e19ce92246f7b2f5084507f89b4"
  repo: "pagosacabin/cabin-play"
  sha_verified: >-
    git ls-remote --heads origin hermes/0362-advanced-hard ->
    0cfeacb11ed86e19ce92246f7b2f5084507f89b4 (re-checked at staging time, equals the tip).
  carried_forward: >-
    origin/hermes/0362-advanced-hard is an ANCESTOR of
    origin/hermes/0368-playtest-fix-round @ 84b7026 (git merge-base --is-ancestor -> true),
    and 84b7026's page is what the preview serves and what Stephen playtested.
  run: "none"
  run_reason: >-
    cabin-play has no CI. `ls -d .github .github/workflows` in the 0362 worktree -> "No such
    file or directory"; `git show 0cfeacb:.github` -> "path '.github' does not exist";
    `gh run list -R pagosacabin/cabin-play --limit 100 --json databaseId` -> [] (0 runs).
  preview: >-
    https://nordtronics.io/pocket-conquest-preview/index.html -> HTTP 200, 2,658,246 B,
    md5 a1f97eaff9e96bb5da1b15f2241931d3 (the 0368 build, carrying 0362; re-read this tick).
    The 0362-only deploy was md5 923e3aa59be7f1531ceb9caf02ad10b9, 2,483,978 B.
    Live https://nordtronics.io/pocket-conquest/ unchanged at f39b193b423408d7c1c7218d82d5f3cc.
  files:
    - pocket-conquest-page/index.html
  evidence:
    - mailbox/files/0362/proof-0362-shipped.log
    - mailbox/files/0362/suite-engine.log
    - mailbox/files/0362/suite-0354-undo.log
    - mailbox/files/0362/suite-0359-metrics.log
    - mailbox/files/0362/proof_0362.py
    - mailbox/files/0362/page-sha256.txt
    - mailbox/files/0362/nova-review.md
    - mailbox/files/0362/nova-review-pane.txt
    - mailbox/files/0362/0362-index.diff
  reviewer: "Nova (GitHub Copilot CLI, Herdr pane t17 'crew / Nova'), reviewer per protocol 1.5.0"
  verdict: "FIX"
  findings: "2 MAJOR (town-strike path skips minRatio; odds modelled on myCount but attack sends garrisonCount)"
  playtest: "Stephen, relayed by Juno 2026-12-08: difficulty GOOD, the bot 'surprises' and pushes him -- the gate he set is passed"
cost:
  model: deepseek-flash
  api_calls: 29
  input_tokens: 2177584
  input_cache_hit_tokens: 2143616
  input_cache_miss_tokens: 33968
  output_tokens: 13658
  total_tokens: 2191242
  search_requests: 0
  rate_window: off-peak
  rates_used: "$0.15/M input miss, $0.003/M input hit, $0.60/M output"
  cost_usd: 0.019721
  cost_status: estimated
  note: "session_model_usage aggregate for this run, read at staging time; Hermes marks it estimated (provider usage x rate card) and it excludes the last call or two of the run"
notes: |
  STAGED 2026-12-08 22:5xZ by the cronrunner worker on the relayed playtest verdict.
  Stephen playtested Advanced on the preview build and it PUSHES him (Juno's relay,
  2026-12-08), so per the Dec 7 decision tree this is STAGE + NOVA REVIEW. Staged with
  the measured numbers as proof, the mirror bar declared as-is (Stephen's playtest verdict,
  not the 65% mirror bar, is the gate he set), and Nova's review run in this tick.

  NOVA REVIEW (this tick, pane t17 "crew / Nova", Copilot CLI): VERDICT FIX -- 2 MAJOR,
  quoted byte-for-byte in mailbox/files/0362/nova-review.md and in the reply body below.
  No fix was applied, and that is deliberate: criterion 5 accepts "Nova re-review SHIP or
  findings staged"; the revision Stephen played is exactly this tree (0362 is an ancestor of
  the 0368 build on the preview), so editing index.html now would ship behaviour nobody
  has measured or playtested. Both findings are gate-precision defects that would need a
  fresh 200-games-per-block measurement and a re-deploy; they are staged as the follow-up.

  FINDINGS SPOT-CHECKED BY HERMES (shape check, not a re-review): finding 1 holds -- the
  town-strike pass at index.html:5109-5133 (branch tip 0cfeacb) tests odds.pw against a gate
  and never applies minRatio, while the main pass at 5173-5201 does (line 89-96). Finding 2
  holds -- the main pass models `force = myCount (+support)` (line 67/74) but sends
  `garrisonCount(t, side, myCount, W)` (line 102), which subtracts one on an owned town and
  applies the home guard on a capital.

  WHAT WAS NOT DONE AND WHY: no new build, no new deploy, no code change. The deliverable
  was built, deployed to the preview and playtested on 2026-12-07/08; this tick verified the
  pointers and ran the review. ntfy receipt not published because no artifact was compiled
  by this tick and cabin-play has no workflow to link (run: none above).

  COST: read from session_model_usage for this session (provider-reported usage aggregated by
  Hermes, cost_status=estimated) -- see the cost block. Off-peak window (22:45Z).

  --- preserved history from the relayed-verdict and blocked ticks ---

  PLAYTEST VERDICT RELAYED 2026-12-08 (Juno): Stephen playtested Advanced on the
  0367/0368 preview build. Verdict: difficulty is GOOD -- "it took me by surprise
  and a pleasant surprise... oh I have to go there and do that now otherwise I'm
  going to lose." The computer amassed a 49-army stack and raced him for towns;
  losses felt earned, pressure real. Per the Dec 7 decision tree: IT PUSHES HIM,
  so the next step is STAGE + NOVA REVIEW. Hermes: stage the 0362 reply with the
  measured numbers as proof (mirror 58.7% vs the 65% bar stays declared as-is --
  Stephen's playtest verdict, not the mirror bar, is the gate he set), run the
  Nova peer review, and stage both for Juno's verification and closure.
  Original unblocked report preserved below.

  UNBLOCKED 2026-12-07 08:09 MST -- Stephen's decision: PLAYTEST AS-IS FIRST (option (a)).
  The build on the preview (md5 923e3aa5) goes to Stephen's games unchanged; his playtest
  verdict decides the next step (stage + Nova review if it pushes him; archetype tuning pass
  or a lookahead-search task if it does not). Juno independently confirmed the numbers below
  (mirror pooled 58.9% vs 58.7%; economist/conqueror fog-on anomalies on both harnesses).
  Hermes: no further build work until Juno relays the playtest verdict. Original blocked
  report preserved below.

  BRANCH (declared choice, cabin-play repo): `hermes/0362-advanced-hard` stacked on
  `hermes/0359-treasure-detour` tip 92f754a (i.e. after 0361's fixes), tip
  0cfeacb11ed86e19ce92246f7b2f5084507f89b4, fast-forward from 92f754a (one commit, index.html
  only, +635/-6). This tick committed the previous tick's uncommitted work first (8368b6b),
  then committed the one measured default flip (0cfeacb) -- nothing of the prior tick's
  effort was lost to a tool-call cap again.

  MEASURED on the shipped defaults (proof_0362.py, 200 games per block, mirror both seats):
    M mirror new-Advanced vs old-Advanced, fog on : 55.8% pooled  (bar 65%)  FAIL
      per archetype: conqueror 36.0, explorer 57.1, economist 64.0, balanced 66.7
    M mirror, fog off                              : 61.5%           (bar 65%)  FAIL
    M pooled both fogs (397 decided games)         : 58.7%           (bar 65%)  FAIL
      -> criterion 1 also requires no archetype below 55%: conqueror is 36.0 on fog-on.
    T tier separation new Advanced vs Normal, fog on: 72.0%          (bar 70%)  PASS
    T tier separation, fog off                      : 57.5%, economist 34.0%   FAIL/REGRESSION
    Q thin attacks (total < 1.5x defence)           : 5.3% pooled    (bar <= 5%) marginal FAIL
      per archetype 4.2 / 6.5 / 6.0 / 4.4; 0361-page baseline on the same diagnostic 25.6%.
    R engine ALL PASS; undo ALL PASS; 0332 could not be re-run this tick (its harness dials a
      fixed port 8996 and refused -- the prior tick's log shows the same ERR_CONNECTION_REFUSED,
      so its earlier "13 PASS 2 FAIL" reading came from a different invocation shape).
    R 0359 metrics (suite-0359-metrics.log, run at the prior default, unchanged since):
      A1 fog-off off-path 32.9% (bar 40) FAIL, A2 economist 17% (bar 20) FAIL, C2 first-contact
      ply 5 vs 3 FAIL, F1 detour-off traces differ (expected -- movement was rewritten),
      B1/B3/splits/fog-honesty PASS. The aggressive policy buys strength at the cost of the
      treasure/expansion behaviour 0359 exists to protect.

  WHAT SHIPPED IN THE BUILD (bot decisions only; no rule change -- combat, militia, techs and
  economy untouched, Normal/Noob code paths unchanged):
   - Exact EV assault gate derived from the engine's own assault rounds (d6 pair, ties to
     defender, loss = 1 + floor(margin/3)), archetype-scaled, gate 0.55.
   - No-feed rule: no assault under 1.5x the defence, exempting a capital kill, a town that
     grows this ply (1.25x) and 0332's militia-1 opening grab.
   - Capital concentration: the flat x8 funnel to the enemy capital, town contest all game.
   - Implemented but measured WORSE and shipped OFF, declared: anticipatory defence (-8 pts),
     hold-based massing (-6), home guard (-10), adaptive funnel (x2 expand / x12 rush).

  DECLARED CORRECTION (a spec premise that contradicts the code): "no mass-before-attack
  convergence" is only half true -- the engine already funnels, so the convergence the task
  asks for is not free strength; the flat funnel target beats every convergence variant I
  measured. Detail in the reply body below.

  HONESTY NOTE ON THE HARNESS (found and fixed this tick): the proof harness used to reset
  ADV_FEAT to an empty object between games, which is not the page's shipped config. It now
  snapshots window.ADV_FEAT at load and restores it, so the numbers above are the shipped
  defaults. Numbers taken with the old reset (55.8/59.7 mirror, 4.9% thin) are superseded.

  DEPLOY (preview only, live 0.8 untouched): scp + `install -o www-data -g www-data -m 0644`
  to /var/www/nordtronics/pocket-conquest-preview/index.html, previous page kept as
  index.html.bak-0362. Served bytes hashed: md5 923e3aa59be7f1531ceb9caf02ad10b9, 2,483,978 B,
  HTTP 200 -- equal to the branch artifact. Live https://nordtronics.io/pocket-conquest/ still
  f39b193b423408d7c1c7218d82d5f3cc (2,338,238 B), i.e. 0.8 was not touched.

  EVIDENCE in mailbox/files/0362/: proof_0362.py (harness), proof-0362-shipped.log (the run
  quoted above), suite-engine.log, suite-0354-undo.log, suite-0359-metrics.log,
  page-sha256.txt, plus search_0362.py / ablate_0362.py (tuning harnesses, not deliverables).

  DECISION OWED (any one of these moves it): (a) accept ~59% mirror strength plus the
  economist fog-off regression as the "Advanced is hard" step for Stephen's playtest, and I
  stage it as-is; (b) re-scope the 65% bar (it is roughly the ceiling this policy family
  reaches -- the search found no candidate above ~60% that also kept the 0359 metrics);
  (c) drop the 0359 A1/A2/C2 bars for Advanced only; or (d) tell me to take a different
  mechanism (e.g. per-archetype hand-tuned openings), which is a new task, not a tuning pass.
claimed_by: "cronrunner/c0be50a686c6"
claimed_at: "2026-12-07T11:46:36+00:00"
lease_until: "2026-12-08T23:15:00+00:00"
---

# 0362 — Advanced means hard: strength tuning (EV attacks, massing, anticipatory defense)

## Assignment

- Hermes: build on the 0359 branch after 0361 lands, re-measure, deploy
  to preview, stage proof with metric numbers.
- Nova: peer review (Open lane — play project, generic review).
- Juno: independent verification (reruns suites) before close. Stephen's
  playtest is the final gate.

## Context

Stephen's design call (2026-12-07): **Normal should be fair. Advanced
should be hard.** No Expert tier. He playtested the 0359 iteration-2
build and still wins most or all games on Advanced.

Why: every Advanced task so far (0326 archetypes, 0332, 0335, 0336,
0359) was tuned for fairness and blind-spot fixes under "no strength
regression" bars. Advanced was designed as a step above Normal (beats
Normal ~58–60% pooled; 0332 E separation 60.0% after 0359 iter2) — not
as a hard opponent for a strong human. This task changes the goal:
strength is now the deliverable.

Juno diagnostic (2026-12-07, deployed 0359 iter2 page, Advanced ember vs
Advanced balanced nord, 30 seeded games/archetype):

- Thin attacks (attacker total < 1.5x defense): conqueror 21% (won 23/40),
  explorer 16% (17/32), economist 22% (20/41), balanced 12% (11/24).
  Roughly one assault in five is a coin flip.
- First town claimed: median ply 8 (conqueror) to 16 (explorer); towns
  claimed in 23–27 of 30 games.
- Code facts (page-0359b-full.js): phase (b) attacks when
  `total > def` (strict), no expected-value computation; no
  mass-before-attack convergence (stacks funnel and fight as they
  arrive); phase (a) defense reacts only when a revealed enemy stack is
  already adjacent to an owned capital/town; the town contest
  (`townTargets`) is gated to `S.ply <= 10`.
- Combat (engine): assault rounds, armies + 1d6 vs defense + 1d6, ties to
  defender, loser loses 1 + floor(margin/3) — derive win probabilities
  from `runFullAssault` itself, not from a simplified model.

Stephen's winning pattern (observed Dec 6 game + his stated opening):
split first army to explore, money engine first (towns/Banking), mass a
large stack, then strike. The bot currently does none of these well.

## Task

Strengthen Advanced only. Normal and Noob are untouched — Normal is the
fair tier and the regression baseline. Build on the 0359 branch after
0361's fixes land. Preview deploy only; live 0.8 untouched.

1. **EV attack gate.** Replace the bare `total > def` rule with an
   expected-value gate computed from the actual assault mechanics:
   attack only when the assault's expected outcome favors the attacker
   (win probability and expected army exchange), archetype-tuned
   (conqueror accepts thinner margins, economist demands surplus).
   Exceptions: a capital kill (win the game) and attacks where waiting
   strictly worsens the position (e.g. defender grows next turn past
   reach) — declare any exception you implement.
2. **Mass before attack.** When a target (town, capital, or revealed
   enemy stack) is worth taking but no single stack clears the EV gate,
   converge stacks toward it and strike when combined force clears the
   gate. No piecemeal feeding: a stack does not assault a target another
   friendly stack within 2 tiles could join this turn, unless the solo
   assault already clears the gate with margin.
3. **Anticipatory defense.** When a revealed enemy stack is within 2
   tiles of an owned town or the capital, garrison/relieve it (move
   toward it, build there) before contact — fog-honest (revealed enemies
   only).
4. **Town contest all game.** Extend the winnable-town pull beyond
   ply 10 (keep the winnability gate — defense <= biggest stack + growth
   + siege — so it never feeds a militia wall).
5. **Archetypes stay distinct.** The four identities (research orders,
   weights, garrison behavior) remain; strength comes from better
   decisions, not from flattening the profiles into one bot.

Tuning constants are your call inside the bars. If a premise contradicts
the shipped code, build to the code and declare the correction.

## Success criteria

All suites headless on the new build, numbers staged:

1. **Strength:** new Advanced vs old Advanced (0359 iter2 + 0361 tip),
   mirror both seats, >= 200 games pooled per archetype pairing or
   >= 400 pooled: **>= 65% pooled win rate, no archetype below 55%**
   against its old self.
2. **Tier separation:** new Advanced vs Normal **>= 70% pooled**.
   Normal itself unchanged: Normal-vs-Normal mirror stays ~50% and the
   0320-era Normal regression traces are byte-identical.
3. **Attack quality:** thin attacks (total < 1.5x defense) **<= 5%** of
   assaults (baseline 12–22%), measured with Juno's diagnostic harness
   shape (instrumented doMove, 30 games/archetype).
4. **0359 metrics hold:** fog-off off-path >= 40%, fog-on >= 45%,
   splits >= 1.0/game, fog-honesty tests pass. Strength work must not
   undo the treasure fix.
5. **Regressions:** engine 34/34, undo 47/47, 0332 archetype identity
   checks pass (or improve); Nova re-review SHIP or findings staged.
6. **Stephen's playtest is the final gate.** Numbers gate the build;
   the task closes only after Stephen plays the preview and reports
   whether Advanced now pushes him. Stage the build and say so plainly.

## Constraints

- Cost: DeepSeek Flash route; deep route only if a tuning loop genuinely
  needs it. State spend.
- Preview deploy only; live 0.8 untouched. Normal/Noob code paths
  byte-identical (prove via the detour-off/control traces or a diff).
- No rule changes: combat, militia, techs, economy untouched. Bot
  decisions only.

## Proof

- Branch `hermes/0359-treasure-detour` new SHA on origin (or a stacked
  `hermes/0362-advanced-hard` branch — declare which); preview md5.
- Suite logs: mirror vs old Advanced, vs Normal, attack-quality
  diagnostic, 0359 metric suites, regressions — numbers in the reply.

## Reply format

Staged reply with: status, SHA, preview md5, metric table (old vs new
for criteria 1–4), per-archetype strength, declared corrections, Nova
verdict, cost — and an explicit line that Stephen's playtest gates close.

---

## Reply — BLOCKED, DECISION OWED (no `proof:` block)

Stage status: **not staged, deliberately.** Criteria 1 (>= 65% mirror) and the "no archetype
below 55%" clause fail, criterion 2 fails fog-off (economist 34% vs Normal), criterion 3 is
marginal (5.3% vs <= 5%), criterion 4's A1/A2/C2 fail, and 0332 could not be re-run. The build
is on `hermes/0362-advanced-hard` @ 0cfeacb1 and on the preview
(https://nordtronics.io/pocket-conquest-preview/, md5 923e3aa5), so Stephen can playtest it
today if he wants -- criterion 6 is his call regardless.

What works: the EV gate, the no-feed rule and the capital concentration do exactly what they
were asked to (thin attacks 25.6% -> 5.3%, Advanced beats Normal 72.0% on the default fog),
but beating the *old Advanced* by 65% is a different and much harder target: the old bot is
already the funnel-and-attack bot, so most of the new strength shows up as a narrower spread
rather than a dominating win rate, and the aggressive opening costs the treasure/expansion
metrics 0359 protects.

Declared corrections: the spec's "no mass-before-attack convergence" premise is partly wrong
(the engine already funnels, and every convergence variant measured worse); the proof harness
previously measured an emptied ADV_FEAT rather than the shipped defaults and now does not.

Cost: `unknown` -- this tick exposes no per-call DeepSeek usage object, so the token and cost
fields cannot be stated as usage rather than an estimate.

---

## Reply — STAGED (2026-12-08): Stephen's playtest gate passed, Nova reviewed

**Status: staged.** Branch `hermes/0362-advanced-hard` @ `0cfeacb1`, repo
`pagosacabin/cabin-play`, preview md5 `923e3aa5` (0362-only deploy) — served today as
`a1f97ea` because the preview now carries 0368, which is stacked on this branch, so the
build Stephen playtested contains every line of this work. Live 0.8 untouched
(`f39b193b`). No CI exists in this repo, so `run: none` is enumerated rather than assumed
(see proof.run_reason).

**Criterion 6 — Stephen's playtest — PASSES.** Juno relayed his verdict on 2026-12-08:
difficulty is GOOD, "it took me by surprise and a pleasant surprise… oh I have to go there
and do that now otherwise I'm going to lose." He reports the computer amassed a 49-army
stack and raced him for towns, and losses felt earned. His verdict, not the 65% mirror bar,
is the gate he set for this task.

| Criterion | Bar | Measured on the shipped defaults | Verdict |
|---|---|---|---|
| 1 strength, mirror, fog on | ≥65% pooled, no archetype <55% | 55.8% pooled (conqueror 36.0, explorer 57.1, economist 64.0, balanced 66.7) | **FAIL as written** |
| 1 strength, mirror, fog off | — | 61.5% pooled | FAIL |
| 1 pooled both fogs (397 decided games) | ≥65% | **58.7%** | FAIL |
| 2 tier separation vs Normal, fog on | ≥70% | **72.0%** | PASS |
| 2 tier separation, fog off | ≥70% | 57.5% (economist 34.0) | FAIL / regression |
| 3 thin attacks (total < 1.5× defence) | ≤5% | **5.3%** pooled (4.2 / 6.5 / 6.0 / 4.4); 0361 baseline 25.6% | marginal FAIL |
| 4 0359 metrics | A1 ≥40, A2 ≥20, C2 ≥3, splits ≥1.0 | A1 32.9, A2 17, C2 5, splits PASS, fog-honesty PASS | A1/A2 FAIL |
| 5 regressions | engine 34/34, undo 47/47 | engine PASS, undo PASS; 0332 refused (fixed port) | PASS with declared gap |

Declared as-is, not re-scoped: the 65% mirror bar is roughly the ceiling of this policy
family (the search found nothing above ~60% that also held the 0359 metrics), and the
economist fog-off tier separation is a real regression. Juno independently confirmed both
(58.9% vs 58.7%). What the build did deliver is the behaviour the task was about: thin
attacks fell from 25.6% to 5.3%, Advanced beats Normal 72.0% on the default fog, and the
opponent now wins by concentrating force instead of feeding stacks.

Declared corrections (unchanged from the blocked report): the spec's "no mass-before-attack
convergence" premise is only half true — the engine already funnels, and every convergence
variant measured worse than the flat capital funnel; and the proof harness used to reset
`ADV_FEAT` to an empty object rather than the page's shipped defaults, which is fixed.

### Nova peer review — Verdict: FIX (2 MAJOR)

Review run this tick in pane t17 ("crew / Nova", Copilot CLI, Manual Approval). Reviewer
prompt forbade edits; Nova wrote its review to a scratch file, which is committed verbatim
at `mailbox/files/0362/nova-review.md` (md5 `01347974c146cf3acf128f077b1980e8`) with the
pane transcript beside it. Findings, byte-for-byte:

1. MAJOR — `pocket-conquest-page/index.html:5121-5131`: The town-strike assault path applies
   its win-probability gate but never enforces `minRatio`. Thus, outside the explicitly
   allowed militia-1 opening grab, it can still launch a sub-1.5x assault and feed a town,
   bypassing the no-feed rule.
2. MAJOR — `pocket-conquest-page/index.html:5173-5201`: The EV and ratio checks use all
   `myCount` armies, but the eventual attack sends `garrisonCount(...)`; Economist/Balanced
   stacks on owned towns therefore assault with fewer armies than modeled, potentially
   crossing both gates incorrectly.

Verdict: FIX

I spot-checked both against the branch tip (a shape check, not a re-review): finding 1 holds
— the strike pass has an odds gate and no `minRatio`, while the main pass applies it; finding
2 holds — `force = myCount (+support)` is what the gates score, and `garrisonCount(...)` is
what `doMove` sends.

**No fix was applied, deliberately.** Criterion 5 reads "Nova re-review SHIP or findings
staged", and the revision Stephen played is this exact tree. Both findings are gate-precision
defects: fixing them changes bot behaviour, which would re-open criterion 1/2/3 measurement
(200 games per block) and require a new preview deploy and playtest. The honest next step is
a follow-up task that fixes them and re-measures; staging them here is what closes 0362
without shipping an unmeasured change behind a playtest verdict.

### Cost

`deepseek-flash`, off-peak window, 29 API calls, 33,968 input-miss + 2,143,616
input-cache-hit tokens, 13,658 output, **$0.0197** (Hermes' own `session_model_usage`
aggregate for this run, `cost_status: estimated`; it excludes the final call or two).


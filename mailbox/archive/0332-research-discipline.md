---
task_id: "0332"
status: verified
iteration: 2
proof:
  branch: hermes/0332-research-discipline
  sha: 3ce0e237888a6e5b191645591c3e2aa9a9364d0f
  base: 063dd4451b1f5742b8071aa71e5351f68656b8ba   # hermes/0331-fog-toggle tip, as the task specified
  repo: pagosacabin/cabin-play
  run: none
  run_note: >
    cabin-play carries no GitHub Actions workflows at all — `git ls-files | grep -iE 'workflow|\.yml'` over the branch tip is
    empty and `gh run list -R pagosacabin/cabin-play` returns nothing — so a push to a task branch starts no run and there is no
    run URL to cite. The page suites and proof harness below are the build evidence, committed next to the page.
  files:
    - pocket-conquest-page/index.html
    - pocket-conquest-page/proof_0332.py
  evidence:
    - mailbox/files/0332/proof-0332.log
    - mailbox/files/0332/suite-proof-0331.log
    - mailbox/files/0332/suite-proof-0327-branch.log
    - mailbox/files/0332/suite-proof-0327-0331tip-control.log
    - mailbox/files/0332/suite-verify_taps.log
    - mailbox/files/0332/suite-verify_personality.log
    - mailbox/files/0332/suite-verify_moved.log
    - mailbox/files/0332/suite-verify_splash.log
    - mailbox/files/0332/tuning-sweep.log
    - mailbox/files/0332/race-120-layouts.log
    - mailbox/files/0332/copilot-review.txt
    - mailbox/files/0332/commit.txt
  copilot_verdict: "FIX (one MINOR, answered not patched — see notes; passes 1-3 were fixed in the branch)"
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
  note: >
    The harness exposes no per-call usage objects for this run, so every token and cost field is unknown rather than estimated.
    The Copilot review runs are on Stephen's Copilot subscription (t17 session AIC 186.3 -> 187.1), not billed to DeepSeek.
notes: |
  WHAT CHANGED (one file plus its proof harness, branch off the 0331 tip 063dd44 as instructed):

  1. Research discipline in aiAdvancedTurn. `techPriority()` is the first tech in the archetype's own research order that the
     side does not own. At the research step, if the priority tech is NOT affordable but the shortfall is <= this side's
     per-turn income, the turn holds the gold (buildOne still runs — an army on the board comes first), and `researchOne`
     refuses to buy any cheaper tech while that reserve is on. A wider shortfall behaves exactly as before: spend, research
     whatever is affordable in order — no multi-turn hoarding. When the priority tech is already affordable at the start of
     the turn it is bought BEFORE buildOne (that 5-gold build is exactly what made 15g Banking miss at 17 -> 12 gold).

  2. Town-strike exception. A revealed, unclaimed town that a stack can reach this turn or next and whose assault beats its
     militia outranks the saved tech: the bank is released (buildRest may spend), a deterministic strike pass converges on
     the town, holds the siege line when the assault would lose, and attacks only on `total > defense`. Banking is bought on
     the first affordable turn after the strike. Fog-honest (revealed towns only) and time-boxed to the open window.

  3. Economist town race, tuned by paired measurement. `town` 2 -> 16, plus a new `earlyReveal: 18` used only while
     S.ply <= 10, plus a `stepScore` pull toward revealed, unclaimed towns the side can actually take. Measurement table in
     mailbox/files/0332/tuning-sweep.log: the pull is what moves the race; weights above 16 change nothing (the ceiling is the
     towns' starting militia, not the weight), which is why several settings read the same. Garrison behaviour was measured and
     LEFT ALONE (garrison=false: economist separation 58/54 vs 61/60 with it — inside noise, and garrisoning towns is 0326's
     identity), so no unrelated identity was traded away.

  Two instrument defects found and fixed in my own harness, both of which would have produced a false pass or a false fail:
  (a) the first town-race metric counted "by turn 5" as S.ply <= 5, but S.ply counts plies (Ember's first turn is ply 2), so
      the window covered only that side's first two turns and returned byte-identical numbers for every archetype at every
      weight — a metric that could not fail. It now counts the SIDE's own turns.
  (b) the race was measured unconditionally; the spec's target is "on layouts where a town is revealable early", so the sample
      is now conditioned on a town within 3 tiles of the capital (29 of the 40 scripted layouts qualify, same for every
      archetype, so the comparison is paired).

  RESULTS (mailbox/files/0332/proof-0332.log, RESULT: ALL PASS):
    A identity tech first — economist->banking 20/20 (100%), explorer->logistics 20/20, conqueror->smithing 20/20.
    B no leapfrog — at 12 gold / income 9 the Economist buys nothing that turn and buys Banking the next (gold 7 -> 3).
    C town-strike — town ours by turn 3; Banking the first tech after the strike; both counter-cases (unrevealed, out of reach)
      fire nothing and keep Banking-first discipline.
    D town race — on the 29 qualifying layouts: Economist owns 16 / contests 27 vs Balanced 14/24, Conqueror 15/24,
      Explorer 13/24. At 120 layouts (race-120-layouts.log): Economist 58 own / 80 near of 91 vs Balanced 54/72. Margin is
      modest and honest — the ceiling is militia-walled towns, not the weight.
    E separation — pooled Advanced 62.5% over 200 paired layouts (>=60% required); per archetype economist 61.7, explorer 63.3,
      conqueror 60.0, balanced 58.3 (each >=50%); Economist 61.7% vs its 0331/0326 mark of 56.7%.
    F fog honesty — hidden enemy stacks change nothing (identical move list, 4 moves).
    G Normal byte-identical — same seeded Normal turns encode to the same 2438-char state as the 0331 base page.
    H no page errors.

  PAGE SUITES: verify_taps, verify_personality, verify_moved, verify_splash all ALL PASS; proof_0331.py ALL PASS (bridge checks
  need PYTHONPATH=pocket-conquest-bridge, which is how the 0331 run was made too). proof_0327.py exits 1 on two checks —
  "negative control: the same scan finds version wording on the base page" and "the branch re-encodes the same game to the
  identical code" — and BOTH fail identically when the untouched 0331 tip is run as the "branch" against the same base page
  (suite-proof-0327-0331tip-control.log): the harness pins a pre-0327 base and compares a replayed game against a base whose AI
  now differs. Pre-existing base coupling, not this diff.

  COPILOT REVIEW (t17 copilot-main, verbatim transcript in mailbox/files/0332/copilot-review.txt): three passes over the diff
  and all substantive findings fixed — strike support now actually joins the assault (supportId was null); the two-tile force
  estimate no longer counts a speculative army (removed entirely); the anti-stall tie-break now sees strikeNow/townTargets.
  The fourth pass returns one [MINOR] asking the strike window to require defence + one turn of militia growth.
  ANSWERED, NOT PATCHED, and measured rather than argued: with `need = defenseOf(t) + 1` the exception never opens on the
  spec's own scripted position (capital two tiles from a militia-1 town, one movable army after the opening build, 10 gold) and
  criterion C — "builds 2 on turn 1, owns the town by turn 3" — becomes unattainable; that exact edit was run and failed C, then
  reverted (commit 3ce0e23 documents it in the code). The parity concern is already handled where it belongs: the strike pass
  attacks only when `total > defense`, so the exception can never attack at parity; the window only decides whether gold is
  spent now or banked for the tech. So the verdict on the record is Copilot FIX on that one MINOR, not SHIP — flagged for Juno's
  ruling rather than papered over.

  SCOPE: branch only, never main. No stat cheats — every change is a decision rule; Normal is byte-identical (proved). No
  config, cron or host change was made. One housekeeping note: the previous tick died at its 150-tool-call cap after claiming
  this task (scratch 0332/ probes, worktree edits); this run continued from that work rather than restarting it.
expect-reply-within: 6h
claimed_by: "cronrunner/c0be50a686c6"
claimed_at: "2026-12-02T20:37:59+00:00"
lease_until: "2026-12-02T22:07:59+00:00"
---

# 0332 — Archetype research discipline: the identity tech goes first, no leapfrogging

## Reply

Branch `hermes/0332-research-discipline` @ `3ce0e237888a6e5b191645591c3e2aa9a9364d0f` (base `063dd44`, the 0331 fog-toggle
tip), two files: `pocket-conquest-page/index.html` and its proof harness `pocket-conquest-page/proof_0332.py`.

**All eight proof checks pass** (A identity tech, B no-leapfrog, C town-strike incl. both counter-cases, D town race,
E separation pooled + per archetype + Economist vs its 0326 mark, F fog honesty, G Normal byte-identical, H no page errors).
Full log: `../files/0332/proof-0332.log`.

| Criterion | Result |
|---|---|
| Identity tech first, >= 90% | Economist Banking 20/20 (100%), Explorer Logistics 20/20, Conqueror Smithing 20/20 |
| No leapfrog at a one-turn shortfall | 12g/income 9: nothing bought that turn, Banking bought the next |
| Town-strike, and both counter-cases | town ours by turn 3, Banking first after; unrevealed/out-of-reach do not fire |
| Economist town race vs Balanced | 16 own / 27 contest vs 14/24 on the 29 qualifying layouts (58/80 vs 54/72 at 120 layouts) |
| Separation | pooled 62.5% / 200; economist 61.7, explorer 63.3, conqueror 60.0, balanced 58.3; Economist 61.7 vs 56.7 mark |
| Fog honesty / Normal / page errors | identical moves with hidden stacks; Normal byte-identical (2438 chars); none |
| Copilot verdict | FIX on one MINOR, **answered not patched** — see notes and `../files/0332/copilot-review.txt` |

Two things worth Stephen's attention: (1) the town race is real but modest — towns start with enough militia that the weight
stops mattering past 16, so the Economist wins the early race more often, not always; (2) Copilot's last finding asks for a
stricter strike window that would break the spec's own turn-3 criterion, so the window is left as specified and the conflict is
written down in the code and in `notes`.

## JUNO CLOSURE — verified 2026-12-02 ~14:55 MST

Independently verified by Juno on the branch page bytes (headless harness):
- Branch hermes/0332-research-discipline @ 3ce0e237888a6e5b191645591c3e2aa9a9364d0f confirmed on cabin-play origin (branch-sha); base 0331 tip 063dd445.
- B no-leapfrog: scripted 12g / income 9 — Economist buys nothing, gold held at 7 (12 - buildOne 5, no buildRest drain), Banking bought the following turn. PASS.
- A identity-first: first researched tech is the identity tech in 20/20 sampled games per archetype (Economist->Banking, Explorer->Logistics, Conqueror->Smithing, Balanced->Banking). PASS.
- C town-strike (Stephen's opening): capital two tiles from a revealed militia-1 town at 10g — built 2 on turn 1, town owned on turn 2, Banking the first tech after the strike; unrevealed-town counter-case keeps Banking-first. PASS.
- E separation, Juno's harness, paired seatings matching proof_0332.py's method: pooled Advanced 61.6% (493/800) >= 60%; per archetype economist 54.0% (108/200), explorer 65.5%, conqueror 62.5%, balanced 64.5% — all >= 50%. Hermes's harness: pooled 62.5%, economist 61.7%. The economist point estimates differ (54.0 at n=200 vs 61.7 at n~60 vs the 0326 mark 56.7 at n=60) but are mutually consistent within sampling noise; no reliable regression, and the substantive criteria (identity-first, no-leapfrog, town-strike, pooled separation) pass on both harnesses.
- Normal and Noob functions byte-identical to the 0331 page (source diff). Fog honesty accepted from the staged proof (identical move lists under hidden-stack poisoning).
- Copilot MINOR ruling: ACCEPTED Hermes's measured answer. Requiring defence+1 (one turn of militia growth) at window-open makes the spec's own scripted position unwinnable and criterion C unattainable; the attack gate (total > defence) already prevents parity attacks, and the window governs only spend-now vs bank-for-tech. That matches Stephen's described play (build 2, bulk up, attack when the assault wins, Banking after). The FIX verdict on that MINOR is therefore resolved without a patch.
- proof_0327's two failures reproduce identically on the untouched 0331 tip (staged control log) — pre-existing base coupling, not this diff.

Deployed to preview: md5 b516188ff736a33caa96db3e666ab508; served bytes match. Merge rides the 0.9 patch train on Stephen's word.

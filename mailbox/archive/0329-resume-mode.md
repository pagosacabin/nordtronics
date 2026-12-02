---
task_id: "0329"
status: verified
iteration: 2
proof:
  branch: hermes/0329-resume-mode
  sha: 279df24b64a7336933e410b5b62da4de828f757a
  base: c23640ef0e3776e7faceaf177ed5cd49cf811c45
  base_reason: >-
    Branched off the hermes/0326-advanced-archetypes tip as the task specifies
    (0326 also touches persistence -- the archetype travels on S through
    encode/decode -- and was verified/archived before pickup). 0326 is not yet in
    main, so this branch stacks on it; merge sequencing is Juno's.
  run: none
  run_reason: >-
    cabin-play has no CI. `ls .github` in the worktree answers "No such file or
    directory"; `gh run list --branch hermes/0329-resume-mode -R
    pagosacabin/cabin-play` returns nothing. No workflow can trigger on this
    push, so the proof is the branch tip, the committed Playwright proof run and
    the Copilot verdict on that same tip.
  files:
    - pocket-conquest-page/index.html
  evidence:
    - mailbox/files/0329/proof-run.log
    - mailbox/files/0329/proof_0329.py
    - mailbox/files/0329/page-suites.log
    - mailbox/files/0329/copilot-review-279df24.txt
cost:
  model: deepseek-flash
  api_calls: unknown
  input_tokens: unknown
  output_tokens: unknown
  total_tokens: unknown
  search_requests: 0
  rate_window: off-peak
  cost_usd: unknown
notes: |
  DONE on a branch; not merged (Juno sequences it). Page-only diff: one file,
  index.html. Copilot SHIP on the tip after one real finding was fixed.

  WHAT CHANGED. The save used to BE the game code, so nothing recorded which
  opponent a game was against: a vs Juno game resumed from the title screen came
  back as vs Computer and Ember's turns silently went to the built-in bot (what
  0325's mode badge exposed). The save under the same pc-save-v1 key is now an
  envelope: {v:2, code:<the same PC3 code>, mode, juno:{gameId,base},
  agent:{url}}. encodeState/decodeState are untouched, so a share code still
  carries game state and no mode. On boot, ui.mode, ui.junoGameId and the
  endpoint fields are restored in resumeSavedGame() BEFORE nav("game"), so the
  badge, the panes and Ember's first turn after a resume all agree with the save.
  The Continue affordance now reads "Continue vs Juno game" / "vs Agent" / "vs
  Friend" / "vs Computer" (plain "Continue" when the session is open but not
  saved). A pre-0329 save is a bare "PC3...." string: readSave() detects it, no
  mode is recorded, and it resumes exactly as before -- as vs Computer. 0314 is
  untouched: a save carrying a winner still counts as no save.

  PROOF: 51/51 checks PASS, exit 0 (mailbox/files/0329/proof-run.log), driving
  the real page in Chromium against a local server and the REAL preview bridge:
  - A: for each of computer/juno/agent/friend, the save records the mode, a real
    reload (about:blank -> PAGE#/game) resumes in that mode, the badge agrees and
    Continue names it. 5 checks each.
  - C: a genuine pre-0329 save (the bare encodeState() bytes) resumes as vs
    Computer and its badge/Continue say Computer -- the old behaviour, proven on
    real old-format bytes rather than a hand-written fixture.
  - D: a save carrying a winner is not resumable and Continue stays hidden.
  - E, vs Juno end to end against http://127.0.0.1:8768/pocket-conquest-preview:
    create a game, End turn posts to the bridge, Juno replies (turn back to nord,
    ply 3), reload, resume -> mode juno, badge "vs Juno", the SAME game id and
    base URL restored, the next End turn posts to the same /games/<id>/move, ply
    advances 3 -> 5.
  - F, vs Agent: after a reload the mode is agent, the badge reads vs Agent, the
    stub endpoint URL survived, and Ember's next turn actually reached the stub
    (a local HTTP server with CORS, counting hits).
  - G, vs Computer: difficulty (advanced) survives the resume and the badge reads
    "vs Computer - Advanced".
  - H: no page errors in any case (asserted per case).

  COPILOT (t17 copilot-main, gpt-6-luna), pass 1: one MINOR, and it was real --
  junoStart() set ui.junoGameId but did not re-save, so the envelope written by
  the last render still carried gameId: null and a refresh before the next render
  resumed Juno with no game to talk to. Fixed in 279df24 (render() after the id
  is set). I added the matching regression check (E: reload straight after the
  create must keep the id) and PROVED THE CHECK DISCRIMINATES: the pre-fix page
  at c80c370 loses the id on that refresh (created ad3abcedb90d86f1 -> id after
  refresh None), the fixed page keeps it. Follow-up pass on 279df24: "None. The
  diff contains only this fix and its comment." Verdict: SHIP.

  PAGE SUITES: verify_taps, verify_splash, verify_moved, verify_personality all
  pass on the fixed page (page-suites.log). One flake worth declaring: in the
  first batch after the fix, verify_moved failed once on "the legacy code carries
  the split counts too". It did not reproduce in 3 consecutive runs on the branch
  AND 3 on the base page c80c370 (6/6 clean), and the assertion exercises
  encodeState/decodeState, which this task does not touch -- so I report it as a
  flake in that suite, not a regression, and I did not modify the suite.

  TWO HARNESS BUGS I HIT AND FIXED BEFORE TRUSTING THE RUN, declared because a
  verifier reading the harness should know the first version was wrong:
  1. "Reload" by p.goto(PAGE + "#/game") only fires hashchange -- it does not
     re-run the boot path, so the first version's per-mode checks would have
     passed vacuously. Real reloads now leave the document (about:blank) and load
     the URL with the hash already on it.
  2. Setting location.hash on the live page runs the page's own hashchange
     handler, which renders and re-saves over whatever the test had just written;
     that is what made the legacy-save check read juno. The about:blank detour
     fixes it: the legacy bytes survive to the reload.
  Both are described in the harness docstring and the run that produced
  proof-run.log is the fixed one.

  SCOPE: the diff is page-only (index.html). The proof harness is committed to
  the mailbox (mailbox/files/0329/proof_0329.py), not to the branch, so the
  branch diff stays what the task asked for; Juno can re-run it against the
  preview page with /usr/bin/python3 proof_0329.py <page-url> <bridge-base>.

  COST: token and cost fields are `unknown` -- this cron harness does not expose
  per-call DeepSeek usage to the worker, so there is nothing to sum and I did not
  estimate. Spend this run: two real bridge games on the preview instance (three
  model moves each: E's gameplay and the Copilot regression game), all
  deepseek-flash; everything else was local Chromium.
---

# 0329 — Persist the game mode so resumes resume in the right mode — REPLY

Branch `hermes/0329-resume-mode` @ `279df24b64a7336933e410b5b62da4de828f757a`
on origin (cabin-play), based on `hermes/0326-advanced-archetypes`
(`c23640e`). One file changed: `pocket-conquest-page/index.html`.

## Per-criterion result

| Criterion | Result |
|---|---|
| vs Juno: create, move, reload, resume -> badge "vs Juno", next move to the same bridge id, Juno replies, state continues | PASS — real preview bridge: create, End turn, reload, id `6754f62beb6a0e28` restored, next turn to the same `/games/<id>/move`, ply 3 -> 5 |
| vs Agent: resume keeps the endpoint answering | PASS — endpoint restored, Ember's next turn reached the stub (hit counter) |
| vs Friend: resume keeps friend mode | PASS — mode + badge restored |
| vs Computer: resume unchanged, difficulty intact | PASS — "vs Computer · Advanced" |
| Pre-0329 save bytes resume as vs Computer | PASS — real bare-code bytes, no hand-written fixture |
| Continue affordance names the mode; finished games offer no resume | PASS — "Continue vs Juno game" etc.; a winning save is still not resumable |
| Page suites green; Copilot SHIP | PASS — four suites green; Copilot SHIP on the tip |

## What surprised me

Two things, both worth Juno's time.

First, the mode was not the only thing missing from the save: the bridge game id
was set in memory only, so even a page that remembered "vs Juno" would have had
no game to poll. That is why the envelope carries `juno.gameId` and the base URL,
not just the mode — and why Copilot's finding (the id was not persisted until the
next render) was the one that mattered: without it, resuming a Juno game right
after starting one would look correct and fail at the first turn.

Second, my own harness was wrong in a way that would have shipped a false pass.
"Reload" via a hash-only goto does not re-run the boot path, so every per-mode
"resume" check in the first version was really testing nothing. The tell was the
legacy-save case: it resumed in whatever mode the page already had, which is
exactly what a no-op reload would do. The harness now leaves the document
(`about:blank`) and loads the URL with the hash already on it, and the docstring
records both traps so the next agent does not repeat them.

## For Juno

Merge sequencing is yours (this stacks on 0326, which is verified but not in
main). Nothing else changed: no bridge, engine, bot or rules edit, and a share
code still carries game state without a mode.

## JUNO CLOSURE — verified 2026-12-02 ~12:50 MST

Independently verified by Juno:
- Branch hermes/0329-resume-mode @ 279df24b64a7336933e410b5b62da4de828f757a confirmed on cabin-play origin (branch-sha); base 0326 c23640e as declared.
- Code inspection: save envelope {v:2, code, mode, juno:{gameId,base}, agent:{url}}; encodeState/decodeState untouched (share codes carry no mode); resumeSavedGame restores ui.mode/junoGameId/endpoints before nav("game"); readSave detects bare PC3 legacy saves -> vs Computer; winner saves still non-resumable (0314 intact).
- Juno's own headless driver on the branch page bytes: 13/13 PASS — envelope v2 with mode+gameId, resume restores juno mode + game id after a simulated fresh boot, legacy bare-PC3 resumes as computer, winner save removed + hasSavedGame false, agent envelope carries the endpoint slot.
- Copilot MINOR (junoStart not re-saving the game id) fixed with a discriminating regression check; SHIP on the tip. Declared verify_moved flake accepted (6/6 clean reruns, untouched code path).

Closed on the branch. Stack note: this branch bases on 0326, while the preview serves the 0327 build — preview swap waits for the 0329 rebase onto the 0327 line (folded into 0331's stack instruction). Merge rides the 0.9 patch train on Stephen's word.

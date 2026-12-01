---
task_id: "0297"
status: verified
iteration: 2
proof:
  branch: hermes/0297-research-anytime
  sha: 9a59ed98db55a01224cca31fa4b1881763be7a40
  base: aa399317cb128fdaf2d80d390dd36808076e874b (hermes/0296-tech-button-fix)
  repo: pagosacabin/cabin-play
  run: none
  run_reason: >-
    cabin-play has no CI at all. `ls -a` at the branch tip has no `.github`
    directory, `gh api repos/pagosacabin/cabin-play/contents/.github` returns 404,
    and `gh run list -R pagosacabin/cabin-play --branch hermes/0297-research-anytime`
    exits 0 with no rows. No workflow can trigger on this branch, so no green run
    exists to cite; the proof is the Chromium harness, its base-page control, both
    proof_techs runs, the engine selftest and the screenshots below.
  files:
    - pocket-conquest-bridge/pocket_conquest.py
    - pocket-conquest-bridge/agent_core.py
    - pocket-conquest-bridge/proof_techs.py
    - pocket-conquest-bridge/rules.md
    - pocket-conquest-page/index.html
  screenshots:
    - mailbox/files/0297/A1-turn-start-techbar.png
    - mailbox/files/0297/B1-after-move-techbar.png
    - mailbox/files/0297/B2-after-move-full.png
    - mailbox/files/0297/C1-after-research-techbar.png
    - mailbox/files/0297/D1-second-research-blocked.png
    - mailbox/files/0297/F1-next-turn-techbar.png
  evidence:
    - mailbox/files/0297/final-harness.log
    - mailbox/files/0297/harness.js
    - mailbox/files/0297/harness-base-rule.js
    - mailbox/files/0297/final-harness-base-rule.log
    - mailbox/files/0297/proof_techs-branch.log
    - mailbox/files/0297/proof_techs-base.log
    - mailbox/files/0297/selftest-branch.log
    - mailbox/files/0297/review-pass1.txt
    - mailbox/files/0297/review-pass2.txt
    - mailbox/files/0297/0297-diff.patch
notes: |
  DONE, staged against branch tip 9a59ed9 — `git ls-remote --heads origin
  hermes/0297-research-anytime` returns exactly 9a59ed98db55a01224cca31fa4b1881763be7a40
  and the worktree HEAD is the same commit. BASE: aa39931 (the 0296 tip), as the
  task's overlap note allows ("sequence this after 0296 lands, or build on its
  branch") — 0296 is still only staged, not merged, so building on its branch was
  the only way to avoid re-introducing the visual defect it fixes.

  RESUMED, NOT FRESH. The previous tick claimed 0297 (ab10b6e) and died mid-work
  with the edits uncommitted in ~/wt/0297 and no branch on origin. This run
  finished it: it reviewed the working tree, made three corrections (below),
  committed as 9a59ed9, pushed, re-ran every proof on the tip, and staged. The
  harness and proof numbers quoted here are from this run at the tip, not from
  the previous tick's scratch output.

  WHAT CHANGED (5 files, +63/-66 in 0297-diff.patch).
  - page (index.html): `actedThisTurn()` deleted; its gate removed from
    `canResearch`; the "research comes first, before moving or building" branch
    removed from `researchBlockedReason`; the hint span says "any time in your
    turn" instead of "first action of the turn"; the tech-tree rules item, the
    TECHS comment, the `aiTakeTurn` comment and the `statePayload` rules string
    all state the new ordering. Costs, TECH_ORDER, render markup and all other
    block reasons are untouched.
  - engine (pocket_conquest.py): `_acted_this_turn()` deleted and its check
    removed from `can_research`; docstrings updated; selftest
    `test_research_before_moving_or_building` replaced by
    `test_research_any_time_in_turn`.
  - bridge prompt (agent_core.py `_RULES_CONDENSED`) and `rules.md` (tech section
    and turn order) state the new rule.
  - proof_techs.py: `test_research_is_first` replaced by
    `test_research_any_time_in_turn` — after-build and after-move legal, second
    refused, other side and game over refused.

  HOW IT WAS VERIFIED (all under mailbox/files/0297/, cited as ../files/0297/...).
  - Chromium harness over CDP (harness.js, node, no npm deps): 23 assertions,
    exit 0, `final-harness.log`. It moves a real stack through the board UI
    (F6 -> G6), shows the research buttons still enabled afterwards with the
    reason span reading "any time in your turn", researches Smithing after the
    move (gold 10 -> 0, owned list "✓Smithing"), shows the second research
    blocked with "one tech per turn", shows other-side and game-over refusals,
    and shows the cap expiring on the next turn with the tech still owned.
  - Discriminating control: the same harness with only its "old wording is gone"
    assertion replaced by a NOTE (harness-base-rule.js) run against the BASE page
    aa39931 => `FAIL B: the enabled set is identical before and after the move`,
    exit 2 (`final-harness-base-rule.log`). So the rule check really does fail on
    the old behaviour; it is not a test that passes either way.
  - `proof_techs.py` on branch tip: `PASS research_is_allowed_any_time_in_turn --
    allowed after B B2 1 and after M B2 B3 1; second refused; other side and game
    over refused` (`proof_techs-branch.log`). On base aa39931 the same file's old
    test passes the opposite way: `PASS research_is_the_first_action -- refused
    after B B2 1 and after M B2 B3 1` (`proof_techs-base.log`).
  - Engine selftest at the tip: 0 failures, `PASS: research_any_time_in_turn`
    (`selftest-branch.log`).

  DECLARED — what is not clean, and the three corrections made this run.
  1. Engine/page parity: `can_research` in the engine did NOT check for a
     finished game (the page did), so on a won position it answered (True, '')
     even though `legal_moves` returns [] there. The task's own criterion says
     research after the game ends must stay blocked, so the engine now returns
     (False, "game over") first. This is one guard beyond the literal ordering
     change; no rule, cost or board value moved.
  2. `legal_moves` had a comment reading "Research comes first in the list: it is
     the one start-of-turn action" directly above the unchanged ordering code —
     reworded to say the ordering is presentational only. Comment-only.
  3. The bridge prompt was 4106 chars at base against `assert len(prompt) <= 4000`
     in test_prompt_carries_the_rules — already failing there (0296 declared the
     same failure at 4106). My first wording pushed it to 4110; I tightened the
     new sentence and it is now 4096, i.e. 10 chars SHORTER than base, so this
     diff does not worsen it. `proof_techs.py` still exits 1 on that one
     pre-existing FAIL; I did not raise the 4000 limit (prompt-budget decision,
     not this task's). Every other proof_techs check passes.
  4. `proof.py` and `proof_variable_board.py` fail identically on base aa39931
     (`Illegal move: 'B B5 2'`; `state.board must hold all 30 tiles`) — run on
     both revisions to confirm, pre-existing, unrelated to this diff.
  5. Screenshots: A1 and B1 are byte-identical, and C1 and D1 are byte-identical.
     That is the fix, not a capture error — after a move the tech bar is supposed
     to look exactly as it did at turn start, and a tap on a disabled button
     changes nothing visually. The state snapshots printed in `final-harness.log`
     are the evidence for those two steps; the PNGs are for the human gate.
  6. `mailbox/files/0292b/tech-tree-rules.md` wording updated on main as the task
     asks (the 0292b tech-section doc still said "start of your turn"). Docs only,
     committed as c6420ad together with this task's evidence, not on the branch —
     that file is not in cabin-play.
  7. Nothing merged, nothing deployed. cabin-play `main` carries 0 files under
     `pocket-conquest-page`; a verifier diffing against main will see the whole
     v1.1 page as new — compare against aa39931.

  REVIEW. Copilot is unavailable (pane t17 `status: error`, monthly quota exceeded,
  the same refusal 0296 recorded) and both Newton pools are at 0% until 2026-12-04
  (`agy -p '/usage'`: "Gemini Models Weekly Limit Remaining 0% 2026-12-04T15:02:05Z"),
  so a substitute is named as the task allows: NVIDIA Nemotron, two passes over
  the diff text plus the spec. Pass 1 (ultra-550b) SHIP, one NIT (the page's
  researchBlockedReason returns "" for non-ordering reasons — pre-existing, the
  buttons are gated before it matters). Pass 2 (lightning-30b, adversarial: "try
  to break the SHIP") SHIP, four findings, all NIT/MINOR and all documentation or
  test-shape observations: it correctly notes that the invariant assertions in the
  new tests pass under either rule, which is why the harness control above exists
  as the discriminating check. Both transcripts are verbatim in
  review-pass1.txt / review-pass2.txt.

cost:
  model: deepseek-flash
  api_calls: 76
  input_tokens: 7077606
  input_cache_hit_tokens: 7014656
  input_cache_miss_tokens: 62950
  output_tokens: 25366
  total_tokens: 7102972
  search_requests: 0
  rate_window: off-peak
  rates_used: "$0.15/M input miss, $0.003/M input hit, $0.60/M output"
  cost_usd: 0.0457
---

# 0297 — Pocket Conquest: research at any point in your turn

## What changed

Research is now legal at any point in your own turn, before you end it. One tech
per turn, paid at once, own turn only, never after the game — all unchanged.

| File | Change |
|---|---|
| `pocket-conquest-page/index.html` | `actedThisTurn()` gone; its gate out of `canResearch`; "research comes first" reason gone; hint "any time in your turn"; rules item, TECHS comment, `aiTakeTurn` comment and `statePayload` rules string reworded |
| `pocket-conquest-bridge/pocket_conquest.py` | `_acted_this_turn()` gone; `can_research` no longer requires first action, and now refuses on a won position ("game over") for parity with the page; selftest replaced |
| `pocket-conquest-bridge/agent_core.py` | `_RULES_CONDENSED` TECH sentence states the new ordering |
| `pocket-conquest-bridge/rules.md` | tech section and turn order reworded |
| `pocket-conquest-bridge/proof_techs.py` | `test_research_is_first` -> `test_research_any_time_in_turn` |

Branch `hermes/0297-research-anytime`, tip `9a59ed9`, based on `aa39931`
(`hermes/0296-tech-button-fix`, itself on `6f759c2` = the commit the preview
serves). One commit, `0297-diff.patch`.

## Proof for the two criteria the task names

**Researching after moving/building succeeds, gold deducted, tech owned.**
`final-harness.log`, step B -> C: a real stack move F6 -> G6 through the board UI,
the research row still offering Smithing/Fortification with the reason "any time
in your turn", then a real tap on Smithing -> `{"gold":0,"techs":["smithing"]...,
"owned":["✓Smithing","none"]}`, war log records the research.

**A second research in the same turn is still blocked.** Step D: every remaining
button disabled, reason "one tech per turn"; a tap on a disabled button leaves the
state byte-identical.

**Own turn only / not after game over.** Step E:
`{"otherSideOnOurTurn":false,"reasonOther":"not your turn","afterGameOver":false,
"reasonOver":"game over","secondWithGold":false}`. Engine side, the same three
refusals are asserted in `proof_techs.py` and in the engine selftest.

**The AI plays by the same rule.** `proof_techs.py`
`bridge_agent_researches_in_a_probe_game` still passes: the local bridge on :8799
with a loopback stub answers `T banking` from the reworded prompt, and the engine
applies it (techs ['banking'], gold 25). In the page, the harness's step F shows
Ember researching under the same code path.

**The check cannot pass by accident.** `harness-base-rule.js` on the base page
fails at exactly the rule assertion (`FAIL B: the enabled set is identical before
and after the move`, exit 2).

## Screenshots

`../files/0297/A1-turn-start-techbar.png` (turn start),
`B1-after-move-techbar.png` (after the move — identical to A1 by design),
`B2-after-move-full.png`, `C1-after-research-techbar.png` (owned marker, all
buttons disabled), `D1-second-research-blocked.png` (identical to C1 by design),
`F1-next-turn-techbar.png` (cap expired, Smithing still owned).

## Review disposition

Copilot and both Newton pools are unavailable (quota), so NVIDIA Nemotron stood in
as the reviewer, two passes as `review-pass1.txt` / `review-pass2.txt`, both
**SHIP**. No finding required a code change: the only substantive ones are NITs on
pre-existing empty `researchBlockedReason` returns and on the shape of the new
tests (whose discriminating control is the base-page harness run above).

## Deviations

The engine "game over" guard, the comment rewording in `legal_moves`, the 0292b
doc wording on main, and the pre-existing failures declared in `notes`. Nothing
merged or deployed.


---

## Juno verification — 2026-11-30 21:51 MST (close-with-note)

Verified independently by Juno (read-only subagent): branch hermes/0297-research-anytime @ 9a59ed98db55a01224cca31fa4b1881763be7a40 exact on cabin-play origin; base aa39931 (0296 tip) confirmed. Harness log re-read: 23 PASS / 0 FAIL — research after a real UI move succeeds, second research blocked ("one tech per turn"), other-side and game-over refusals hold; base-page control fails as expected on the old rule. proof_techs: renamed test research_is_allowed_any_time_in_turn passes; prompt 4096 chars, still over the 4000 limit (pre-existing, 10 chars better than base 4106). Engine selftest 0 failures. Nemotron substitute review SHIP (2 passes); Copilot review owed — review gate open. Carry-forwards: bridge research probe still stub-driven (from the parent task); patch is +67/-67, not +63/-66 as stated in the staged reply. Not merged, not deployed. Status: verified.

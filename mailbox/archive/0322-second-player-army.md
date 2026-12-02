---
task_id: "0322"
status: verified
iteration: 2
proof:
  branch: hermes/0322-second-player-army
  sha: 0ef1402aaf6ce2410004f377e0955ea539386142
  run: none
  run_reason: >-
    cabin-play has no CI. `ls .github` in the repo answers "No such file or
    directory", `gh api repos/pagosacabin/cabin-play/contents/.github/workflows`
    answers 404 Not Found, and `gh run list --branch hermes/0322-second-player-army
    -R pagosacabin/cabin-play` returns nothing -- no workflow can trigger on this
    branch, so there is no green run to cite. The proof is the branch tip plus the
    committed logs below.
  files:
    - pocket-conquest-bridge/pocket_conquest.py
    - pocket-conquest-bridge/agent_core.py
    - pocket-conquest-bridge/rules.md
    - pocket-conquest-bridge/proof_v11_board.py
    - pocket-conquest-page/index.html
  evidence:
    - mailbox/files/0322/setup-proof.log
    - mailbox/files/0322/engine-proofs.log
    - mailbox/files/0322/selftests.log
    - mailbox/files/0322/page-suites.log
    - mailbox/files/0322/docs-overflow.log
    - mailbox/files/0322/deploy.log
    - mailbox/files/0322/copilot-review-t17.txt
    - mailbox/files/0322/proof_0322_setup.py
    - mailbox/files/0322/deploy_verify_0322.py
notes: |
  DONE, staged against the branch tip 0ef1402 (git ls-remote --heads matches
  local HEAD). Five files changed; Copilot verdict SHIP with zero findings.

  SETUP: Ember's capital starts with 4 armies (Nordhold's stays 3) in v1.1 7x7
  games only. Engine side is BOARDS["v1.1"].capitals["F6"] -> ("R", 4); the page
  side gates on `shape.cols === 7 && sideForCap === "ember"` in newState().
  v1.0 6x5 is byte-identical in behaviour: BOARDS["v1.0"] is untouched and the
  page's 6-wide branch keeps 3/3 (proofs E2/P2 below).

  RULES TEXT on every surface, one substance per surface:
   - rules.md line 23-25: "Nordhold always moves first; Emberhold starts with 4
     armies to Nordhold's 3 as the second player's compensation. (A v1.0 6x5 game
     keeps the old 3/3 setup.)"
   - bridge prompt (_RULES_CONDENSED, the string proof_techs measures): a new
     leading "SETUP: Nordhold moves first; in v1.1 Emberhold starts with 4 armies
     to Nordhold's 3, the second player's compensation."
   - page Docs paragraph (index.html "How to play" -> The board): same substance,
     plus the log lines and the page's `rules` payload string.

  PROMPT BUDGET: the sentence cost 119 chars on a prompt that measured 3997/4000,
  so the condensed rules were tightened word-by-word -- 139 chars removed across
  seven passages, net +(-34), every rule clause kept (build, move/split/merge,
  assault rounds + ties + margin, pincer, END income, win condition, treasures
  (gold, reinforcements, relic), all four techs with costs, fog, barbarians
  including town occupation, town growth, strategy). proof_techs now reports
  3963 chars with the sentence present; the initial-position prompt is 3867.
  The literal was re-wrapped (it was hand-wrapped at uneven widths before), so
  the agent_core.py diff is mostly line reflow -- the only wording changes are
  the seven tightenings listed in the commit message and the new SETUP clause.

  PROOF, criterion by criterion (all logs committed under mailbox/files/0322/):
  * Fresh v1.1 game, engine: B2 S=3, F6 R=4 -- setup-proof.log E1. Page (Chromium
    driving the real page, fixedLayout(V11_SHAPE)): B2 nord 3, F6 ember 4 -- P1.
  * Fresh v1.0 6x5 game, engine 3/3 -- E2; page 3/3 -- P2.
  * Pre-change v1.1 share code: encoded by the BASE page (git show
    4b336a5:pocket-conquest-page/index.html, served beside the new one), loaded in
    the new page -> capitals come back 3/3 (codes carry explicit tile armies, so
    no migration) and doMove plays a real move afterwards (B2 3 -> B3 1, B2 2) --
    P3a/P3b/P3c.
  * Engine: both selftests (pocket_conquest.py rc 0, game_state selftest 0
    failures) -- selftests.log; proof_split_stacks, proof_v11_board, proof_v11_fog,
    proof_techs all 0 failures -- engine-proofs.log; proof_techs prompt check PASS
    at 3963 chars.
  * Page suites: verify_taps, verify_moved, verify_personality, verify_splash --
    168 PASS lines, 0 FAIL -- page-suites.log.
  * Rules sentence present on rules.md, the bridge prompt and the page Docs
    (grep + the prompt string is quoted above); also on the page rules string and
    both new-game log lines. Docs screen has no horizontal overflow at 320/390/480
    px -- docs-overflow.log.
  * Preview bridge redeployed from 0ef1402: nine deployed files sha256-match the
    git blobs at the tip, .integration-sha names the tip, unit active, /health ok,
    a fresh Juno-mode roundtrip created a game whose state reads B2 nord 3 /
    F6 ember 4, Juno answered "T smithing" (legal), and both the move reply and
    the poll still read ember's capital at 4 -- deploy.log. Live bridge 8767:
    same MainPID (1678369), same files before and after -- untouched.

  COPILOT: pane t17 reviewed 4b336a5..0ef1402 directly (no PR exists for a
  branch-only task). Prompt asked for numbered findings with severities and a
  final Verdict line. It answered: "1. None." with the reasoning that the engine
  change is v1.1-only, the page gates the extra army on 7-wide boards, old share
  codes restore their own armies, the wording is consistent and the prompt proof
  passes at 3,963 -- "Verdict: SHIP". Scrollback:
  mailbox/files/0322/copilot-review-t17.txt.

  DEVIATIONS / THINGS TO KNOW, declared:
   1. Surfaces beyond the three named: the page's `rules` payload string and both
      "New game." log lines said "each start with 3 armies" and would have been
      factually wrong on the new board, so they carry the new numbers too.
   2. proof_v11_board.py asserted `all(capital armies == 3)`; that assertion is
      now the explicit S:3/R:4 check, so the suite tests the new rule instead of
      contradicting it. No other test was touched.
   3. The compensation is scoped "in v1.1" in prose because the same rules string
      is shown to a v1.0 game, which still starts 3/3. Without the qualifier the
      prompt would contradict the board it describes.
   4. The preview redeploy restarted pocket-conquest-preview.service (that is the
      deploy); the live v1.0 bridge and its files were not touched.
   5. Cost: the harness exposes no per-call DeepSeek usage to this tick, so the
      cost block is marked unknown rather than estimated. One model call was made
      by the preview bridge during the roundtrip (the "T smithing" reply).

  No other balance or rules change; the turn-cap question stays out, as the card
  says. Branch only -- main merge still awaits Stephen's final-playtest word.
expect-reply-within: 6h
claimed_by: "cronrunner/c0be50a686c6"
claimed_at: "2026-12-02T14:30:28+00:00"
lease_until: "2026-12-02T16:00:28+00:00"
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
  rates_used: "not measurable -- the harness exposed no per-call usage objects to this tick"
  cost_usd: unknown
---

# 0322 — Second-player compensation: Emberhold starts with 4 armies (v1.1)

## Reply

**Branch** `hermes/0322-second-player-army` @ `0ef1402aaf6ce2410004f377e0955ea539386142`
(verified with `git ls-remote --heads origin`; local HEAD matches).
Base `4b336a5` (`hermes/0321-v11-release`). CI: none in this repo — see
`proof.run_reason`.

### What changed

| File | Change |
|---|---|
| `pocket-conquest-bridge/pocket_conquest.py` | `BOARDS["v1.1"].capitals["F6"]` = `("R", 4)`; `v1.0` untouched |
| `pocket-conquest-page/index.html` | `newState()` gives the ember capital 4 armies on a 7-wide board only; compensation sentence in the Docs paragraph, the page `rules` string and both "New game." log lines |
| `pocket-conquest-bridge/agent_core.py` | leading `SETUP: …` clause in `_RULES_CONDENSED`; seven word-level tightenings to stay under 4000 chars; literal re-wrapped |
| `pocket-conquest-bridge/rules.md` | setup paragraph carries the compensation and the v1.0 3/3 note |
| `pocket-conquest-bridge/proof_v11_board.py` | asserts S:3 / R:4 instead of "all capitals 3" |

### Criteria

| Criterion | Result | Evidence |
|---|---|---|
| Fresh v1.1 starts 3 (Nordhold) vs 4 (Ember) — page | PASS | setup-proof.log P1: `{'B2': ['nord', 3], 'F6': ['ember', 4]}` |
| Fresh v1.1 starts 3 vs 4 — engine | PASS | setup-proof.log E1: `{'B2': ('S', 3), 'F6': ('R', 4)}` |
| v1.0 6x5 unchanged (3/3) — page + engine | PASS | setup-proof.log P2 / E2 |
| Pre-change v1.1 share code loads and plays | PASS | setup-proof.log P3a/P3b/P3c (loads 3/3, then B2 3 → B3 1 leaves B2 2) |
| Compensation sentence on rules.md, bridge prompt, page Docs | PASS | quoted in `notes`; page Docs also checked for overflow at 320/390/480 px |
| Prompt ≤ 4000 chars with the sentence | PASS | **3963** chars (proof_techs `prompt_carries_the_rules`); initial position 3867 |
| Engine selftests + proof_split_stacks / proof_v11_board / proof_v11_fog / proof_techs | PASS | selftests.log, engine-proofs.log — all "0 failures" |
| Page suites verify_taps / verify_moved / verify_personality / verify_splash | PASS | page-suites.log — 168 PASS, 0 FAIL |
| Preview bridge redeployed and proven; live untouched | PASS | deploy.log — 9/9 files hash-match the tip, health ok, roundtrip state B2 3 / F6 4, live 8767 same PID and files |
| Copilot SHIP (or quota block) | PASS | copilot-review-t17.txt — "Verdict: SHIP", 0 findings |

### Final prompt char count

3963 for the widest fixture (proof_techs `rich_position`), 3867 for a fresh
initial position — both under the 4000 cap, both carrying the SETUP sentence.

### Copilot verdict

SHIP, zero findings, on `4b336a5..0ef1402` (pane t17, scrollback committed).

### Surprises

* The prompt had only 3 characters of headroom, so the compensation sentence
  needed real trimming rather than an append. Seven passages were tightened at
  word level with every rule clause kept; the diff reads large mainly because the
  literal was re-wrapped.
* The page's own `rules` payload string and the two new-game log lines are not
  among the three surfaces the card names, but they stated "3 armies each" and
  would have been wrong — they are updated and declared above.
* `newState()` with no argument builds a *random* layout (capitals move), so the
  headless checks pin `fixedLayout(V11_SHAPE)` to make the tile assertions exact.

## JUNO CLOSURE — verified 2026-12-02 ~07:50 MST

Independently verified by Juno:
- Branch hermes/0322-second-player-army @ 0ef1402aaf6ce2410004f377e0955ea539386142 confirmed on cabin-play origin (branch-sha).
- Page setup on branch bytes (headless, 20 random layouts): v1.1 starts nord 3 / ember 4; v1.0 6x5 stays 3/3.
- Engine: BOARDS["v1.1"].capitals["F6"] = ("R", 4); rules.md, bridge prompt SETUP clause, and page surfaces all carry the compensation sentence.
- Paired-seed audit re-run on the 0322 page (250 layouts, shipped arm): nord (first mover) 42.6% — reproduces the pre-implementation variant measurement exactly (106-143). The swapped arm is no longer a shipped configuration (compensation is faction-bound to ember, which never moves first), so the shipped arm is the governing number.
- Preview bridge roundtrip by Juno over Serve: health ok; created game 1b20cee580834ce6 reads ember capital 4 armies / nord capital 3.
- Prompt budget: 3963/4000 with the sentence (proof_techs, staged evidence).
- Copilot SHIP, zero findings (staged scrollback).

Closed. Preview page swapped to the 0322 build for Stephen's final playtest; merge to main + live deploy await his word. ntfy ping sent at close.

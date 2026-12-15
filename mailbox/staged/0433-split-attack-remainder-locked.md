---
task_id: '0433'
status: staged
iteration: 2
expect-reply-within: 24h
claimed_by: cronrunner/c0be50a686c6
claimed_at: '2026-12-15T23:10:59+00:00'
proof:
  branch: hermes/0433-split-attack-remainder
  repo: pagosacabin/cabin-play
  sha: 1eed7683c6d952d19a42135330f219128414eff7
  verified: git ls-remote --heads origin hermes/0433-split-attack-remainder = 1eed7683c6d952d19a42135330f219128414eff7, equal to the branch HEAD pushed
  run: none
  run_reason: pagosacabin/cabin-play has zero .github/workflows (ls absent; git ls-tree -r --name-only origin/hermes/0433-split-attack-remainder | grep .github = 0); no CI exists and no compiled artifact for ntfy.
  files:
  - pocket-conquest-page/js/01-board.js
  - pocket-conquest-page/js/02-engine.js
  - pocket-conquest-page/tests/proof_0433_split_attack.py
  applied_to:
  - preview https://nordtronics.io/pocket-conquest-preview/ -> js/02-engine.bad643aea5.js + js/01-board.<hash>.js (live bundle contains spendPortion)
  evidence:
  - mailbox/files/0433/proof-0433-after-1eed768.log
  - mailbox/files/0433/proof-0433-before-5f0c076.log
  - mailbox/files/0433/regress-0351-engine.log
  - mailbox/files/0433/regress-0369-board.log
  - mailbox/files/0433/regress-0369-board-before.log
  - mailbox/files/0433/regress-0378-merge.log
cost:
  model: deepseek-flash
  api_calls: 127
  input_tokens: 110272
  input_cache_hit_tokens: 18119296
  input_cache_miss_tokens: 110272
  output_tokens: 64520
  total_tokens: 18294088
  search_requests: 0
  rate_window: off-peak
  rates_used: $0.15/M input miss, $0.003/M input hit, $0.60/M output - DeepSeek off-peak
  cost_usd: 0.109611
  snapshot: 2026-12-15T23:22Z cumulative run snapshot (cronrunner state.db session_model_usage local-d0715810...); delta over the 0424 block (94 calls, $0.072507) is this task's 33 calls / $0.037104
notes: '0433 STAGED (worker-A, cronrunner/c0be50a686c6, 2026-12-15 16:10-16:25 MST). Root cause: finishAssault() called spendAll() on every participating stack, locking the unsent remainder (spent == armies -> movable 0). Fix: spendPortion() helper + finishAssault spends only surviving attackers (parts[i].left) in both capture and held branches; js/02-engine.js + js/01-board.js. Branch hermes/0433-split-attack-remainder tip 1eed768 (based on 5f0c076 = 0424 painted-forest-tile tip / current preview lineage so the preview deploy keeps 0424''s work; this branch carries 0424''s commits beneath the fix). New test tests/proof_0433_split_attack.py: 7/7 PASS on the fix, 1 PASS / 6 FAIL on base 5f0c076 (negative control; the passing case is the split-move control, which was already correct - so the defect class is assault-only). Existing suites equal to base: 0351 engine 35/0 both, 0369 board 49/2 both, 0378 merge 52/1 both. Bot uses the same doMove/runFullAssault calls (parity; committed[] still
  retires its stacks). Preview deployed and verified live (js/02-engine.bad643aea5.js contains spendPortion). CI none (zero workflows). Remaining: OpenCode review + Stephen''s playtest gate. Cost block is the cumulative run snapshot; 0424''s block carries the earlier snapshot.'
---

# 0433 — Split-attack locks the remainder stack (only attackers should be spent)

## Assignment
- Hermes: route to Newton/OpenCode seat; stage proof.
- Reviewer: OpenCode covers review seat.
- Juno: verification; Stephen playtest gates close.

## Context
Stephen playtest Dec 15, 2026 15:41 MST: split attack from a 20-stack sending 6 — the 6 go, but the remaining 14 are marked unable to move, though they were never involved in the attack. Stephen's rule: only the attacking portion is spent; the remainder keeps its move and can split-move elsewhere same turn.

## Task
1. Reproduce: stack 20, split-attack 6, remainder 14 cannot move/split.
2. Fix moved/spent tracking to the attacking portion only; remainder retains full move options (including further splits, each spent portion tracked separately).
3. Check split-move (non-attack) for same defect class; check bot uses same rule (fog/fairness parity).
4. Regression tests for split-attack remainder + chained splits.

## Success criteria
- Remainder moves after split-attack; attackers spent; tests green.

## Constraints
- Preview only; no live merge until Stephen playtests. Standard cost tier.

## Proof
- Branch + SHA, test output, before/after evidence, cost line.

## Reply format
Staged reply: root cause, fix, proof pointers.


## Reply — split-attack spends only the attacking portion (worker-A, 2026-12-15 16:10-16:25 MST)

**Status: staged.** Root cause found and fixed; the 14 left behind after a 20-stack
split-attacks with 6 now keep their move, and can split-move again the same turn.

### Root cause

`finishAssault()` in `js/02-engine.js` ended every assault (capture or held) with
`spendAll(S.tiles[p.id])` on each participating stack — `spendAll` sets
`t.spent = t.armies`, i.e. the WHOLE stack, including armies that never left the
tile. `makeAssault()` already tracks the sent slice (`parts[i].sent`/`.left`), but
nothing used it to scope the spend. Reproduced on the pre-fix tree (5f0c076): stack
20, split-attack 6, capture → origin `armies 14, spent 14, movable 0`; held with 1
loss → `armies 19, spent 19, movable 0`; held with all 6 dead → `armies 14, spent 14,
movable 0`. Screenshot symptom (remainder greyed out) is that `movable()` = 0.

### Fix (branch `hermes/0433-split-attack-remainder`, tip `1eed7683c6d952d19a42135330f219128414eff7`)

`pocket-conquest-page/js/01-board.js` — new helper next to `spendAll`:

```js
function spendPortion(t, n) {
  t.spent = Math.min(t.armies, (t.spent | 0) + Math.max(0, n | 0));
  t.immobile = Math.min(Math.max(0, t.immobile | 0), t.armies - t.spent);
}
```

`pocket-conquest-page/js/02-engine.js` — both `finishAssault` branches now spend
only the surviving attackers (`parts[i].left`), never the unsent remainder:

- capture: the advanced portion is already `to.spent = adv` on the destination;
  on the origin/support tiles only leftover support attackers (`p.left`) are spent.
  The main stack's remainder (14) stays at `spent: 0`.
- held: survivors of the sent slice are spent; the unsent remainder stays fresh.
- `clampStack` / `emptyTileOwnership` are kept exactly where they were, so the
  bridge invariants (`0 <= spent <= armies`, `immobile + spent <= armies`) hold.

`pocket-conquest-page/tests/proof_0433_split_attack.py` (new, 7 checks).

### Proof

- **Regression test, new tree (1eed768):** **7/7 PASS** —
  `mailbox/files/0433/proof-0433-after-1eed768.log`. Case 1: capture with 6 from 20
  → destination `armies 6, spent 6`; origin `armies 14, spent 0, movable 14`.
  Case 2 (chained split): the remainder split-moves 4 to another neighbour →
  origin 10 movable 10, destination 4 spent 4. Case 3 (held, 1 lost): origin
  `armies 19, spent 5, movable 14`. Case 4 (all 6 die): `armies 14, spent 0,
  movable 14`. Case 6 (support stack joined): support fully spent (`sSpent 8,
  sMovable 0`), main remainder movable 14. Case 7 (ember side): same rule through
  the same engine call.
- **Negative control, base tree (5f0c076):** the same test is **1 PASS / 6 FAIL** —
  `mailbox/files/0433/proof-0433-before-5f0c076.log`. The one passing case is the
  split-move control (case 5), which is the answer to "check split-move for the
  same defect class": **split-move was already correct** (`doMove`'s plain-move
  branch spends only `count` via `to.spent += count` and leaves `from` at
  `spent 0`), so the defect is assault-only and the test discriminates it.
- **Bot parity:** the computer uses the same `doMove`/`runFullAssault` engine calls
  (e.g. `05-ai.js:714,1469` send `movable(t)` or `garrisonCount(...)`); its
  `committed[id]` bookkeeping still retires a stack after its move, so no bot
  reuses the remainder unintentionally. Case 7 exercises the ember side.
- **Existing suites, identical to base:** `proof_0351_engine.py` 35 PASS / 0 FAIL
  (both trees); `proof_0369_board.py` 49 PASS / 2 FAIL on both trees (diff of FAIL
  lines empty); `proof_0378_merge.py` 52 PASS / 1 FAIL on both trees (diff empty).
  Logs in `mailbox/files/0433/regress-*.log`.
- **CI:** `run: none` — `pagosacabin/cabin-play` has zero `.github/workflows/`
  (`ls` absent; `git ls-tree -r --name-only origin/hermes/0433-... | grep .github`
  = 0), so a push starts no Actions run. No ntfy receipt (no compiled artifact).

### Preview (deployed, preview only)

`tools/build_runtime.py` + `tools/deploy_preview.sh` deployed 1eed768:
`https://nordtronics.io/pocket-conquest-preview/` now serves
`js/02-engine.bad643aea5.js` and `js/01-board.<hash>.js`; the live engine bundle
contains `spendPortion` (2 occurrences, grep on the fetched file).

**Branch base note:** `hermes/0433-split-attack-remainder` is branched from
`5f0c076` (0424's painted-forest-tile tip, i.e. the current preview lineage) so the
preview deploy does not revert the 0424 work; it carries 0424's commits beneath
this one. Stephen's playtest still gates the live merge.

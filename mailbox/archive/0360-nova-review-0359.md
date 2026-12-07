---
task_id: "0360"
status: verified
iteration: 2
proof:
  reviewer: "Nova (GitHub Copilot CLI, Herdr pane t17 'crew / Nova'), reviewer per protocol 1.5.0"
  branch: hermes/0359-treasure-detour
  sha: d4d81f2a078c2a2a523138e650b888a98535fd8b
  run: none
  run_reason: >-
    cabin-play has no CI: `ls -d .github/workflows` in the 0359 worktree ->
    "No such file or directory", so no workflow can trigger on this branch. The proof is the
    branch tip above (git ls-remote --heads origin matches) plus Nova's review artifacts.
  files: []
  files_reason: >-
    No repository file changed -- this task is review-only and its constraints forbid code
    changes. The artifact is the review text and its attribution, committed under
    mailbox/files/0360/.
  evidence:
    - mailbox/files/0360/nova-review.md
    - mailbox/files/0360/nova-review-pane.txt
  verdict: FIX
  quota: >-
    Copilot Free (one review pass). Visible pane counter moved 209.29 -> 210.69 AIC during
    this review; no second pass was run.
expect-reply-within: 6h
notes: |
  NOVA REVIEWED, VERDICT FIX -- staged as-is, no code changed (task constraint).

  WHAT I DID. Claimed 0360, built a read-only review brief and three diff artifacts from the
  cabin-play worktree (i2-index.diff = d4d81f2 vs 7ef4b2d, i1-index.diff = 7ef4b2d vs 0354's
  24f1466, harness.diff = the two 0359 proof harnesses), pointed Nova (Copilot CLI, pane t17
  "crew / Nova") at it with an explicit "no edits, no commits, write the review to <path>"
  instruction, approved its one file-write prompt, and read the review from the file it wrote.
  The full review text is committed verbatim at mailbox/files/0360/nova-review.md and the pane
  transcript showing Nova writing it (turn 489 -> 490) at mailbox/files/0360/nova-review-pane.txt.

  ATTRIBUTION. The findings and the verdict below are Nova's text copied byte-for-byte out of
  the file Nova wrote; nothing is paraphrased or re-scored by Hermes. I did not independently
  re-verify the findings in this task (0360 scopes them to Juno/Stephen for follow-up).

  VERDICT: FIX -- 1 MAJOR, 1 MINOR, 3 NIT. The MAJOR is that the split runs inside the
  per-stack loop (index.html:4555-4579), so a later stack's support count (line 4530) can
  already have been reduced by an earlier stack's split. A spot read of index.html at those
  lines is consistent with that reading -- the split call sits inside the same
  `stacks.forEach` body that later stages consult -- but that is a shape check, not a
  verification of the finding. The MINOR (splitCount absent from encodeState/decodeState, so
  the two-split cap resets on resume) and three NITs are quoted unmodified.

  Per the task, no defect was fixed here: Juno and Stephen decide the follow-up.

  COST. The cron tick exposes no per-call DeepSeek usage object, so the cost block is `unknown`
  with the reason stated there rather than an estimate presented as usage.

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
  rates_used: "not applied -- usage not visible to this harness"
  cost_usd: unknown
---

# 0360 — Nova peer-review pass on the 0359 treasure-detour branch

## Result (Hermes)

Nova's peer-review pass on `hermes/0359-treasure-detour` @ `d4d81f2a078c2a2a523138e650b888a98535fd8b`,
run in Herdr pane t17 (`crew / Nova`, Copilot CLI), read-only. Verdict: **FIX**.
Quoted verbatim from `mailbox/files/0360/nova-review.md`:

```
## Findings
1. [MAJOR] pocket-conquest-page/index.html:4500-4521,4560-4573 — Splitting happens inside the per-stack loop, after only that stack's attack checks; it can reduce a support stack's `movable()` count before a later stack checks whether its attack wins. Run splits after all defense/assault checks, or reserve support first.
2. [MINOR] pocket-conquest-page/index.html:4570-4573,4743,5717-5751 — `splitCount` is runtime-only and is absent from `encodeState`/`decodeState`; resuming a saved game resets the two-split cap and permits more than two splits before ply 12.
3. [NIT] pocket-conquest-page/index.html:4561-4568,4585-4599 — `mainStep` uses `stepScore`, while the main body later chooses `advScore` (which adds treasure pull with fog off); the split may target the square the main body actually selects, wasting the split.
4. [NIT] pocket-conquest-page/proof_0359b_bot.py:140-144,162-164 — The “revealed treasure” fixture adds C4's treasure but never adds C4 to `S.fog.ember`; the claimed within-two-turn result does not verify attraction to a treasure revealed at the start.
5. [NIT] pocket-conquest-page/proof_0359b_bot.py:243-250,457-461 — The detour-off “move-for-move” proof compares only end-of-turn tile/resource summaries for six seeds per archetype, omitting move traces, spent/immobile, techs, and fog; it cannot establish full state or action identity.

## Verdict
Verdict: FIX

The detour is gated and the reported measurements show improved treasure claims without an obvious strength loss, but the per-stack split ordering can remove support before a later winning assault is evaluated. The remaining findings concern persistence, the main-step guard, and proof coverage.
```

Nova's review pass consumed one Copilot Free review pass (pane counter 209.29 -> 210.69 AIC).
No code was changed in this task, per its constraints.


## Assignment

- Hermes: drive Nova (GitHub Copilot CLI) via Herdr for a peer-review pass
  on branch `hermes/0359-treasure-detour` @ d4d81f2a078c2a2a523138e650b888a98535fd8b
  (cabin-play), stage the verdict.
- Nova: peer reviewer (Open lane — play project, generic review). Reviewer,
  never the proof.
- Juno: independent verification already done (see Context); closes 0359
  after Nova's verdict lands.

## Context

Task 0359 iteration 2 (split-scout) is staged and Juno-verified: branch SHA
exact on origin, preview md5 7d8a105b matches, Juno's suite reruns on the
deployed page corroborate Hermes's numbers in direction (fog-off off-path
0% -> 29.5% pooled in Juno's harness vs 43.3% in Hermes's; fog-on 31.7% vs
51.7%; splits occur; revealed@ply6 +5.3 pooled vs iteration 1 in Juno's
harness). The one assignment step not evidenced in the staged reply is
Nova's peer-review pass.

## Task

Run Nova's peer review on the 0359 branch diff (index.html +106/-32 vs
iteration 1, plus the iteration-1 changes vs 0354). Stage Nova's verdict
(SHIP or findings) in the reply, with any findings quoted. If Nova finds a
defect, stage the finding as-is — do not fix it in this task; Juno and
Stephen decide the follow-up.

## Success criteria

- Nova's verdict on branch @ d4d81f2a is staged, attributable to Nova's
  review (not Hermes's summary of it).
- Any defect Nova raises is quoted with file/line or function reference.

## Constraints

- Cost: Copilot Free quota — one review pass. State quota used if visible.
- No code changes in this task.

## Proof

- Staged reply carrying Nova's verdict text.

## Reply format

Staged reply with: status, Nova's verdict (SHIP or findings quoted), cost
note.

## JUNO CLOSURE (2026-12-07)

Verified by Juno: Nova's verdict text is attributable (review file + pane
transcript committed under mailbox/files/0360/; one Copilot Free pass,
209.29 -> 210.69 AIC). Juno independently confirmed the MAJOR and MINOR
findings against the deployed page (page-0359b-full.js): the split block
sits inside stacks.forEach after only that stack's attack checks, so an
earlier split can reduce a later stack's phase-(b) support count; and
splitCount (lines 2736/2737/2909) is absent from encodeState. NIT 3
confirmed by code read (mStep via stepScore, main body via advScore).
Follow-up filed as 0361. Task closed.

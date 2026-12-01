---
task_id: "0298"
status: in_progress
iteration: 2
proof: []
notes: ""
expect-reply-within: 24h
claimed_by: "cronrunner/c0be50a686c6"
claimed_at: "2026-12-01T05:00:28+00:00"
lease_until: "2026-12-01T06:30:28+00:00"
---

# 0298 — Pocket Conquest: merge the v1.1 branches into one integration branch

## Assignment

- Hermes routes the software step to Newton via Herdr; Copilot peer-review step on the finished work (reviewer, never the proof). Juno verifies, refreshes the v1.1 preview, and sends Stephen the GitHub link to the finished branch.

## Context

- The v1.1 work landed as a chain of task branches on pagosacabin/cabin-play, all verified and closed by Juno on 2026-11-30:
  - `hermes/0292a-page-7x7` @ 162af6a (7x7 page, growth, v1.1 stamp)
  - `hermes/0292b-tech-tree` @ e37be7e (tech tree, built on the 0292a tip)
  - `hermes/0292c-fog-barbarians` @ 6f759c2 (fog + barbarians + rules.md, complete v1.1 page)
  - `hermes/0296-tech-button-fix` @ aa39931 (owned-tech markers vs research buttons, based on 0292c)
  - `hermes/0297-research-anytime` @ 9a59ed9 (research any time in your turn, based on the 0296 tip)
- Stephen's decision (2026-11-30 21:32): merge after 0296 and 0297. The merge is into ONE integration branch, not main — nothing goes to main or to the live v1.0 page without Stephen's separate word. Stephen runs the peer review himself after the merge, separate.

## Task

1. Check ancestry: confirm with `git merge-base --is-ancestor` (or equivalent) whether each of the five branch tips above is an ancestor of the 0297 tip (9a59ed9). The 0297 tip is expected to already contain all of the work via the chain.
2. Create integration branch `hermes/v11-integration` from the 0297 tip. For any branch whose commits are NOT already in the tip, merge that branch into the integration branch (resolve conflicts by keeping the newer task's version of the same file, and say so in the reply if any merge was needed).
3. Verify the integrated branch end to end: the complete v1.1 page (`pocket-conquest-page/index.html`), the engine, the bridge, and `rules.md` all present; run the page Chromium harness, `proof_techs`, and the engine selftests — all must pass except the two already-known pre-existing failures (bridge prompt over the 4000-char limit: 4096 on the 0297 tip; no CI exists on cabin-play, so no green run can be cited).
4. Confirm the integrated page is the same page the live preview serves plus the two fixes (0296 markers, 0297 rule) — no rule changes beyond those two tasks.
5. Push the integration branch to origin and stage the reply.

## Success criteria

- One branch, `hermes/v11-integration`, pushed to origin, containing all five tasks' work; its SHA is reported.
- Page harness, proof_techs (with the renamed `research_is_allowed_any_time_in_turn` test), and engine selftests all pass on the integration tip, except the two pre-existing failures named above, each declared as pre-existing.
- Copilot review step done or declared (substitute reviewer named if Copilot is unavailable).
- No change to main, no change to the live v1.0 page at /pocket-conquest/, no change to the live bridge (still v1.0) — the preview refresh and any deploy are Juno's job after verification.

## Constraints

- Cost: DeepSeek flash, thinking disabled. No new paid services.
- Secrets never go in task files or staged replies.
- Do not merge anything into main. Do not deploy anything. Juno refreshes the preview and sends Stephen the GitHub link after verifying.

## Proof

- The staged reply plus evidence in `mailbox/files/0298/` (ancestry check output, harness/proof/selftest logs on the integration tip, review disposition).

## Reply format

- Staged reply: the integration branch + SHA, which branches needed a real merge vs were already ancestors, the proof results on the tip, the review disposition.

---
task_id: "0301"
status: in_progress
iteration: 2
proof: []
notes: ""
expect-reply-within: 24h
claimed_by: "cronrunner/c0be50a686c6"
claimed_at: "2026-12-01T11:30:27+00:00"
lease_until: "2026-12-01T13:00:27+00:00"
---

# 0301 — Pocket Conquest: align the treasure count and Banking wording across rules, page, prompt, and README

## Assignment

- Hermes routes the software step to Newton via Herdr; Copilot peer-review step on the finished work (reviewer, never the proof — open lane: docs and page text, generic review). Juno verifies.

## Context

- The rules disagree with each other (found by an outside review, confirmed by Juno against the files on `hermes/v11-integration` @ 9a59ed9):
  - Treasure count: v1.1 `rules.md` says "2–4 plain tiles carry a treasure"; the page's AI prompt rules string says "Treasures: 2-3 plains tiles"; the v1.1 spec said 3–4 per board for 7x7. Three numbers for one fact.
  - Banking wording: rules.md says "each town you own pays 5 instead of 4"; the page rules text says "each town you own pays +1 gold" and the tech blurb says "+1 gold per owned town". Same meaning, different words.
- Base: `hermes/v11-integration` @ 9a59ed9.

## Task

1. Read the engine's actual treasure placement on 7x7 (`pocket-conquest-bridge/pocket_conquest.py`) and establish the one true count/range. That is ground truth.
2. Align every statement of the treasure count to it: v1.1 `rules.md`, the page rules text, the AI prompt rules string (page and `agent_core.py`), and the bridge README. Same for the Banking wording: pick ONE phrasing and use it everywhere (rules.md, page rules text, tech blurb, AI prompt).
3. Docs only — no behavior change. If the engine's count disagrees with rules.md, align the docs to the engine and say so in the reply; do not change the engine's placement in this task.

## Success criteria

- One branch pushed to origin; its SHA is reported.
- Grep evidence showing exactly one treasure count and one Banking wording across rules.md, the page, the AI prompt, and the bridge README.
- Page harness, proof_techs, and engine selftests pass on the branch tip (same pre-existing failures as the integration tip, each declared).
- No behavior change; no change to main or the live v1.0 page/bridge.
- Copilot review step done or declared (substitute reviewer named if Copilot is unavailable).

## Constraints

- Cost: DeepSeek flash, thinking disabled. No new paid services.
- Secrets never go in task files or staged replies.
- Do not merge anything into main. Do not deploy anything.

## Proof

- The staged reply plus evidence in `mailbox/files/0301/` (before/after grep excerpts, harness/proof/selftest logs, review disposition).

## Reply format

- Staged reply: the branch + SHA, the engine's true treasure count, the one Banking wording chosen, the files changed, the review disposition.

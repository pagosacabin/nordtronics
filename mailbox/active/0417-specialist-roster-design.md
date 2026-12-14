---
task_id: "0417"
status: in_progress
iteration: 2
expect-reply-within: 6h
proof: []
notes: "Stephen Dec 14, 2026: spin up specialist Hermes agents (profiles) pointed at chosen models, each loaded with the skill set its archetype requires. Design/inventory task first; build one seat at a time after Stephen picks."
claimed_by: "cronrunner/c0be50a686c6"
claimed_at: "2026-12-14T17:20:50+00:00"
lease_until: "2026-12-14T18:50:50+00:00"
---

# 0417 — Specialist roster design: map Hermes skills to archetypes

## Assignment
- Hermes: inventory + design proposal. No new profiles created, no skills installed/removed in this task. Stephen picks the first seat to build from the proposal.

## Context
Crew seats keep going dark on quota (Nova/Copilot until Jan 2, 2027; Newton weekly). Stephen's direction Dec 14: specialist Hermes agents, each a profile pointed at a chosen model (free lanes first, Qwen-on-Kaggle batch seat under evaluation in 0415/0416, DeepSeek stays), loaded with a narrow skill set per archetype. Narrow context = better at the one job, cheaper per run. Teaching ladder applies: encode verified procedures as skills, retest from a fresh session.

Archetypes Stephen named:
1. Security officer — locked-lane reviews (backend API, MQTT, captive portal, network-parsing firmware) against the 7-item checklist in mailbox/README.md.
2. Peer reviewer — the Copilot seat: GitHub-bound diffs/PRs, generic review. Reviewer, never the proof; Juno verifies independently.
3. Coder — Newton-shaped software work on a model whose quota we control.
4. Graphics — art pipeline: image compression, sprite/tile grounding checks, proof screenshots at readable resolution staging the exact condition.

## Task
1. Inventory the skills actually installed/available to Hermes (bundled, custom, crew-vault-encoded procedures). For each: name, one-line purpose, which archetype(s) it serves. Flag skills that exist but are unused, and archetype needs with no existing skill (gap list — what would need writing).
2. Profile mechanics: confirm how profiles isolate model config, skills, memory, and tools (cronrunner profile is the existing example). What does creating a new specialist profile actually involve, step by step? Any limits (concurrent profiles, shared state, mailbox access — specialists should NOT read the mailbox; Hermes routes to them like Newton/Nova).
3. Proposed loadout per archetype: model seat (free lane first; note where Kaggle batch fits vs always-on API), skill list, tool list, job description in one paragraph, and what proof its work must stage.
4. Recommendation: which seat to build first and why (biggest current gap per unit effort), with the build steps for that one seat only.

## Success criteria
- Complete skill inventory mapped to the four archetypes, gaps named.
- Profile creation mechanics stated from evidence (docs/config on the laptop), not assumed.
- One recommended first seat with concrete build steps; nothing built yet.

## Constraints
- Design only: no profiles created, no config changed, no skills installed.
- Free lanes first; any paid seat must be flagged with cost for Stephen's decision. The $10 OpenRouter deposit is never spent.
- Specialists never read the mailbox; routing stays Hermes -> specialist -> staged proof -> Juno verification.

## Proof
- Staged reply with inventory table, gap list, per-archetype loadouts, first-seat recommendation.

## Reply format
Stage to mailbox/staged/0417-specialist-roster-design.md with front-matter status, iteration, proof pointers, notes. Plain summary first.

## Amendment (Stephen, Dec 14, 2026, after filing)
Do not scope the inventory to default/bundled Hermes skills. Research external/community skills too — skill hubs, GitHub repos, community collections Stephen sees in videos — for each archetype (e.g. is there a dedicated peer-reviewer skill better than the default?). For each external candidate: source, what it does, maintenance/activity signals, license, and a security read before any install (skills are code/prompts that run with crew access — treat third-party skills as untrusted until reviewed; locked-lane checklist applies to the skill itself). Recommend candidates per archetype; install nothing in this task.

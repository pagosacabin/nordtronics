---
task_id: "0438"
status: in_progress
iteration: 2
proof: []
expect-reply-within: 24h
notes: ""
notes_2026_12_16: "Status 09:15 MST: worker-B claim stale (worker-B lane failing, 40 consecutive provider errors) - released. Routed to Newton seat (t48) for the read-only vetting report; Hermes stages the reply. ETA: staged by 14:00 MST today."
---

# 0438 — Vet Matt Pocock skills set for architecture seat

## Assignment
- Hermes: vet read-only, stage ranked report. Install NOTHING.
- Juno: verify, bring install decision to Stephen.
- Stephen: install approval.

## Context
0435 architecture vetting staged Dec 16. Stephen (Dec 16): Matt Pocock has architecture/software-development practice down; vet his set specifically before approving installs. Known family: grilling (engine), grill-me (wrapper), grill-with-docs (grilling + glossary/ADRs), codebase-design (deep modules), improve-codebase-architecture, to-spec, to-tickets, implement. Hermes bundled grill-me v2 already absorbed Pocock frontier mechanic — assess overlap honestly. Also Teknium official optional catalog picks: code-wiki (already in 0435 list), system-atlas, pr-lens, ast-grep.

## Task
1. Inventory mattpocock/skills full set: each skill, purpose, license, last activity, dependencies, paid-API needs.
2. Security-read each candidate SKILL.md (prompt-injection / exfiltration / destructive instructions) per 0427/0435 pattern.
3. Map overlap vs Hermes built-ins and 0435 install candidates (addyosmani subset, Nix2828, code-wiki/grill-me/one-three-one-rule/concept-diagrams). Flag duplicates; recommend one per slot.
4. Rank: install / install-later / skip, with seat composition for architecture seat (labeled Herdr pane per standing rule).
5. Include Teknium official optional picks assessment (system-atlas, pr-lens, ast-grep) in same ranking.
6. Blind PetFinder brief: Juno will place brief in repo; do not seek Juno concepts.

## Success criteria
- Ranked table with evidence files in mailbox/files/0438/.
- Zero installs; zero paid spend; free seats only.
- Explicit overlap verdicts vs 0435 list so Stephen approves one combined install list.

## Constraints
- Read-only vetting. No installs without Stephen approval.
- Cost: free/DeepSeek-flash tier only; report cost.

## Proof
- Staged reply with evidence pointers; branch/run none acceptable if declared.

## Reply format
Staged file: summary, ranked table, overlap verdicts, seat composition, cost.

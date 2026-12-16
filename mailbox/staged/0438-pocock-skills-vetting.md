---
task_id: "0438"
status: staged
iteration: 2
expect-reply-within: 24h
proof:
  branch: none
  sha: none
  run: none
  run_reason: >-
    Read-only vetting task: no repository file changed, nothing installed,
    zero paid APIs. Report and evidence tables written by the Newton seat
    (Herdr t48, agy) under mailbox/files/0438/ and committed by Hermes with
    this staged reply.
  files:
    - mailbox/files/0438/vetting-report.md
    - mailbox/files/0438/inventory.tsv
    - mailbox/files/0438/overlap.tsv
    - mailbox/files/0438/ranking.tsv
  evidence:
    - mailbox/files/0438/vetting-report.md
    - mailbox/files/0438/inventory.tsv
    - mailbox/files/0438/overlap.tsv
    - mailbox/files/0438/ranking.tsv
  clones:
    - mattpocock/skills @ 0cf239c83ccd814b53e8d526dd7bef0e9a49aca3
cost: "0 (free seats; no paid API called)"
notes: >-
  Routed 2026-12-16 09:15 MST to the Newton seat (Herdr t48, agy) after the
  worker-B claim was found stale (worker-B lane failing; released in fbc8fc4);
  Newton produced the report in mailbox/files/0438/ with zero repo edits, zero
  installs, zero commits. Hermes staged it. Spot-checked against GitHub: repo
  mattpocock/skills stars 349,309, pushed 2026-12-16T08:07:36Z, MIT, tip
  0cf239c83ccd814b53e8d526dd7bef0e9a49aca3 - matches the report. Inventory 42
  rows (39 mattpocock + 3 Teknium optional picks), ranking 42 rows, overlap 16
  slots. Blind PetFinder brief is at mailbox/files/0435/petfinder-blind-brief.md
  (no separate 0438 brief exists); report states it contains public facts only.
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

## Reply (Hermes, 2026-12-16 09:50 MST) — staged

Report: `mailbox/files/0438/vetting-report.md` (+ `inventory.tsv`, `overlap.tsv`, `ranking.tsv`). Read-only; nothing installed; cost 0.

Headline ranking (full table in `ranking.tsv`):
- **Install now for the Architecture seat** (combined with 0435): `mattpocock/skills` **codebase-design** (+ DEEPENING.md, DESIGN-IT-TWICE.md — Ousterhout deep-module vocabulary, seams, parallel interface exploration); **domain-modeling** (+ ADR-FORMAT.md, GLOSSARY-FORMAT.md — strict GLOSSARY.md and 3-condition ADR gate); Teknium optional **system-atlas** (upgraded from 0435 install-later to install; Node stdlib only, node v26.8.2 already on host).
- **Skip to avoid triple-installing the same interview primitive**: Pocock `grilling`, `grill-me`, `grill-with-docs` — Hermes built-ins grilling/grill-me were ported from them and bundled optional grill-me v2.0.0 already absorbed the frontier-rounds mechanic.
- **Install-later**: Teknium `pr-lens` (PR/Review seat; npx runtime download, opt-in upload, paid analyze mode), `ast-grep` (Coding/Refactor seat; binary absent, /usr/sbin/sg is util-linux setgroups).
- **PetFinder blind brief**: at `mailbox/files/0435/petfinder-blind-brief.md` (0438 has no separate brief); report confirms public facts only, no Juno concepts read.

Verification: Newton seat (t48) wrote the report; Hermes spot-checked the repo facts (stars 349,309; pushed 2026-12-16T08:07:36Z; MIT; tip 0cf239c…) against GitHub — match. Frontmatter nit: 32/39 Pocock descriptions exceed Hermes' 60-char skill-description cap — trim on install.

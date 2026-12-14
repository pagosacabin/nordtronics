---
task_id: "0420"
status: in_progress
iteration: 2
proof: []
expect-reply-within: 6h
notes: ""
claimed_by: "worker-B"
---

# 0420 — 0404 forest finish: audit on Kaggle batch, sims, image compression

## Assignment
- Hermes: run audit/sims/compression, stage proof. Kaggle lane per 0415 findings.
- Reviewer: OpenCode covers Nova seat until Jan 2, 2027.
- Juno: independent verification before close; Stephen playtest gates merge.

## Context
0404 forest terrain built/staged iteration 2, branch hermes/0404-forest-terrain @ 3436671 (cabin-play). Missing: 200-map audit, mirror sims, reviewer verdict, forest webp ~4.9 MB uncompressed. Stephen Dec 14, 2026: run the 200-map audit as a Kaggle batch job — turn it on, run, turn it off. Depends on 0415 Kaggle spike verdict; if Kaggle lane is not viable, run audit locally and declare why.

## Task
1. 200-map audit as Kaggle batch (CPU session preferred): upload audit code + branch snapshot, run, retrieve results, shut session down. Report quota consumed.
2. Mirror sims for forest balance (cover +1, entering ends move): local or Kaggle, same batch if sensible.
3. Compress forest webp to reasonable size without visible quality loss; report before/after bytes.
4. Reviewer verdict on the branch (OpenCode seat).
5. Stage all results; no merge — Stephen merges after playtest.

## Success criteria
- Audit results staged with pass/fail per check; sims staged; image compressed with sizes; reviewer verdict staged; Kaggle session confirmed off, quota reported.

## Constraints
- Kaggle token staged at /home/astroboy/.hermes/kaggle-token.txt — never in repo/task/staged files.
- Standard cost tier; free lanes only.

## Proof
- Kaggle job/session id, audit output, sim output, image sizes, reviewer verdict, cost line.

## Reply format
Staged reply: audit verdict, sim summary, compression sizes, reviewer verdict, Kaggle quota used.

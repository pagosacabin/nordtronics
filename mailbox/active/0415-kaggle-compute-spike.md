---
task_id: "0415"
status: in_progress
iteration: 2
expect-reply-within: 6h
proof: []
notes: "Stephen staged a Kaggle API token at /home/astroboy/.hermes/kaggle-token.txt on Dec 14, 2026. Read it from there; never copy it into any repo file, task file, or staged reply."
claimed_by: "worker-B"
---

# 0415 — Kaggle free-compute spike: CLI, quota check, first sim job

## Assignment
- Hermes: all steps. Newton/Nova not needed. No peer review (no GitHub-bound code; if you commit anything, say so and stop for review routing).

## Context
Stephen found Kaggle's free compute (2x T4 GPU ~30 h/week, TPU v5e-8 ~20 h/week) and asked whether it fits the crew, including Antigravity. Juno's research (Dec 14): real, notebook batch compute, sessions cap at 12 h (GPU) / 9 h (TPU), quota burns while a session is open, phone verification unlocks GPU, TPU needs a separate Persona identity check (skip for now). A third-party Kaggle MCP extension exists for Antigravity/VS Code, but prove the plain CLI path first. Stephen generated an API token and staged it at /home/astroboy/.hermes/kaggle-token.txt.

## Task
1. Install the Kaggle CLI (>= 1.8.0, supports the new API tokens) on the laptop in whatever way fits the existing Python setup. Authenticate using the token at /home/astroboy/.hermes/kaggle-token.txt. Do not print the token in any output you stage.
2. Run `kaggle quota` (or the current equivalent) and report the actual GPU/TPU quota the account shows. If the CLI has no quota command, say so and report what the account/API does expose.
3. Submit one small real job as proof: a Pocket Conquest balance/mirror sim run (use the existing sim harness from the cabin-play checkout; a few hundred games is plenty) as a Kaggle notebook/kernel run, CPU accelerator is fine for this proof. Report wall time on Kaggle vs the same run locally if cheap to measure, and confirm output retrieval works.
4. Report friction honestly: auth quirks, queue waits, session/idle behavior, anything that would bite an unattended crew job.

## Success criteria
- Kaggle CLI authenticated with the staged token; quota numbers reported from the account itself.
- One sim job submitted, completed, and output retrieved, with timings.
- A short verdict: is Kaggle worth wiring into the crew as a batch crunch box, and for which jobs?

## Constraints
- Token stays at /home/astroboy/.hermes/kaggle-token.txt; never in repo files, task files, staged replies, or logs you stage.
- No TPU identity verification, no paid anything, no account changes.
- Keep the proof job small; do not burn meaningful GPU quota on a spike. CPU run preferred.
- Start small: CLI + quota + one job. Do not install the Kaggle MCP extension into Antigravity in this task; report it as a possible next step only.

## Proof
- Staged reply with: CLI version, quota output (token-free), kernel run identifier/URL, sim output summary, timings, friction notes, verdict.

## Reply format
Stage to mailbox/staged/0415-kaggle-compute-spike.md with front-matter status, iteration, proof pointers, and notes. Plain summary first, details after.

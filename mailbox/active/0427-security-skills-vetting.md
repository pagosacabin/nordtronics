---
task_id: "0427"
status: in_progress
iteration: 2
proof: []
expect-reply-within: 24h
notes: ""
claimed_by: "cronrunner/c0be50a686c6"
claimed_at: "2026-12-15T17:51:01+00:00"
lease_until: "2026-12-15T19:21:01+00:00"
---

# 0427 — Vet pertinent security skills for the Security officer seat (defensive + own-perimeter offense)

## Assignment
- Hermes: security-read repos, stage vetting report. Install NOTHING.
- Reviewer: OpenCode covers review seat.
- Juno: independent verification; Stephen approves install list.

## Context
Stephen Dec 15, 2026 researched external Hermes security skills and directed: vet all pertinent skills. His doctrine: best defense is a good offense — penetration-test our own perimeter (nordtronics.io API, MQTT path, captive portal, firmware) the way he used to. Seat context: 0417 design, locked-lane 7-item checklist (no hardcoded secrets, bounds-checked inputs, auth every endpoint, TLS off-box, least privilege, fail-closed, pinned deps) remains the seat's core rule; external skills supply detection/offense tooling under it.

## Repos to vet (from Stephen's research)
Defensive/codebase: azizaeffendi/hermes-security-skills; mbot11/hermes-agent-security-skills; NousResearch/hermes-agent optional skills (oss-forensics).
Offensive/own-perimeter: Strategic-Automation/violin (supervised pentest profile, scope gates, signed evidence); handnewb/hermes-cybersec-lab; okyssta/skills (817 cyber skills — sample/assess, do not bulk-install).
Firmware/binary: zhaoxuya520/reverse-skill (firmware-pentest); brunofbloq/embedded-agent-skills (ESP-IDF/STM32/Zephyr/FreeRTOS/Renode).

## Task
1. For each repo: read SKILL.md files + companion scripts; run skills_guard/validator where available. Report per skill: what it runs (shell commands, binaries, network), what it touches, pertinence to our stack (backend API, MQTT, captive portal, ESP32 firmware, VPS).
2. Rank: install / install-later / skip, with reasons. Flag anything that phones home, needs credentials, or runs unscoped offense.
3. Propose the Security officer seat composition: checklist skill (self-written) + approved external skills + own-perimeter pentest scope gates (targets = Stephen's own systems only, supervised, evidence receipts).
4. Install nothing; Stephen approves the list first.

## Success criteria
- Per-repo vetting report with ranked install list and seat composition proposal; zero installs.

## Constraints
- Own systems only for any future offense; this task is read-only vetting. Secrets never in files. Standard cost tier.

## Proof
- Vetting report staged with per-skill findings, guard/validator output, cost line.

## Reply format
Staged reply: ranked list, seat proposal, risks.

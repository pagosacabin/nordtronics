---
task_id: "0429"
status: in_progress
iteration: 2
proof: []
expect-reply-within: 24h
notes: ""
claimed_by: "cronrunner/c0be50a686c6"
claimed_at: "2026-12-15T19:36:30+00:00"
lease_until: "2026-12-15T21:06:30+00:00"
---

# 0429 — Install approved security skills + stand up Security officer seat

## Assignment
- Hermes: install, build seat, stage proof.
- Reviewer: OpenCode covers review seat.
- Juno: independent verification before close.

## Context
Stephen Dec 15, 2026 approved the 0427 install list: mbot11 all 12 defensive skills + official oss-forensics (already local). Install-later (brunofbloq, reverse-skill subset, Violin) and skip (azizaeffendi, handnewb, okyssta-bulk) stay untouched. Seat design from 0417: Security officer first, DeepSeek Flash, locked-lane 7-item checklist (no hardcoded secrets, bounds-checked inputs, auth every endpoint, TLS off-box, least privilege, fail-closed, pinned deps) as self-written core skill.

## Task
1. Install mbot11's 12 skills exactly as vetted in 0427; confirm oss-forensics present. Validator/guard output in proof.
2. Write the locked-lane checklist skill (7 items, pass/fail each) and compose the Security officer seat: checklist + mbot11 + oss-forensics + github/code-review. Narrow skill set only.
3. Smoke-test the seat on one real locked-lane target (backend API or MQTT path): staged checklist verdict with evidence per item.
4. Routing: locked-lane reviews go to this seat; note how Hermes invokes it.

## Success criteria
- Skills installed as vetted, seat composed, smoke-test verdict staged.

## Constraints
- Nothing beyond the approved list installs. Own systems only. Standard cost tier.

## Proof
- Install list + validator output, seat composition, smoke-test report, cost line.

## Reply format
Staged reply: installed, seat shape, smoke verdict.

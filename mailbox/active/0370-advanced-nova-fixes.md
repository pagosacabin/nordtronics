---
task_id: "0370"
status: in_progress
iteration: 2
proof: []
notes: "Filed 2026-12-08 at Stephen's direction: Nova's 0362 review returned FIX with 2 MAJORs in the Advanced bot's attack logic. Stephen's playtest verdict (difficulty good) stands; this follow-up fixes the defects, re-measures, and re-deploys for his spot-check."
expect-reply-within: 6h
claimed_by: "cronrunner/c0be50a686c6"
claimed_at: "2026-12-08T23:43:43+00:00"
lease_until: "2026-12-09T01:13:43+00:00"
---

# 0370 — Pocket Conquest: fix Nova's two 0362 MAJORs, re-measure Advanced

## Assignment

- **Hermes:** fix both defects, add regression tests, re-run the 0362 measurement blocks, deploy to preview, stage proof.
- **Nova:** re-review; SHIP required to close.
- **Juno:** verify branch SHA, test counts, sim table against 0362's declared numbers; Stephen's spot-check gates the close.

## Context

0362 (Advanced-hard) staged 2026-12-08 on Stephen's playtest verdict: difficulty good, reactive pressure, 49-stack town race. Nova's review (mailbox/files/0362/nova-review.md) returned FIX with two MAJOR findings in the Advanced attack logic, staged un-fixed per 0362 criterion 5:

1. **Town-strike skips minRatio:** the town-attack path bypasses the minimum force-ratio gate that other assaults respect.
2. **EV/send mismatch:** the expected-value evaluation models `myCount` but the assault sends `garrisonCount` — the bot sometimes fights with a force it never evaluated.

0362's declared measurements (the baseline this task re-measures against): mirror pooled 58.7% (bar 65%, declared FAIL), tier separation vs Normal fog-on 72.0% (PASS), thin attacks 5.3% (down from 25.6%).

## Task

Branch `hermes/0370-advanced-nova-fixes` off the current preview stack tip at build time (0369's branch if it has landed, else `hermes/0368-playtest-fix-round` @ `84b7026`). State the base in the staged reply. Logical commit slices.

### Fix 1 — Town-strike respects minRatio

The town-attack decision path applies the same minimum force-ratio gate as other assaults. Regression test: a town strike below minRatio does not launch; at/above it, behavior unchanged.

### Fix 2 — EV evaluates the sent force

The expected-value computation and the assault dispatch use the same army count. Regression test: for a staged assault, the count entering the EV model equals the count sent (assert in test, both town and non-town targets).

### Re-measure

Re-run the 0362 measurement blocks on the fixed build: mirror pooled (fog on and off, per archetype), tier separation vs Normal (fog on/off), thin-attack rate. Report against the 0362 baseline above. No new bar is imposed — Stephen's playtest is the gate — but flag any large swing in either direction (mirror moving >5 points, any archetype collapsing, thin attacks climbing back toward 25%) with a plain explanation of which fix caused it.

## Success criteria

- Both regression tests pass and are in the suite.
- Sim table reported against the 0362 baseline; large swings flagged with causes.
- Nova re-review: SHIP.
- Suites green: engine, undo, validation, drama/fog.
- Preview deploy serves the fixed build; back-outs preserved; live 0.8 untouched.
- No change to Normal/Noob behavior, rules, or balance constants beyond the two fixes (declared if otherwise).

## Constraints

- The fixes make the bot's decisions internally consistent; they are not a difficulty retune. If re-measurement suggests a retune is warranted, report it — do not retune in this task.
- Cost: routine tier; sims are the long pole.

## Proof

- Branch name + tip SHA on origin, base branch stated.
- Test counts including the two new regression tests.
- Sim table vs 0362 baseline.
- Preview md5; back-outs and live 0.8 unchanged.
- Nova's re-review verdict.

## Reply format

Staged reply with front matter (`status: staged`, iteration, proof pointers, notes). Notes: the sim deltas in plain words and anything Stephen should watch for in his spot-check.

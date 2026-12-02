---
task_id: "0318"
status: in_progress
iteration: 2
proof: []
notes: "Filed 2026-12-02 01:2x MST from Juno's vetting of Claude's repo review (Stephen forwarded). Claude's barbarian+militia capture bug does NOT reproduce on the integrated branch (0300 ordered-group assault; Juno ran 70 engine scenarios, all pass). The real residual: page town growth regrows militia under barbarian occupation while the engine skips it and rules.md says an occupied town has 0 militia — vs Computer and vs Juno currently play different town rules. Base: hermes/0315-splash-home @ 2b1617d1."
expect-reply-within: 6h
claimed_by: "cronrunner/c0be50a686c6"
claimed_at: "2026-12-02T10:06:35+00:00"
lease_until: "2026-12-02T11:36:35+00:00"
---

# 0318 — Town growth must skip barbarian-held towns (page/engine/rules alignment)

## Assignment
- Hermes: fix page town growth, add the both-defenders rules sentence on all surfaces, prove with regressions.
- Juno: independent verification (growth scenarios + co-occupied assault on page and engine), then close.

## Context
Claude's review claimed a player attacking a town holding both militia and barbarians takes the tile and leaves the barbarians on it. That was the pre-0300 failure; the integrated engine fights the groups in order (militia, then barbarians) and captures only when both clear, and the page does the same sequentially via defenseOf(). Juno verified: 70 engine assault scenarios pass, captures clear both groups.

The live defect is how the co-occupied state arises on the page: `growTownsIfDue()` adds militia to every town under the cap, including barbarian-occupied ones. The engine skips growth on barbarian tiles (pocket_conquest.py, "Growing it was how a town reached militia 3 while held"), and rules.md states "An occupied town has 0 militia and never holds a stack, so the only thing defending it is the barbarian stack itself." Page growth therefore (a) breaks the stated rules in vs Computer, and (b) diverges from the engine that referees vs Juno.

## Task
1. Branch `hermes/0318-barbarian-town-growth` off `hermes/0315-splash-home` @ 2b1617d1.
2. Page: `growTownsIfDue()` skips any town with `barbarians > 0` (growth resumes normally once the barbarians are destroyed — the town is then ownerless with 0 militia and regrows, per rules.md).
3. Rules sentence, canonical wording on all three surfaces (rules.md Barbarians section, the page's bridge-prompt rules string, the page Docs screen): a town held by barbarians has 0 militia and does not regrow until the barbarians are destroyed; if militia and barbarians are ever both present, an attacker must clear both groups to take the town. Keep the sentence identical in substance across surfaces (0301 lesson); the prompt string must stay ≤ 4000 chars (0312 measured 3995 — trim elsewhere if needed and report the count).
4. Regression proofs (committed under `mailbox/files/0318/`):
   - Page headless: barbarian-held town's militia stays 0 across ply 3/6/9 growth ticks; an unheld town grows on schedule; after the barbarians are destroyed the town regrows.
   - Co-occupied assault: page and engine scenarios (militia 2 + barbarians 2, strong and weak attackers) — capture only when both groups clear; no owned tile ever carries barbarians; engine normalise accepts every outcome.
   - Page suites (verify_taps, verify_moved, verify_personality, verify_splash) green; engine selftests green.

## Success criteria
1. Page growth skips barbarian-held towns; regrowth after liberation works.
2. The both-defenders sentence present and consistent on rules.md, prompt string, and Docs screen; prompt ≤ 4000 chars with the count reported.
3. Regression proofs committed and green on page + engine.
4. No other rules or balance changes.

## Constraints
- Growth + wording only: no assault-order changes (page fights barbarians first, engine militia first — with growth fixed, co-occupation is unreachable in normal play and the order is moot; leave both as they are).
- Cost: DeepSeek-flash tier.

## Proof
- Branch tip SHA on origin (Juno verifies against origin herself).
- Committed logs under `mailbox/files/0318/`.

## Reply format
Staged reply with: branch SHA + base; the growth change; the canonical sentence as written on each surface; prompt char count; proof results; reviewer + verdict; anything left unverified, named plainly.

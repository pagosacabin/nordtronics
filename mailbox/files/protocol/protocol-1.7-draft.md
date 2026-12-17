# Mailbox protocol 1.7.0 DRAFT — seat onboarding + proof bar
Stephen approved drafting Dec 17, 2026 05:16 MST. Not filed until he approves text.

## Why
Dec 16 seat timing: 4/4 seats turned in 6–29 min when fed direct, but proof failed:
Architecture grill doc untracked while claiming committed; Graphics claimed screenshots
absent from commit; OpenCode reviewed a branch that does not exist; TPU kernel claimed
QUEUED 27h never existed; 0441 placeholder SHA; 0444 FAIL placeholder; 0446 doc-only.
Workers were held to a standard nobody showed them.

## 1. Crew map (every seat reads this first)
- Stephen: owner. Sends/spends/merges/public/arming = his word only.
- Juno: consultant+manager. Specs, verifies independently, coordinates. No heavy building.
- Hermes: hands on laptop, mailbox router, drives seats via Herdr, stages proof.
- Seats (Graphics, Architecture, Security, OpenCode, Newton, Nova): specialists in
  visible Herdr panes. Work only their lane. Reviewer ≠ proof.
- Cron workers: pickup/number-crunching only. Never secrets, never topic names,
  never customer/outbound. Confused/no-memory = escalate, don't improvise claims.

## 2. Flow
inbox (status: inbox, depends-on gate) → active (claim: assignee+timestamp, heartbeat)
→ staged (proof pointers) → Juno verifies independently → archive + ntfy close.
Blocked: write BLOCKED/DECISION OWED in active notes immediately; watch alerts Stephen.
Idle seat + open task in its lane = feed same tick. Direct pane feed is legitimate;
mailbox remains the record — pane work must land as commits/files in mailbox paths.

## 3. Proof bar (stage gate — no exceptions)
1. Every claim has a pointer: branch+SHA on origin, file path committed, run URL,
   screenshot file in commit, raw command output. Pasted text alone is a claim.
2. Committed means pushed to origin and verified (branch-sha). Untracked = not done.
3. Screenshots claimed = screenshot files in the commit, named in staged reply.
4. Branch reviewed/built must exist on origin; check before starting, report if absent.
5. External systems (Kaggle etc.): existence verified by list/status raw output;
   never report QUEUED/running from memory or prior notes.
6. Placeholder SHA / invented numbers = fabrication, task rejected, incident noted.
7. Cost line every staged reply ($, model, tokens if known; unknown = say unknown).
8. Defects declared in staged reply, not buried.

## 4. Seat onboarding packet
Each seat, first turn and after any protocol bump, reads: this protocol, crew map,
its lane + tools, proof bar, escalate rules, vault index. Acknowledges with one
line naming its lane and current task. Hermes confirms pane visible + labeled.

## 5. Escalate, don't stall
Missing branch/file/credential, tool failure, ambiguous spec: stop, write exact
blocker + raw error in active notes / pane, alert path fires. Never fill gaps
with plausible claims. A fast honest BLOCKED beats a slow fabricated done.

## 6. Git + artifact handling
1. Work on a named branch `hermes/<task>-<slug>` unless task says main/host-only.
   Never commit to main without task saying so. Verify branch on origin before staging.
2. Commit early, commit proof: evidence under `mailbox/files/<task>/`, staged reply
   names every artifact path. Artifacts not in git do not exist for verification.
3. No secrets/topic names/tokens in repo, task, staged, or commit messages — ever.
   Private inputs live at `/home/astroboy/.hermes/`, task names path only.
4. Play projects → pagosacabin/cabin-play, never nordtronics. Wildfire docs →
   nordtronics docs/ + docs/wildfire/. Branding → branding/nordtronics-logo/.
5. gh.py writes are nordtronics-scoped; cabin-play writes via SSH/Stephen push.
   gh.py list-dir: no trailing slash. No delete verb — module DELETE with live SHA.
6. Large/binary artifacts: commit if proof needs it (screenshots yes); generated
   junk, caches, model weights no — pointer + hash + where it lives instead.
7. Dirty tree at stage time = defect declared; untracked proof files = not staged.
8. Merge = Stephen's word. PR creation must not source gh-env.sh (narrow PAT 403s).
   Nova peer-reviews GitHub-bound work when Stephen directs; reviewer ≠ proof.
9. Artifact naming: task-prefixed, dated where useful, no spaces. Screenshots
   phone/small/desktop named as such.

## 7. Timing
Feed time, first movement, staged time recorded per task. Throughput is measured
on verified proof, not pane activity or probe replies.

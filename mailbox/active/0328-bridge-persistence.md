---
task_id: "0328"
status: in_progress
iteration: 2
proof: []
notes: "Filed 2026-12-02 10:48 MST on Stephen's word (\"File the bridge-persistence follow-up\"). Origin: Copilot's 0324 release-pass MAJOR finding — the bridge GameStore is in-memory, so a restart loses the per-game capital map and the next move on a randomised board is refused 400 (page falls back to vs Computer). 0324 fixed the README to match reality and deferred persistence as a follow-up decision; Stephen took it. Locked security lane (backend API): Copilot 7-item checklist applies."
expect-reply-within: 6h
claimed_by: "cronrunner/c0be50a686c6"
claimed_at: "2026-12-02T18:36:32+00:00"
lease_until: "2026-12-02T20:06:32+00:00"
---

# 0328 — Persist the bridge game store across restarts

## Assignment
- Hermes: implement, prove (incl. a real restart mid-game), stage with proof.
- Copilot (via Hermes/Herdr): peer review, **locked lane** — 7-item security checklist (no hardcoded secrets, inputs bounds-checked, auth on every endpoint, TLS off-box, least privilege, fail-closed errors, pinned deps), pass/fail each.
- Juno: independent verification, report to Stephen. Merge + bridge redeploy on Stephen's word, as usual.

## Context
The bridge (`pocket-conquest-bridge/`, live on 127.0.0.1:8767, preview on 8768) keeps games in an in-memory GameStore, including the per-game capital map a randomised board needs. A service restart or redeploy forgets every live game: fixed-board games re-adopt (with the captured-capital caveat), randomised boards get a 400 on the next move and the page offers the vs Computer fallback. 0324 documented this honestly; this task removes the limitation. The unit currently runs `ProtectHome=read-only` with no StateDirectory, so persistence needs a writable state path designed into the unit, not just code.

## Task
1. Branch `hermes/0328-bridge-persistence` off `main` @ 6d0865f.
2. Persist the store: on every mutation (create, move), write the full store (games + capital maps) to a state file under a per-instance state directory; load it on startup. Writes are atomic (temp file + rename). State file mode 600. The state file holds game data only — no secrets, no API key (key handling unchanged).
3. Unit change: give each instance its own writable state dir (systemd `StateDirectory=` or an explicit path under `~/.local/share/pocket-conquest-bridge/`), keeping the rest of the hardening (ProtectHome posture adjusted only as far as the state path requires; least privilege). Live and preview instances must not share a state file.
4. Failure behavior: missing state file → start empty (today's behavior). Corrupt/unparseable state file → log it, start empty, never crash-loop; the bad file is preserved (renamed aside) for inspection rather than silently overwritten.
5. Update the bridge README's restart/recovery section to the new truth (restart preserves games; what a corrupt state file does).
6. No API contract change: endpoints, request/response shapes, error codes, and the rules prompt are untouched. Page untouched.

## Success criteria
- Restart proof against the real server: create a randomised-board game, play a move, restart the unit, next move succeeds and the game continues from the same state (the 0324 probe scenario, end to end).
- Fixed-board game across restart: still works, including the captured-capital caveat behavior unchanged or improved with the improvement declared.
- Corrupt-state proof: garbage in the state file → service starts, /health ok, bad file preserved aside, new games work.
- State file: mode 600, atomic writes (no torn file under a kill mid-write — prove by kill -9 during a write loop or equivalent), per-instance isolation (live state never appears in preview and vice versa).
- Existing bridge proofs still pass (proof_roundtrip, proof_techs prompt ≤ 4000 chars unchanged); no page change.
- Copilot locked-lane SHIP with the 7-item checklist answered, or the quota block staged plainly.

## Constraints
- Task branch only; never main. Merge + redeploy of both bridges on Stephen's word after Juno verification.
- Do not weaken unit hardening beyond the state path; declare every unit diff line in the staged reply.
- Cost: DeepSeek flash tier as usual; no new spend.

## Proof
Branch SHA on origin; restart-mid-game transcript; corrupt-state transcript; state-file perms + atomicity evidence; unit diff; README diff; proof logs under mailbox/files/0328/; Copilot locked-lane verdict with checklist.

## Reply format
Staged reply: branch + tip SHA, per-criterion pass/fail with evidence pointers, unit diff lines, Copilot checklist verdicts, anything that surprised you.

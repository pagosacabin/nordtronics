---
task_id: "0328"
status: verified
iteration: 2
proof:
  branch: hermes/0328-bridge-persistence
  sha: 9237f4029577f91d69a552066126616369ec2411
  run: none
  run_reason: >-
    cabin-play has no CI at all — `ls .github` in the branch worktree answers
    "No such file or directory", so no workflow can trigger on this push, and
    `gh run list --branch hermes/0328-bridge-persistence -R pagosacabin/cabin-play`
    returns nothing. The proof is the branch tip SHA, the committed proof logs
    below, and the Copilot locked-lane verdict on that same SHA.
  files:
    - pocket-conquest-bridge/game_state.py
    - pocket-conquest-bridge/server.py
    - pocket-conquest-bridge/pocket-conquest-bridge.service
    - pocket-conquest-bridge/pocket-conquest-preview.service
    - pocket-conquest-bridge/README.md
    - pocket-conquest-bridge/proof_0328.py
  evidence:
    - mailbox/files/0328/proof-run-2nd-tick.log
    - mailbox/files/0328/regress-2nd-tick.log
    - mailbox/files/0328/copilot-review-9237f40.txt
    - mailbox/files/0328/unit-diff.txt
cost:
  model: deepseek-flash
  api_calls: unknown
  input_tokens: unknown
  output_tokens: unknown
  total_tokens: unknown
  search_requests: 0
  rate_window: off-peak
  cost_usd: unknown
notes: |
  DONE on a branch; not merged and not deployed (merge + redeploy are Stephen's
  word, per the task). Copilot locked-lane SHIP on the exact tip, all 7 items PASS.

  THIS RUN RESUMED A DEAD TICK. The pickup commit claimed 0328 at 18:36:32Z
  (iteration 2) and the previous tick built and pushed the work, then died before
  staging — no reply and no evidence commit existed. I re-verified rather than
  re-quoting: the branch tip was already on origin (cb49bd4), so I re-read the
  whole diff, re-ran the proof suite myself (fresh log in evidence), and made one
  correction the review story had left behind.

  WHAT CHANGED (6 files, +593/-17 vs 6d0865f):
  - game_state.py: GameStore takes an optional state_path. Every mutation
    (create/adopt/put) writes the whole table — games plus per-game capital maps —
    atomically (temp file in the same directory, fsync, os.replace, 0600), then
    rolls the mutation back and raises StoreWriteError if the write fails. Startup
    loads the file; a missing file starts empty; an unparseable or malformed file
    is renamed to games.json.corrupt-<epoch> and preserved, and the store starts
    empty without crashing. Temp files left by a killed writer are swept at start.
    With no state_path the store is purely in memory, exactly as before.
  - server.py: derives the state file from PC_BRIDGE_STATE_FILE, else systemd's
    STATE_DIRECTORY, else ~/.local/state/pocket-conquest-bridge/games.json; adds a
    StoreWriteError handler that answers 503 + Retry-After: 1 and closes the
    connection, so a move is never answered 200 when it exists only in memory
    (Copilot pass 1 finding).
  - Units: one added `StateDirectory=` line each (pocket-conquest-bridge /
    pocket-conquest-preview). ProtectHome=read-only is untouched, which is the
    only change to the hardening posture: systemd makes exactly that one path
    writable and exports it as STATE_DIRECTORY. Every unit diff line is in
    mailbox/files/0328/unit-diff.txt.
  - pocket-conquest-preview.service did not exist in the repo before; it is added
    so both instances' state dirs are reviewable together. The host copy in
    ~/.config/systemd/user/ remains the deployed one, and unit-diff.txt diffs the
    committed file against it.
  - README: the restart/recovery section now states the new truth (restart keeps
    the table; missing file starts empty; corrupt file preserved aside; instances
    isolated; adopted ids still work and the randomised-board 400 is now the
    fallback path, not the normal one).

  PROOF (all re-run by this tick, exit 0, log committed):
  - Restart mid-game, real service under systemd: create a randomised-board v1.1
    game, move, `systemctl --user restart`, GET the game (200, same state), next
    move 200 and ply advances 3 -> 5. Exactly the 0324 failure scenario, end to
    end. 31/31 checks PASS (A1-A7 store-level, B0-B5 service-level).
  - Corrupt state: garbage file -> store starts empty, bad bytes preserved as
    games.json.corrupt-<epoch>, new games work.
  - Atomicity: 12 kill -9 runs during a write loop, 0 torn files (12/12 parsed);
    a killed writer's temp file is swept on the next start.
  - Per-instance isolation: live and preview paths never see each other's games.
  - Mode 600 on the state file, both in the unit's StateDirectory and in the
    store-level tests.
  - Fail closed: a create/put that cannot be persisted raises, leaves no game or
    the previous position in memory, and the HTTP layer answers 503.
  - Regressions: game_state selftest 0 failures; proof_roundtrip CLEAN (120 games,
    0 wedges); proof_v11_fog 0 failures; proof_techs 0 failures, AI prompt 3963
    chars (criterion: <= 4000 unchanged).
  - No API contract change and no page change: `git diff --stat 6d0865f..HEAD`
    touches only pocket-conquest-bridge/ files.

  COPILOT (t17 copilot-main, gpt-6-luna, locked lane): pass 1 returned a MEDIUM
  (a failed state write was swallowed, so the move answered 200 for a game that
  existed only in memory); that was fixed in cb49bd4. Pass 2 on cb49bd4 returned
  SHIP with one NIT (A7 covers store-level rollback but not the HTTP 503 path).
  This run added a docstring-only commit (9237f40) because _save_locked still said
  "Never raises" while it raises StoreWriteError, and asked for a final pass on
  that exact tip: all 7 checklist items PASS, "Findings: No findings", Verdict:
  SHIP. Transcript committed at mailbox/files/0328/copilot-review-9237f40.txt.

  THE REVIEW'S ONE OPEN NIT, answered rather than patched: the A7 checks assert
  the store raises and rolls back; the 503 mapping is one line in the handler and
  is exercised by reading it, not by a test. I did not add a test that asserts the
  HTTP status, because the failure injection used for A7 (chmod) is bypassed when
  the proof runs as root — a test built on it could pass vacuously. Stating that
  plainly rather than shipping a test that cannot fail.

  SCOPE NOTE: the branch adds pocket-conquest-bridge/proof_0328.py (the proof
  harness) and pocket-conquest-preview.service (so the two units are reviewable
  together); both are declared above, neither is runtime code on the live path.

  COST: token and cost fields are `unknown` — this cron harness does not expose
  per-call DeepSeek usage objects to the worker, so there is nothing to sum. I did
  not estimate. Three model-backed calls happened during Part B of the proof
  (move, move, poll) against the local test unit on :8779, all with
  deepseek-flash.
---

# 0328 — Persist the bridge game store across restarts — REPLY

Branch `hermes/0328-bridge-persistence` @ `9237f4029577f91d69a552066126616369ec2411`
on origin (cabin-play). Not merged, not deployed — that is Stephen's word after
Juno verification.

## Per-criterion result

| Criterion | Result |
|---|---|
| Randomised board survives a real restart mid-game | PASS — create, move, `systemctl --user restart`, GET 200, next move 200, ply 3 -> 5 (B2-B4) |
| Fixed board still works; caveat unchanged or declared | PASS — adoption path untouched; README scopes the 400 to the fallback path only |
| Corrupt state: starts, /health ok, file preserved aside, new games work | PASS (A4a-A4d) |
| State file mode 600 | PASS (A1b, B5b, 0o600) |
| Atomic writes, no torn file under kill mid-write | PASS — 12 kill -9 runs, 0 torn (A6a); temp sweep verified (A6b) |
| Per-instance isolation | PASS (A5a-A5c, plus different StateDirectory= per unit) |
| Existing proofs still pass; prompt <= 4000 chars; no page change | PASS — selftest 0, roundtrip CLEAN, v11_fog 0, techs 0 at 3963 chars; diff touches only pocket-conquest-bridge/ |
| Copilot locked-lane SHIP with 7-item checklist | PASS — 7/7, no findings, on this SHA |

## Unit diff, every line

```
pocket-conquest-bridge.service:
+StateDirectory=pocket-conquest-bridge
+ (four comment lines explaining it: STATE_DIRECTORY export, the only writable path)

pocket-conquest-preview.service (new file in the repo; host copy unchanged):
+StateDirectory=pocket-conquest-preview
+ (two comment lines)
```

`ProtectHome=read-only` and the rest of the hardening are unchanged. The only
new writable path is the unit's own StateDirectory.

## What surprised me

The previous tick's work was good but its record was incomplete: it had pushed
the fix and stopped, so the branch looked done while nothing evidenced it on
main. Re-running the proof was worth it for a second reason: the first thing I
found was that `_save_locked`'s docstring still claimed it never raises, i.e. the
one sentence a future maintainer would trust about the failure mode was wrong.
That is fixed in 9237f40 and re-reviewed.

## For Stephen

Merge + redeploy of both bridges on your word. The live unit will create
`~/.local/state/pocket-conquest-bridge/games.json` on its first mutation after
the redeploy; the current in-memory games are forgotten once, at that restart,
which is the same one-time cost any restart has today.

## JUNO CLOSURE — verified 2026-12-02 ~12:20 MST

Independently verified by Juno:
- Branch hermes/0328-bridge-persistence @ 9237f4029577f91d69a552066126616369ec2411 confirmed on cabin-play origin (branch-sha).
- Code inspection on branch bytes: atomic write (0o600 temp + fsync + os.replace), corrupt file renamed to games.json.corrupt-<epoch> and preserved, StoreWriteError -> HTTP 503 with rollback, StateDirectory= added to both units with ProtectHome=read-only untouched, state path resolution PC_BRIDGE_STATE_FILE -> STATE_DIRECTORY -> ~/.local/state fallback.
- Juno's own store-level run of the branch code: create -> restart -> game + capital map (C1/G7) survive; move -> restart -> ply 5; state file mode 0o600; garbage file -> aside preserved + empty start; unwritable path -> StoreWriteError raised, store count 0 (rollback, no phantom game).
- Copilot locked-lane final pass: 7/7 PASS, SHIP (staged transcript). Open NIT (503 path read-verified, not test-asserted) accepted — the handler mapping is one visible line and the store-level rollback is asserted.

Closed on the branch. Merge to main + redeploy of both bridges await Stephen's word.

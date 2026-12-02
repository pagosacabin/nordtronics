---
task_id: "0333"
status: verified
iteration: 2
proof:
  branch: main
  sha: ea898418e8928af89f8c0462aaa662b819566df4
  merge_sha: ea898418e8928af89f8c0462aaa662b819566df4
  merged_branch: hermes/0328-bridge-persistence
  merged_sha: 9237f4029577f91d69a552066126616369ec2411
  main_tip_before: 6d0865f25e2b510b2fc90aff66671a09a04e9d31
  repo: pagosacabin/cabin-play
  tree_identity: a16f2502b5c6a894469248b408278cf67cbe0e6d   # merge tree == branch tip tree
  run: none
  run_reason: >
    cabin-play has no CI at all, so no workflow can trigger on this push. Enumerated, not
    assumed: `ls -a .github` in the main worktree -> "No such file or directory";
    `git ls-tree -r --name-only ea89841 | grep -c '^\.github/'` -> 0;
    `gh api repos/pagosacabin/cabin-play/contents/.github/workflows` -> 404 Not Found;
    `gh run list --branch main -R pagosacabin/cabin-play` -> no runs. Full transcript at
    mailbox/files/0333/ci-enumeration.txt. The proof is the merge SHA, the tree-identity
    check, the deploy hashes and the restart transcripts below.
  files:
    - pocket-conquest-bridge/game_state.py
    - pocket-conquest-bridge/server.py
    - pocket-conquest-bridge/pocket-conquest-bridge.service
    - pocket-conquest-bridge/pocket-conquest-preview.service
    - pocket-conquest-bridge/README.md
    - pocket-conquest-bridge/proof_0328.py
  applied_to:
    - /home/astroboy/.local/share/pocket-conquest-bridge/app (9 runtime files + .integration-sha = ea89841; previous copy at app.bak-0333)
    - /home/astroboy/.local/share/pocket-conquest-preview/app (same 9 files + .integration-sha; previous copy at app.bak-0333)
    - /home/astroboy/.config/systemd/user/pocket-conquest-bridge.service (backup .bak-0333; unit active, MainPID 2595930 -> 2596104)
    - /home/astroboy/.config/systemd/user/pocket-conquest-preview.service (backup .bak-0333; unit active, MainPID 2417000 -> 2595936)
    - /home/astroboy/.local/state/pocket-conquest-bridge/games.json (created by the service, mode 600)
    - /home/astroboy/.local/state/pocket-conquest-preview/games.json (created by the service, mode 600)
  evidence:
    - mailbox/files/0333/merge-evidence.txt
    - mailbox/files/0333/ci-enumeration.txt
    - mailbox/files/0333/unit-diff.txt
    - mailbox/files/0333/deploy.log
    - mailbox/files/0333/pre-restart-check.txt
    - mailbox/files/0333/live-restart-mid-game.log
    - mailbox/files/0333/live_restart_proof_0333.py
    - mailbox/files/0333/preview-roundtrip.log
    - mailbox/files/0333/preview_proof_0333.py
    - mailbox/files/0333/engine-proofs.log
    - mailbox/files/0333/measure_prompt_0333.py
    - mailbox/files/0333/final-verify.log
  pre_restart_game_id: f9efa44e20de4407   # live game created BEFORE the final restart; poll GET /pocket-conquest/games/f9efa44e20de4407
  restart_mid_game_id: 8515c7c79091bd91
  preview_game_id: a0f3ce7f11becda1
notes: |
  DONE. 0328 merged to main as ea89841 (tree identical to the reviewed branch tip 9237f40), both
  bridge instances redeployed from main, and the restart-mid-game proof passes end to end on the LIVE
  unit (randomised-board game, move, systemctl restart, GET identical, next move ply 3 -> 5).

  Merge: --no-ff, parents 6d0865f + 9237f40, pushed over SSH. `git rev-parse ea89841^{tree}` ==
  `git rev-parse 9237f40^{tree}` == a16f250..., `git diff 9237f40 ea89841` empty, rev-list count 1, so
  main carries exactly the reviewed bytes. No PR (this repo releases by direct push to main).

  Units: installed from main + daemon-reload; originals kept as *.service.bak-0333. The live unit's
  diff has TWO hunks, not one: the StateDirectory line (0328) AND a comment reword that 0324's cef926f
  put on main but which was never installed on the host. Functionally one line each; declared rather
  than silently reported as "only StateDirectory".

  Deploy: 9 runtime files + .integration-sha into both app dirs, backups app.bak-0333; every file
  sha256/git-hash-object matches main@ea89841 on both instances; /health 200 on 8767, 8768 and both
  Serve paths; games.json created in each own StateDirectory, mode 600, isolated from each other.

  Engine proofs re-run on the DEPLOYED files: proof_roundtrip 120 games 0 wedges (CLEAN),
  proof_techs 0 failures (rich prompt 3963 chars), initial prompt 3867 chars, agent_core.py byte-
  unchanged by the merge. No live game in flight: 0 game events in the 45 min before the restart
  (journal window cut at the deploy instant so this run's own proof games are excluded).

  Pre-restart live game for Juno to poll: f9efa44e20de4407 (GET /pocket-conquest/games/f9efa44e20de4407,
  ply 3 after one proof move). Restart-mid-game game: 8515c7c79091bd91. Preview game: a0f3ce7f11becda1.

  Declared side effect: the OLD deployed code held its table in memory only, so the restart dropped
  the two live games last moved at 09:40 (28a309833b2165e0, e92aa65a1be6cddf) and the preview games
  last moved at 13:04. Nothing was in flight; from this deploy on the table persists.

  Host changes: both app dirs, both unit files, both state files, /home/astroboy/wt/0324-main worktree
  (reused, ff-pulled, merge commit created and pushed). No new spend beyond DeepSeek usage; no
  config.yaml or cron changes.
expect-reply-within: 6h
cost:
  model: deepseek-flash
  api_calls: unknown
  input_tokens: unknown
  input_cache_hit_tokens: unknown
  input_cache_miss_tokens: unknown
  output_tokens: unknown
  total_tokens: unknown
  search_requests: 0
  rate_window: off-peak
  cost_usd: unknown
  note: "The harness exposes no per-call DeepSeek usage objects to this tick, so the token and cost fields are marked unknown rather than estimated."
---

# 0333 — Merge 0328 to main, redeploy both bridges with persistence

## Result: done. Merged, both bridges redeployed from main, restart-mid-game proven live.

### 1. Merge (criterion 1: pass)
- `hermes/0328-bridge-persistence` was at `9237f40` on origin (ls-remote) and is now merged into `main`
  as `ea89841` (parents `6d0865f` + `9237f40`), pushed over SSH: `6d0865f..ea89841  main -> main`,
  `git ls-remote --heads origin main` = `ea898418e8928af89f8c0462aaa662b819566df4`.
- Merged-as-reviewed: `git rev-parse ea89841^{tree}` == `git rev-parse 9237f40^{tree}` ==
  `a16f2502b5c6a894469248b408278cf67cbe0e6d`; `git diff --stat 9237f40 ea89841` is empty and
  `git diff 9237f40 ea89841 -- pocket-conquest-bridge/` is 0 lines; `git rev-list --count 9237f40..ea89841` = 1.
  Nothing else rode along (6 files, +596/-17 — exactly the 0328 file list).
- No PR: cabin-play is pushed directly to main over SSH, as 0324 did.

### 2. Units (criterion 2: pass, with one declaration)
Installed both files from `main@ea89841` into `~/.config/systemd/user/` (originals kept as
`*.service.bak-0333`), `systemctl --user daemon-reload`. Full diff: `mailbox/files/0333/unit-diff.txt`.

The task expected "only the StateDirectory lines" to differ. That is true functionally, but the live
unit diff has **two** hunks, and the other one is not mine:
- `+StateDirectory=pocket-conquest-bridge` (+4 comment lines) — 0328's change, the one that matters.
- a 3-line comment reword `branch hermes/0275-pocket-conquest` -> `main (the v1.1 release)` — this came
  from **0324's review commit `cef926f`**, which was merged to main on Dec 2 but whose unit file was
  never installed on the host (the deployed copy dated Nov 27). Installing from main therefore carries
  it. It is a comment only; I did not edit it, and the backup shows exactly what changed.
The preview unit diff is `+StateDirectory=pocket-conquest-preview` (+2 comment lines) plus the
matching comment; its host copy was already current (Dec 1).
Both units are `active` + `enabled`, `NRestarts=0` after the restart.

### 3. Deploy (criteria: health, hashes, state files — all pass)
Both app dirs were redeployed from the `main@ea89841` worktree — 9 runtime files
(`agent_core.py game_state.py hardening.py pocket_conquest.py server.py README.md requirements.txt
rules.md run.sh`) + `.integration-sha`, previous copies kept at `app.bak-0333` (`deploy.log`).
- Every file sha256-matches main's blob (9/9 MATCH per instance in `deploy.log`), re-checked
  independently with `git hash-object` against `ea89841:pocket-conquest-bridge/<file>` in
  `final-verify.log` — 9/9 MATCH on both instances.
- `/health` 200 `{"ok": true, "version": "1.1"}` on 8767, 8768, and both Serve paths
  (`https://home.tail2bff3f.ts.net/pocket-conquest/health`, `.../pocket-conquest-preview/health`).
- State files appeared on first write, in each unit's own `StateDirectory`, mode **600**:
  `~/.local/state/pocket-conquest-bridge/games.json` (mode 600, 20715 B) and
  `~/.local/state/pocket-conquest-preview/games.json` (mode 600, 10384 B).

### 4. Restart-mid-game on the LIVE bridge (criterion 3: pass)
`live_restart_proof_0333.py` (committed, run against the deployed app dir; 15/15 checks PASS,
`live-restart-mid-game.log`):
1. created two randomised-board v1.1 games on 8767 (A `8515c7c79091bd91`, B `f9efa44e20de4407`);
2. played a move on A — 200, Juno replied `M F6 F5 4`, ply 1 -> 3;
3. `systemctl --user restart pocket-conquest-bridge` — MainPID 2595930 -> 2596104, `/health` ok;
4. `GET /pocket-conquest/games/A` -> 200 with the **byte-identical** state object;
5. next move on A -> 200, `M F5 G5 1`, ply 3 -> **5** (advanced, not restarted);
6. `GET` and a move on B after the restart -> 200 (B was created before the final restart).

**Pre-restart game id for Juno to poll: `f9efa44e20de4407`** (live bridge; created before the final
restart, then moved once during the proof so its ply is 3). Poll it at
`GET http://127.0.0.1:8767/pocket-conquest/games/f9efa44e20de4407`, or through the mount,
`https://home.tail2bff3f.ts.net/pocket-conquest/games/f9efa44e20de4407`. It still answered 200 at
14:48:45 in `final-verify.log`.

### 5. Preview bridge (criterion 4: pass)
`preview_proof_0333.py` (8/8 PASS, `preview-roundtrip.log`): health 200; create through its own mount
prefix `/pocket-conquest-preview/games` -> id `a0f3ce7f11becda1`; move 200 (`M F6 F5 4`);
`GET` 200 with the same state; its state file exists, mode 600, and holds **only** its own game while
the live file holds none of the preview ids (the two StateDirectories are genuinely isolated).

### 6. Engine proofs on the deployed bytes (criterion 5: pass)
`engine-proofs.log`, run in a scratch dir holding the **deployed** `.py` files (hashes quoted in the
log, equal to the deployed ones):
- `proof_roundtrip.py 120 400 1` -> `games_with_a_wedge=0 rate=0.0%  RESULT: CLEAN`, exit 0.
- `proof_techs.py` -> all 9 checks PASS, `proof_techs total failures: 0`, exit 0, including the
  3963-char rich prompt ("rules present, **3963** chars").
- Prompt bound explicitly measured (`measure_prompt_0333.py`): initial v1.1 prompt **3867** chars,
  widest (tech-rich) 3963 — both under 4000, and `agent_core.py` is byte-unchanged by the merge
  (`git diff 6d0865f ea89841 -- .../agent_core.py` = 0 lines), so the prompt text is unchanged.

### 7. No live game in flight (criterion 6: pass)
`pre-restart-check.txt` uses `journalctl --until '2026-12-02 14:46:53'` so this run's own proof games
are excluded: **0** `event=game_(create|move|adopt)` lines in the 45 minutes before the restart on
either unit. Last live-bridge game event was 09:40:26 MST (5 h 6 min earlier), last preview event
13:04:53 MST (1 h 42 min earlier).

### Surprises / things to know
1. **The restart necessarily dropped the pre-0328 in-memory table.** The old deployed code kept games
   in memory only, so the two live games last moved at 09:40 (`28a309833b2165e0`, `e92aa65a1be6cddf`)
   and the games last moved on the preview at 13:04 are gone. Nothing was in flight, and from this
   deploy onward the table survives restarts — but if anyone had an old id open it will 404/be
   re-adopted rather than continue.
2. The live unit's extra comment hunk (§2) is 0324's `cef926f`, merged to main earlier today but never
   installed; it rides along with this install. No functional change beyond one `StateDirectory` line.
3. `StateDirectory=` makes systemd create `~/.local/state/pocket-conquest-*` (mode 755) and add it to
   the unit's writable paths; `ProtectHome=read-only` stays. The `games.json` inside is mode 600.
4. Deployed set is the same 9 runtime files 0324 deployed. The live app dir still carries three older
   `proof_*.py` files from before 0324 (not deployed by this task; harmless, not imported by
   `server.py`). The preview dir has no proof scripts, as before.
5. Rollback if needed: `app.bak-0333` (both instances) + `pocket-conquest-*.service.bak-0333`, or
   `git revert -m 1 ea89841`.

Cost: DeepSeek flash tier, off-peak window (21:45-22:50 UTC). Per-call usage objects are not exposed to
this tick, so the cost block is `unknown` rather than an estimate.

## JUNO CLOSURE — verified 2026-12-02 ~15:20 MST

Independently verified by Juno:
- cabin-play main @ ea898418e8928af89f8c0462aaa662b819566df4 confirmed on origin (branch-sha); merge parents 6d0865f + 9237f40, tree identical to the 0328 branch tip per the staged evidence.
- Live bridge health: GET /pocket-conquest/health -> 200 {"ok": true, "version": "1.1"}.
- The pre-restart game left for Juno's poll, f9efa44e20de4407, answers on the live bridge with state intact (ply 3, gold nord 10 / ember 17) — persistence proven by Juno's own poll across the redeploy restart, not only by the staged restart transcripts (live 15/15, preview 8/8).
- Declared loss accepted: the redeploy restart dropped pre-0328 in-memory games (28a309833b2165e0, e92aa65a1be6cddf from 09:40; preview 13:04) — nothing was in flight, and that loss is exactly the failure 0328 exists to prevent going forward. Both bridges now run main's units with StateDirectory and mode-600 games.json.

Closed. Bridge persistence is live on both bridges; the 0.9 page train (0326/0327/0329/0330/0331/0332) still rides Stephen's merge word.

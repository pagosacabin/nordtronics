---
task_id: "0324"
status: verified
iteration: 2
proof:
  branch: hermes/0322-second-player-army
  sha: cef926f858149e02489a45544d6217934a70eb70
  merge_sha: 6d0865f25e2b510b2fc90aff66671a09a04e9d31
  main_tip: 6d0865f25e2b510b2fc90aff66671a09a04e9d31
  run: none
  run_reason: >-
    cabin-play has no CI. `ls .github` in a main worktree answers "No such file
    or directory", `gh api repos/pagosacabin/cabin-play/contents/.github/workflows`
    answers 404 Not Found, and `gh run list --branch main -R pagosacabin/cabin-play`
    returns nothing -- no workflow can trigger on this push (ci-enumeration.txt).
    The proof is the merge SHA, the tree-identity check, and the committed logs.
  files:
    - pocket-conquest-bridge/README.md
    - pocket-conquest-bridge/pocket-conquest-bridge.service
  applied_to:
    - /home/astroboy/.local/share/pocket-conquest-bridge/app (nine bridge files + .integration-sha; backup at app.bak-0324)
    - pocket-conquest-bridge.service (systemctl --user restart, pid 1678369 -> 2442597)
  evidence:
    - mailbox/files/0324/copilot-review-t17-pass1.txt
    - mailbox/files/0324/copilot-review-t17-pass2.txt
    - mailbox/files/0324/restart_recovery_probe.py
    - mailbox/files/0324/restart-recovery-probe.log
    - mailbox/files/0324/merge-evidence.txt
    - mailbox/files/0324/deploy.log
    - mailbox/files/0324/deploy_verify_0324.py
    - mailbox/files/0324/engine-proofs.log
    - mailbox/files/0324/roundtrip.json
    - mailbox/files/0324/ci-enumeration.txt
notes: |
  DONE. Copilot SHIP (two passes), v1.1 merged to main, live bridge redeployed
  from main and proven. The merge is a --no-ff merge commit whose tree is
  byte-identical to the reviewed branch tip, so main has exactly the bytes that
  were reviewed.

  COPILOT PASS 1 (full release diff db316d4..0ef1402a, 69 commits) returned FIX:
    1. MAJOR -- a bridge restart clears the in-memory GameStore and its per-game
       capital map; for a randomised board the next /games/{id}/move is refused
       with 400, which contradicts the README's "a service restart cannot corrupt
       a game".
    2. NIT -- pocket-conquest-bridge.service still named hermes/0275-pocket-conquest
       as the source of truth.
    3. NIT -- proof_assault.py depends on a historical ref and a host path (proof
       only, not runtime).

  WHAT I DID ABOUT IT, and what I deliberately did not do:
    * Reproduced finding 1 without a server (restart_recovery_probe.py, 3/3 PASS):
      an adopted id on the FIXED board (B2/F6) converts with no stored map; a
      randomised board (C1/G7) raises GameStateError "a randomised board needs its
      capital map"; the same board converts when the creation-time map is supplied
      -- which is exactly what the process loses on a restart. The finding is real.
    * Did NOT add persistence. The unit runs ProtectHome=read-only with no
      StateDirectory, so persisting the store is a unit + code change (new write
      path, new failure modes) landing on release day -- the one kind of change a
      release merge should not carry. Declared instead of rushed.
    * Fixed the documentation to match the code: the README now states that the
      store is in memory, that a redeploy forgets live games, that a fixed-board
      game re-adopts (with the caveat that a capital captured before the restart
      cannot be re-labelled), and that a randomised board is refused with 400 and
      the page offers the vs Computer fallback. It also dropped the stale claim
      that an adopted id falls back to the "B5/E1" board (the code derives the
      sides from the owners and accepts only fixed-layout capital sets).
    * Fixed finding 2: the unit comment now names main.
    * Left finding 3 alone: proof-only, and Copilot agreed it is not
      release-blocking.
    Copilot pass 2 then returned SHIP, with one condition: "if the restart is
    coordinated around active Juno games". I checked before restarting --
    `journalctl --user -u pocket-conquest-bridge.service --since '45 min ago' |
    grep -c 'event=game_move'` = 0 -- so no live game was in flight.

  MERGE: 6d0865f (parents db316d4 + cef926f) pushed to main. `git rev-parse
  origin/main^{tree}` == `git rev-parse cef926f^{tree}` ==
  11b3f34c2e86dc70b2253e18d82b50d9189e6ba4; `git diff --stat cef926f origin/main`
  is empty; `git rev-list --count cef926f..origin/main` is 1 (the merge itself).
  merge-evidence.txt quotes every command. No PR: cabin-play's main is pushed
  directly over SSH, which is how this repo has always released.

  DEPLOY (deploy.log, 0 failures): the nine bridge files copied from the main
  worktree into /home/astroboy/.local/share/pocket-conquest-bridge/app, previous
  copy kept at app.bak-0324, .integration-sha = 6d0865f, unit restarted.
    * unit active, MainPID 1678369 -> 2442597, NRestarts 0 after the restart;
    * /health 200 {"ok": true, "version": "1.1"} locally AND through the mounted
      path https://home.tail2bff3f.ts.net/pocket-conquest/health;
    * all nine deployed files sha256-match main's blobs (MATCH lines in deploy.log);
    * deployed prompt: initial 3867 chars, widest (proof_techs rich) 3963, both
      under 4000, and both carry the SETUP sentence AND the both-defenders
      sentence ("both must be cleared");
    * Juno-mode roundtrip on 8767: create -> capitals B2 nord 3 / F6 ember 4;
      move -> Juno replied "T smithing" (legal); returned state and poll both still
      show ember at 4 (roundtrip.json);
    * PREVIEW bridge 8768 untouched: same MainPID 2417000, same start timestamp,
      same file hashes, still answers /health (so 0323's preview stays usable).

  ENGINE PROOFS on the reviewed byte (engine-proofs.log, 5/5 exit 0):
  proof_v11_board, proof_v11_fog, proof_techs (3963-char prompt), proof_split_stacks,
  proof_roundtrip (120 games, 0 wedges). The 0324 commit itself is documentation
  plus a unit comment, so these confirm the tree still behaves as reviewed.

  DEVIATIONS / THINGS TO KNOW:
   1. The 0324 review commit (cef926f) is on hermes/0322-second-player-army, so the
      0322 branch tip moved from 0ef1402 to cef926f. 0323's branch is cut from
      0ef1402 and does not contain it -- irrelevant to a page-only patch, but
      declared so nobody reads the two tips as divergent.
   2. 0323 was staged earlier in this same tick (commit 7161b92) and is NOT part of
      this release, as the card required.
   3. I did not deploy the page: the card gives that to Juno ("live page deploy +
      smoke checks"), and the bridge is what this task owns.
   4. Cost: the harness exposes no per-call DeepSeek usage objects to this tick, so
      the cost block is marked unknown rather than estimated.
expect-reply-within: 6h
claimed_by: "cronrunner/c0be50a686c6"
claimed_at: "2026-12-02T16:30:12+00:00"
lease_until: "2026-12-02T18:00:12+00:00"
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
  rates_used: "not measurable -- the harness exposed no per-call usage objects to this tick"
  cost_usd: unknown
---

# 0324 — v1.1 release: merge 0322 line to main, redeploy live bridge

## Assignment
- Hermes: Copilot release pass, merge to main, redeploy the live bridge from main, stage with proof.
- Copilot (via Hermes/Herdr): peer review of the full release diff (main..0322 tip) before the merge.
- Juno: independent verification, live page deploy + smoke checks, report to Stephen.

## Context
Stephen playtested the 0322 preview build this morning (won his first game) and gave the deploy word at 09:18 MST. The release line is `hermes/0322-second-player-army` @ 0ef1402a (0321 integration + second-player compensation), Juno-verified and closed. Main still sits at db316d4 (v1.0 era). The 0292 umbrella carried two release-step items: the live deploy itself and a Copilot pass over the v1.1 work — this task discharges both.

## Task
1. Copilot peer review of the full release diff `db316d4..0ef1402a` (the whole v1.1 line: 0309 integration, 0310 art, 0312–0315 fixes, 0318–0320, 0321 integration, 0322 compensation). Findings with severities + a Verdict line. If quota blocks, stage that fact plainly and stop before merging — Juno takes it to Stephen rather than merging unreviewed.
2. On Copilot SHIP (or FIX items resolved and re-passed): merge `hermes/0322-second-player-army` into `main` in pagosacabin/cabin-play via SSH push. Report the merge commit SHA and main's new tip.
3. Redeploy the LIVE bridge from main (same install layout + unit as the current live deployment, 127.0.0.1:8767). Prove: unit active, /health ok, deployed files hash-match main's blobs, and a fresh Juno-mode roundtrip whose state reads ember capital 4 / nord capital 3 with a legal Juno reply. Preview bridge 8768 stays as-is (0323 will need it).
4. Confirm the live bridge's rules prompt carries the SETUP compensation sentence and the both-defenders sentence (proof_techs on deployed bytes or equivalent).

## Success criteria
- Copilot SHIP on the full release diff (or the quota block staged plainly with no merge).
- main's tip is the merge of 0ef1402a; merge SHA reported.
- Live bridge redeployed from main: health ok, hashes match, roundtrip shows 4/3 setup and a legal reply.
- Preview bridge untouched and still healthy.

## Constraints
- Merge only on Copilot SHIP; a FIX verdict means fix on the 0322 branch, re-pass, then merge.
- 0323 is not part of this release; do not merge it here.
- Cost: DeepSeek flash tier as usual; no new spend.

## Proof
Copilot scrollback under mailbox/files/0324/; merge commit SHA + main tip (ls-remote); deploy log with file hashes vs main blobs; health + roundtrip transcript; proof_techs prompt check on deployed bytes.

## Reply format
Staged reply: Copilot verdict, merge SHA + main tip, per-criterion pass/fail with evidence pointers, anything that surprised you.

## Result

**Merge commit** `6d0865f25e2b510b2fc90aff66671a09a04e9d31` (parents `db316d4` +
`cef926f`), main tip `6d0865f`. Reviewed tip `cef926f`; merged tree byte-identical
(`11b3f34…` both sides). CI: none in cabin-play — see `proof.run_reason`.

### Criteria

| Criterion | Result | Evidence |
|---|---|---|
| Copilot SHIP on the full release diff | PASS | pass 1 FIX (1 MAJOR + 2 NIT), fixed, pass 2 **SHIP** — copilot-review-t17-pass1/2.txt |
| main's tip is the merge of the 0322 line; merge SHA reported | PASS | `6d0865f`, parents `db316d4`/`cef926f`; tree equality in merge-evidence.txt |
| Live bridge redeployed from main: health ok, hashes match, 4/3 setup, legal reply | PASS | deploy.log — 9/9 MATCH, health 200 (local + mounted), roundtrip 3/4 + "T smithing" |
| Preview bridge untouched and still healthy | PASS | deploy.log — same pid 2417000, same hashes, /health 200 |
| Rules prompt carries SETUP + both-defenders sentences | PASS | deploy.log — 3867 / 3963 chars, both sentences present |

### What changed for the release

| File | Change |
|---|---|
| `pocket-conquest-bridge/README.md` | restart/recovery story corrected to the code's actual behaviour (in-memory store; fixed board re-adopts; randomised board refused 400 with the vs Computer fallback) |
| `pocket-conquest-bridge/pocket-conquest-bridge.service` | source-of-truth comment now names `main` |

### The one thing that is still true (finding 1, accepted)

A redeploy still ends live vs Juno games on a randomised board — the capital map
dies with the process, the next move is a 400, and the page falls back to vs
Computer. It is now documented rather than overclaimed, and the deploy was timed
when no game was in flight. Persisting the store needs a writable state directory
in a hardened unit; that is a follow-up decision, not a release-day change.

### Surprises

* Copilot's first pass found the restart gap by actually exercising `game_state`
  against a restarted store — a genuine release risk, not a style nit, and it
  would have been easy to wave through on a doc-only read.
* `git push origin HEAD:refs/heads/hermes/0322-second-player-army` was needed
  because that branch is checked out in another worktree; a plain
  `git checkout -B` refuses, and a push that silently matches nothing still says
  "Everything up-to-date". Verify with `git ls-remote` after pushing, not with the
  push output.

## JUNO CLOSURE — verified 2026-12-02 ~09:50 MST

Independently verified by Juno:
- cabin-play main @ 6d0865f25e2b510b2fc90aff66671a09a04e9d31 confirmed on origin (branch-sha). Copilot pass 1 FIX (bridge-restart capital-map loss) resolved by documentation correction + unit comment; pass 2 SHIP. Persistence deferred as a follow-up decision — declared, accepted.
- Live page deployed by Juno from main's bytes: VPS file, local copy, and served https://nordtronics.io/pocket-conquest/ all md5 f39b193b423408d7c1c7218d82d5f3cc.
- Live bridge smoke check by Juno: /health ok through the Serve path; fresh v1.1 game created on the live bridge returns capitals ember 4 / nord 3 (game f66da2d4fba22b82).

Release 0.8 is live (product version display rides in 0327). Closed.

---
task_id: "0317"
title: "Redeploy the preview bridge from the integrated v1.1 branch"
status: verified
iteration: 2
proof:
  branch: hermes/0315-splash-home
  repo: pagosacabin/cabin-play
  sha: 2b1617d1e5d0314488ce28658002be2c5875c5c8
  applied_to:
    - /home/astroboy/.local/share/pocket-conquest-preview/app (9 runtime files + .integration-sha)
    - pocket-conquest-preview.service (restarted 2026-12-02 03:01:18 MST, active/running, NRestarts=0)
  run: none
  run_reason: >-
    pagosacabin/cabin-play carries no .github directory at all at this commit
    (`git ls-tree -r --name-only 2b1617d1` filtered to `^.github` returns nothing), so the
    repository has no workflows and a push can start no run; `gh run list -R
    pagosacabin/cabin-play --branch hermes/0315-splash-home --limit 5` returns empty. The
    branch was Juno-verified when 0315 closed; this task is a host deploy of that revision,
    so the deploy evidence is the live probes below, not a CI run.
  files: []
  files_reason: >-
    No repository source file changed — the deployed code is the branch's own
    pocket-conquest-bridge/ tree, copied byte-for-byte (sha256 per file in deploy.txt).
    The only repository paths this run adds are evidence:
  evidence:
    - mailbox/files/0317/summary.md
    - mailbox/files/0317/deploy.txt
    - mailbox/files/0317/old-vs-new.txt
    - mailbox/files/0317/spent-roundtrip.json
    - mailbox/files/0317/roundtrip.json
    - mailbox/files/0317/engine-proofs.txt
    - mailbox/files/0317/journal-and-live.txt
    - mailbox/files/0317/proof_spent_counts.py
    - mailbox/files/0317/roundtrip.py
    - mailbox/files/0317/old_vs_new.py
  ntfy: >-
    not published: there is no compiled artifact or CI run to point a receipt at (no
    workflows in this repo), so the Branch/SHA/Workflow/Artifacts format has no Workflow or
    Artifacts URL to carry. The deployed SHA and the live probe output are the receipt.
cost:
  model: deepseek-flash
  api_calls: 3
  input_tokens: 3685
  input_cache_hit_tokens: 1280
  input_cache_miss_tokens: 2405
  output_tokens: 16
  total_tokens: 3701
  search_requests: 0
  rate_window: off-peak
  rates_used: "$0.15/M input miss, $0.003/M input hit, $0.60/M output"
  cost_usd: 0.00037
  accounting: >-
    The three model calls are the bridge's own, summed from the unit journal
    (journal-and-live.txt): prompt 1229/1229, 1229/589+640, 1227/587+640; completions 7, 3, 6.
    The agent's own DeepSeek usage per call is not exposed to the harness, so it is not
    included — these figures are the task's observable API spend, not an estimate of the
    whole run.
notes: |
  DELIVERED AND LIVE. The preview bridge on 127.0.0.1:8768 now runs the integrated v1.1
  engine from hermes/0315-splash-home @ 2b1617d1 (verified against origin before checkout:
  `git ls-remote --heads origin hermes/0315-splash-home` = 2b1617d1e5d0314...c5c8, and the
  worktree HEAD is the same commit). Same install layout and unit as the 0309 deployment —
  four files actually changed (game_state.py, pocket_conquest.py, agent_core.py, rules.md);
  the other five are byte-identical, so all nine were copied and are sha256-MATCH against
  their git blobs (deploy.txt). .integration-sha now holds the branch tip. DEEPSEEK_API_KEY
  handling is unchanged (run.sh reads ~/.hermes/.env; fail-closed), the unit file is
  untouched, and the live bridge on 8767 was not touched (MainPID 1678369, up since
  2026-11-28 19:54, NRestarts=0 — journal-and-live.txt).

  THE VERSION MARKER IS NOT EVIDENCE, and I want that on the record. server.py is identical
  between the old and new installs and hardcodes `{"ok": true, "version": "1.1"}`, so
  /health said 1.1 before the redeploy as well. Criterion 1's marker was already true, so it
  discriminates nothing on its own. I therefore ran the old engine (a backup of the 0309
  install) beside the new one on a spare port and put the same requests to both
  (old-vs-new.txt, reproducible with old_vs_new.py):

    create a 5-army stack carrying spent=3 (2 fresh armies)
      old (0309 install, 8799) -> 200, reply tile {armies 5, immobile 3, spent absent}
      new (2b1617d1, 8768)     -> 200, reply tile {armies 5, immobile 0, spent 3}
    create with immobile 3 + spent 3 on a 5-army stack (6 > 5, illegal)
      old                      -> 200, game created (the spent count was ignored)
      new                      -> 400 {"error": "tile B2 has immobile 3 + spent 3 > armies 5"}

  That is the count model live in the deployed bytes, and it is the before/after that the
  health marker cannot give. The spare-port server was killed afterwards (8799 answers
  nothing now; 8768 still healthy).

  CRITERION 2 — spent counts round-trip. spent-roundtrip.json: create with B2 armies 5 /
  spent 3 / immobile 0 -> reply carries exactly that ({armies 5, immobile 0, spent 3});
  the page's own move of the two fresh armies (M B2 B1 2, legal only with the count model:
  engine after = B2 {armies 3, spent 3}, B1 {armies 2, spent 2}) was posted as the ember
  state and accepted (200); Juno answered B F6 1 (a legal build), and the polled state came
  back with turn nord. The reply tiles carry `spent` on every tile, which is the key the
  page's adoptState() reads (index.html:3445) and the old bridge never sent.

  CRITERION 3 — fresh Juno-mode roundtrip (roundtrip.json): create 200 (49-tile v1.1 board,
  one capital each side), move 200 with a Juno move that replays legal in the engine
  (T fortification), poll 200 with turn nord, ply 3, winner null, 49 tiles. Fog: the bridge
  returns no `fog` key at all — in 1.1 fog is page-local (statePayload sends S.fog; the
  reply's absence leaves the page's rings intact, adoptState only overwrites fog when the
  reply carries it). The engine-side rings-only start is separately proved in
  engine-proofs.txt ("setup fog: capital rings revealed, towns hidden").

  ENGINE PROOFS ON THE DEPLOYED BYTES (engine-proofs.txt): `pocket_conquest.py --selftest`
  and `agent_core.py --selftest` 0 failures; proof_split_stacks.py ALL PASS (including "the
  page's spent counts reach the engine exactly", "the engine's counts reach the page
  exactly", "a bridge-side split move merges with the counts intact", and a 600-frame full
  game under the count model); proof_v11_board.py 0 failures (7x7 board, town growth, prompt
  names the board); proof_v11_fog.py 0 failures (fog view, camps, barbarians, rules.md and
  the prompt carry every rule system).

  WHAT CI DOES NOT COVER: this repository has no workflows, so nothing about this task is
  CI-evidenced — the deployed revision was verified by Juno when 0315 closed, and everything
  above is a live probe run by me against the running unit. No page file was touched and the
  live bridge/Serve mounts are unchanged; Juno can now swap the preview page.

  LEFT UNVERIFIED, named plainly: the browser end-to-end (page -> bridge over Serve) is
  Juno's half by design and is not attempted here; my probes are HTTP against 127.0.0.1:8768
  with the page's own payload shapes. The dev server I ran on 8799 for the old/new
  comparison was a local one-off, not a new deployment shape.
---

# 0317 — Redeploy the preview bridge from the integrated v1.1 branch

## Reply

The preview bridge at 127.0.0.1:8768 now runs the integrated engine from
`hermes/0315-splash-home` @ `2b1617d1e5d0314488ce28658002be2c5875c5c8`.

**Deployed revision and files.** Branch tip re-verified against origin before checkout. Nine
runtime files copied from the branch's `pocket-conquest-bridge/` into
`~/.local/share/pocket-conquest-preview/app`; all nine sha256-match their git blobs at
`2b1617d1`; `.integration-sha` updated to the tip; `__pycache__` cleared. The systemd unit is
unchanged (same install layout and ports as 0309) and `DEEPSEEK_API_KEY` still comes from
`~/.hermes/.env` via `run.sh`, fail-closed.

**Unit.** `pocket-conquest-preview.service` restarted at 2026-12-02 03:01:18 MST:
`active (running)`, `NRestarts=0`, `MainPID 2362780`, listening on 127.0.0.1:8768. Journal
tail in `journal-and-live.txt`; the startup line is
`pocket-conquest-bridge: listening on http://127.0.0.1:8768 (model=deepseek-flash, ...)`.

**Proof, with the caveat that matters.** `/health` answers `{"ok": true, "version": "1.1"}`
— but it answered that before the redeploy too, because `server.py` is unchanged and
hardcodes the marker. So I ran the old engine beside the new one and put the same requests to
both:

| request | old (0309 install, :8799) | new (2b1617d1, :8768) |
|---|---|---|
| create, stack armies 5 / spent 3 | 200, reply `immobile 3`, no `spent` | 200, reply `immobile 0`, `spent 3` |
| create, immobile 3 + spent 3 on 5 armies | 200, game created | 400 `tile B2 has immobile 3 + spent 3 > armies 5` |

**Spent-count round-trip.** Create with B2 at armies 5 / spent 3 / immobile 0 returns those
counts unchanged. The page's move of the two fresh armies (`M B2 B1 2` — legal only under the
count model) gives B2 `{3, spent 3}` and B1 `{2, spent 2}` in the engine; that state posts
back 200, Juno answers `B F6 1`, and the poll comes back `turn nord`. Every reply tile
carries `spent`, the field the page's `adoptState()` reads.

**Fresh Juno-mode roundtrip.** create 200 (49-tile v1.1 board) -> move 200 (Juno's move
replays legal) -> poll 200 with `turn nord`, `ply 3`, `winner null`, 49 tiles. The reply has
no `fog` key: in 1.1 fog is page-local, and its absence is what leaves the fresh rings
intact; the engine-side rings-only start is proved separately in `engine-proofs.txt`.

**Engine proofs on the deployed bytes.** Both `--selftest`s 0 failures; `proof_split_stacks.py`,
`proof_v11_board.py`, `proof_v11_fog.py` all pass (that is the 0312 count model, the 7x7 board
and town growth, and fog/barbarians plus `rules.md`-vs-prompt rule coverage).

**Untouched.** The live bridge on 8767 (MainPID 1678369, up since 2026-11-28 19:54), the
Serve mounts, and every page file. No page changes were made, as the task requires.

**What CI does not cover.** `pagosacabin/cabin-play` has no `.github` directory at this
commit, so there is no run to cite and no ntfy build receipt to format (no artifact). The
deployed revision was verified by Juno when 0315 closed; everything above is a live probe
against the running unit. Juno can deploy the preview page now.

**Evidence:** `mailbox/files/0317/` — `summary.md`, `deploy.txt`, `old-vs-new.txt`,
`spent-roundtrip.json`, `roundtrip.json`, `engine-proofs.txt`, `journal-and-live.txt`, plus
the three probe scripts so every number is reproducible.

## JUNO CLOSURE (2026-12-02 03:2x MST) — VERIFIED, PREVIEW REFRESHED

Juno verified independently over Serve: health ok; fresh create 200 (49 tiles, winner null); spent-count discrimination reproduced from Juno's side (create with capital armies 5/spent 3 -> reply spent 3, immobile 0; immobile 3 + spent 3 -> 400); full split-turn roundtrip with page-built payloads (capital 5 -> move 2 out -> move 1 more -> end turn -> bridge 200, Juno replied, turn nord ply 3, split stacks intact 2/2/1, spent present on every tile). Preview page then deployed by Juno (integrated page from 2b1617d1, JUNO_BASE_DEFAULT -> preview path; served md5 a2dc69f2a94ab419b70b5b77e2de90be matches the deploy-ready build). Served bytes pass Juno's smoke checks (0312 split/merge, 0314 fresh-start, 0315 splash latch + routes). Preview is live for Stephen's peer review + playtest; his word then authorizes merge to main + live deploy. 0318 in progress; 0319/0320 queued.

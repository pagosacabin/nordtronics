---
task_id: "0341"
status: verified
iteration: 2
proof:
  branch: hermes/0341-preview-roll
  sha: 2cca9184b091542829f8f2a1df25aef67afe7d6e
  base: hermes/0336-siege-tech @ 3b8e516 + auto-merge of origin/hermes/0328-bridge-persistence
  repo: pagosacabin/cabin-play
  run: none
  run_note: >-
    No CI to run: cabin-play has no .github directory, so no workflow exists for any
    branch; `gh run list -R pagosacabin/cabin-play --branch hermes/0341-preview-roll`
    returns empty. This is a host apply, so there is no build artifact and the ntfy
    receipt does not apply.
  files: []
  files_note: >-
    No repository file was changed by this task -- it rolls a deployed copy on this host.
    The branch hermes/0341-preview-roll exists only so the exact tree the preview runs is
    reviewable; its content is 0336's engine plus 0328's store, unchanged.
  applied_to:
    - /home/astroboy/.local/share/pocket-conquest-preview/app/{pocket_conquest.py,agent_core.py,game_state.py,server.py,README.md}
    - systemd --user pocket-conquest-preview.service (restarted, active)
  evidence:
    - mailbox/files/0341/README.md
    - mailbox/files/0341/deploy-state.txt
    - mailbox/files/0341/proof_techs-deployed.log
    - mailbox/files/0341/proof_0328-deployed.log
notes: |
  Rolled, but NOT to the literal 3b8e516, and the deviation is the point of this reply.

  THE SPEC'S TWO REQUIREMENTS CONFLICT: "update to hermes/0336-siege-tech @ 3b8e516" and
  "existing preview games still load (0328 store intact)". The 0336 tip does not carry the
  0328 persistent store -- `grep -c _save_locked game_state.py` is 0 on 0336, 0338 and all of
  0336's ancestors, while the pre-roll deployed app had 22 hits -- so a literal roll replaces
  the store with the in-memory table: nothing reads or writes games.json any more. Observed,
  not assumed: after the first (literal) roll, `GET /games/a0f3ce7f11becda1` -- a preview game
  created at 14:47 MST -- returned 404 and games.json's md5 never moved. So the roll was redone
  on `hermes/0341-preview-roll` @ 2cca918 = 3b8e516 + a clean auto-merge of
  origin/hermes/0328-bridge-persistence (6 files, +606 lines, no manual hunks), and the same
  GET returns 200. This is the same 0336/0328 split the 0340 tick hit on its base.

  VERIFIED ON THE DEPLOYED TREE (logs in mailbox/files/0341/):
   - unit active; /health 200 {"ok": true, "version": "1.1"}.
   - the running engine is the 0336 code: `siege in TECHS` True (banking, cartography,
     fortification, logistics, siege, smithing) and proof_techs' own marker, prompt width
     3995 chars, passes.
   - proof_techs.py 0 failures on the deployed files (militia-2 town falls to a 2-army stack
     with Siege, holds without; open-field assault unchanged).
   - proof_0328.py "RESULT: ALL PASS" on the deployed files (persistence after the merge).
   - live POST /games with Siege owned -> 200, state echoes {"nord": ["siege"], "ember": []}.
   - pre-existing preview game -> 200 (404 under the literal roll); preview games.json md5
     unchanged across the roll (318d1d6...).
   - LIVE BRIDGE (8767) UNTOUCHED: games.json md5 84b458b... identical before and after,
     /health 200.

  Mechanism for the parity check: the Siege-owned page payload was built from the DEPLOYED
  engine (page_state_from_engine with techs.S=["siege"]), converted back through the deployed
  engine_position_from_page, then POSTed to the live preview service; the +2 math comes from
  proof_techs.py run against the deployed files (no model call). proof_0328.py does make model
  calls, as it always has.

  Backup of the previous deployed tree: app.bak-0341 (made before any file was replaced).
  No live deploy, no merge to main.
cost:
  model: deepseek-flash
  api_calls: 48
  input_tokens: 7092393
  input_cache_hit_tokens: 7068416
  input_cache_miss_tokens: 23977
  output_tokens: 16434
  total_tokens: 7108827
  search_requests: 0
  rate_window: off-peak
  rates_used: "$0.15/M input miss, $0.003/M input hit, $0.60/M output"
  cost_usd: 0.0347
  note: >-
    Delta of this session's harness usage lines between the 0340 staging commit (call 67)
    and now (call 115): 48 calls, not the whole run -- 0340 carries its own cost block.
expected: |
  Juno verifies health + a vs Juno preview game state roundtrip with Siege owned, and decides
  whether the 0336+0328 merge should also be the shape the live bridge rolls on.
claimed_by: "cronrunner/c0be50a686c6"
claimed_at: "2026-12-03T00:38:37+00:00"
lease_until: "2026-12-03T02:08:37+00:00"
---


# 0341 — Roll the preview bridge to the 0336 tip

## Assignment
- Hermes: update the preview bridge (8768) to hermes/0336-siege-tech @ 3b8e516, restart it, prove health + Siege parity, stage.
- Juno: verify health + a vs Juno preview game state roundtrip with Siege owned.

## Context
0336 is verified and closed. Juno deployed the 0336 page to https://nordtronics.io/pocket-conquest-preview/ (md5 a2994260, verified serving). The preview bridge still runs the pre-0336 engine: a vs Juno preview game where Siege is bought would hit an engine that does not know the tech. The live bridge (8767) stays untouched — it rolls with the 0.9 merge on Stephen's word.

## Task
1. Update the preview bridge checkout/unit to hermes/0336-siege-tech @ 3b8e516 (pocket-conquest-bridge/ at that tip: pocket_conquest.py + agent_core.py with TECH_SIEGE_BONUS, prompt 3995 chars).
2. Restart the preview bridge unit; confirm /pocket-conquest-preview/health 200 and that existing preview games still load (0328 store intact — do not wipe games.json).
3. Parity check: create a preview vs Juno game state with Siege owned (page-side encode or direct store seed — declare the mechanism), confirm the engine accepts it and a Siege town assault resolves with the +2 (proof_techs.py at the tip already covers the engine math; this run proves the DEPLOYED preview bridge is that code).

## Success criteria
- Preview bridge health 200; running code identifies as the 0336 tip (declare how: file hash, version string, or prompt width 3995).
- Siege-owned state roundtrips on the deployed preview bridge; pre-existing preview games still readable.
- Live bridge (8767) untouched (health + game count unchanged).

## Constraints
- Preview only. No live deploy, no merge.
- Cost: DeepSeek flash tier; the parity check should not need a model call (declare if it does).

## Proof
Unit/checkout state (git rev-parse or file md5s), health response, parity check log, live-bridge untouched evidence.

## Reply format
Staged reply: what was rolled (from/to SHAs), health + parity evidence, live untouched confirmation.


## JUNO CLOSURE — 2026-12-02 ~18:00 MST — VERIFIED

Juno verified on the deployed preview bridge: /health 200 {ok, version 1.1}; pre-existing preview game a0f3ce7f11becda1 returns 200 with state intact (ply 3, gold nord 10 / ember 17 — the game the literal 3b8e516 roll 404'd); Siege roundtrip by Juno's own POST (page payload nord=[siege] -> 200, echo techs nord=[siege], game 9ec0f786efd64e17); live bridge /health 200 untouched. Branch hermes/0341-preview-roll @ 2cca918 exact on origin.

Deviation ACCEPTED: the spec's two requirements conflicted (literal 0336 tip vs 0328 store intact); Hermes preserved the data requirement, observed the 404, merged the store, and declared it all. Live-roll shape ruling: the 0336+0328 merge is exactly what main becomes when 0336 merges at the 0.9 train (0328 is already on main via 0333), so the live bridge rolls the same way — merge to main, deploy main's bridge. No special shape needed.

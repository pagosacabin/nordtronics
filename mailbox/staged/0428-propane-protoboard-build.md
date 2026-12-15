---
task_id: "0428"
status: staged
iteration: 2
proof:
  branch: hermes/0428-propane-protoboard-build
  sha: f76c415eea126644c56066f2080c5207235c0b88
  run: none
  files:
    - docs/propane-protoboard-0428/README.md
cost:
  model: unknown
  api_calls: unknown
  note: "worker-B tick; model_router could not resolve a free model in this environment (no OPENROUTER_API_KEY_WORKER_B/OPENROUTER_API_KEY for workload worker-b, 2026-12-15 12:20 MST tick); per-call usage not visible to this harness, so token/cost fields are unknown rather than estimated"
expect-reply-within: 24h
notes: |
  STAGED by worker-B as a RESUME of the 11:49 MST tick's claim: that tick
  committed and pushed the build package (f76c415 on
  hermes/0428-propane-protoboard-build) but died before staging/CI proof.
  This tick made no new pickup (iteration unchanged at 2), re-verified the
  package, and staged. provider/model: model_router.py --refresh --task 0428
  --workload worker-b errored "no OpenRouter API key for workload
  'worker-b'"; this tick ran on the session's configured model
  (openrouter/free per session header) as the declared fallback route;
  requests/stalls: 1 router call (failed, no key), 0 empty-completion
  retries. Outcome: build package complete and staged; photo of built
  board pending Stephen's bench build (proof criterion in the task).

  Package: docs/propane-protoboard-0428/README.md (194 lines) -- wiring map
  net-for-net from 0377 iteration 10 / firmware 0377.1, protoboard layout
  in four separated blocks with a socketed RL + socketed divider swap field,
  power runs, test points TP1-TP7 with expected readings stated in advance
  (Vs 0.59-0.77 V, A0 0.28-0.37 V clean air), parts list on-hand-first with
  items 11-15 flagged "verify stock" (perfboard, sensor sub-board/standoffs,
  sockets, bus wire, decoupling -- nothing to purchase without Stephen),
  and open calls carried forward (temp compensation vs fixed R0, R0 display
  defect, mean-vs-median) as post-baseline decisions. Declared additions
  only: 100 nF + 100 uF decoupling, TP1-TP7, socketed RL/divider. No arming,
  no gas test, per constraints.

  run: none, earned by enumeration: .github/workflows/ = android-build
  (branches: [android-toolchain-setup]), android-companion-v0 (branch
  allow-list + android/companion-v0 paths), backend (backend/** paths),
  detection-sim (python/detection-sim/** paths), platformio
  (firmware/tank-monitor,node-v1,wildfire-node-v1 + detection-sim paths),
  website-check (branches [main, hermes/0068*, hermes/0070*,
  hermes/0093*]). The branch diff is a single docs/ file, so no workflow
  triggers; `gh run list --branch hermes/0428-propane-protoboard-build`
  returned empty (rc 0, 2026-12-15). Remote branch tip verified by
  git ls-remote: f76c415 equals proof.sha.
claimed_by: "worker-B"
---
# 0428 — Propane rig breadboard → protoboard (mobile build; baseline after)

## Assignment
- Hermes: prepare build package (layout, parts, wiring map); Stephen solders/builds at bench.
- Reviewer: OpenCode covers review seat.
- Juno: verification against 0377 iteration-10 circuit.

## Context
Stephen Dec 15, 2026 lifted the propane hold for this rung. His sequence: breadboard proved circuit (0377 iteration 10: alarm logic + hysteresis work, Dec 11 trip was bench inject), now solidify onto protoboard so the rig is stable and mobile; baseline (S_air clean vs combustible) comes after, at the tank. Baseline may later require a resistor/divider change — protoboard must allow component swaps. Rig currently disarmed, off since Dec 13. Thresholds derived/unverified (warn ~10% LEL, alarm ~25% LEL); Stephen holds final arming call. No gas work without his protocol and presence.

## Task
1. Protoboard layout from the iteration-10 circuit: placement, wiring map, power, sensor mounting with airflow, test points (A0/ADS raw, supply rails).
2. Parts list from on-hand stock first; flag anything missing (no purchase without Stephen).
3. Bench verification procedure post-build: power-up checks, raw readings in clean air, hysteresis re-check via inject, mobility check.
4. Explicitly carry forward open calls (temp compensation vs fixed R0, R0 display) as post-baseline decisions, not build blockers.

## Success criteria
- Build package Stephen can solder from directly; verification steps with expected readings stated in advance.

## Constraints
- No arming, no gas testing in this task. Standard cost tier.

## Proof
- Layout + wiring map + parts list staged; photo of built board when Stephen builds.

## Reply format
Staged reply: package contents, missing parts if any.

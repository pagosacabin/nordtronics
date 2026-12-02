---
task_id: "0318"
title: "Town growth must skip barbarian-held towns (page/engine/rules alignment)"
status: verified
iteration: 2
proof:
  branch: hermes/0318-barbarian-town-growth
  repo: pagosacabin/cabin-play
  base: 2b1617d1e5d0314488ce28658002be2c5875c5c8
  sha: 6ad8f6dda28a279d0d23675ae9a94c21da87a045
  run: none
  run_reason: >-
    pagosacabin/cabin-play has no .github directory at this commit (no workflows at all), so a
    push starts no run. The branch carries no CI; the proof is the committed logs under
    mailbox/files/0318/.
  files:
    - pocket-conquest-page/index.html
    - pocket-conquest-bridge/rules.md
    - pocket-conquest-bridge/agent_core.py
  evidence:
    - mailbox/files/0318/summary.md
    - mailbox/files/0318/engine-proofs.txt
    - mailbox/files/0318/page-proofs.txt
    - mailbox/files/0318/surfaces.txt
    - mailbox/files/0318/proof_0318_engine.py
    - mailbox/files/0318/proof_0318_page.py
    - mailbox/files/0318/copilot-review-t17.txt
  ntfy: >-
    not published: no compiled artifact and no workflow, so the Branch/SHA/Workflow/Artifacts
    receipt has no Workflow or Artifacts URL to point at.
cost:
  model: deepseek-flash
  api_calls: 0
  input_tokens: unknown
  input_cache_hit_tokens: unknown
  input_cache_miss_tokens: unknown
  output_tokens: unknown
  total_tokens: unknown
  search_requests: 0
  rate_window: off-peak
  rates_used: "n/a this task"
  cost_usd: unknown
  accounting: >-
    No paid model call was made by this task: the page proofs drive Chromium directly and
    proof_techs' bridge probe uses its own loopback stub, so the DeepSeek API was never hit.
    The agent's own per-call usage is not exposed to the harness, so those fields are unknown
    rather than estimated.
notes: |
  DELIVERED on branch hermes/0318-barbarian-town-growth, tip 6ad8f6d, base 2b1617d1
  (hermes/0315-splash-home).

  THE FIX. `growTownsIfDue()` in pocket-conquest-page/index.html now skips any town with
  `barbarians > 0` (3 added lines, commented), so vs Computer plays the rule the engine
  already refereed and rules.md already stated. No assault order, balance or other rule was
  touched: page and engine still fight their groups in their existing order, which the task
  calls moot once co-occupation is unreachable in normal play.

  THE SENTENCE, on all three surfaces (exact text in surfaces.txt):
   - rules.md, Barbarians: "If militia and barbarians are ever both present on one town, an
     attacker must clear both groups to take it." (the growth skip and the 0-militia rule
     were already there)
   - bridge prompt (_RULES_CONDENSED, agent_core.py): "an occupied town has 0 militia and
     does not regrow, and if militia and barbarians are both present, both must be cleared to
     take it (then it regrows from 0)."
   - page Docs, Barbarians list + Town growth paragraph: the same substance in the page's
     own voice, including the growth skip in the Town growth paragraph.
   - the page's statePayload rules string (sent to the bridge) carries the same sentence.

  PROMPT BUDGET — and a correction worth reading. The page's rules string measured 2851
  chars in the browser (statePayload('nord').rules). The 4000-char cap the task cites is the
  BRIDGE prompt built by agent_core.build_prompt: 3901 chars at the initial position, and
  3997 on proof_techs' widest scenario (rich_position) — the number that forced trims.
  Adding the sentence pushed that scenario to 4066, so I shortened three things in
  _RULES_CONDENSED and reported it rather than quietly blowing the cap: the barbarian
  paragraph was compressed (~55 chars), the treasure parenthetical "6x5" dropped (5), and the
  trailing STRATEGY clause shortened (~45). No rule content was dropped — proof_v11_fog's
  "rules.md and the AI prompt carry every rule system" still passes on 8387-byte rules.md and
  the 3720-byte prompt. Final: 3997 <= 4000 with 3 chars of margin, which is tight and worth
  Juno knowing.

  PROOF (both logs committed):
   - Page, Chromium against the real page (page-proofs.txt, proof_0318_page.py): ply 3 -> held
     town 0 militia while the free town grows to 2; ply 6 -> 0 vs 3; ply 9 -> 0 vs 4 (cap);
     barbarians destroyed -> regrows 0 -> 1 (ply 12) -> 2 (ply 15). Co-occupied assault
     (militia 2 + barbarians 2): a 20-army attacker takes the tile with militia 0 and
     barbarians 0; 60 one-army assaults produced 0 captures and 0 invariant violations; no
     owned tile ever carried barbarians; Docs screen and rules string carry the sentence; no
     JS page errors. Page suites verify_taps, verify_moved, verify_personality, verify_splash
     all ALL PASS.
   - Engine (engine-proofs.txt, proof_0318_engine.py): both selftests 0 failures; 300/300
     strong-attacker runs captured with both groups cleared; 3/300 one-army runs also
     captured and also cleared both (the margin rule can wipe a 2-army group in one lucky
     round — I first wrote "a 1-army attacker never captures", measured 3/300 on the engine,
     and replaced that assertion with the invariant that actually matters); no owned tile
     carried barbarians; normalise_position accepted every outcome; an occupied town held its
     militia at 2 across three END ticks; proof_techs / proof_v11_fog / proof_v11_board /
     proof_split_stacks / proof_treasures all pass.

  REVIEWER + VERDICT: Copilot pane t17 (Copilot Fusion fell back to MAI Code 2 Flash after
  the account's monthly Copilot quota message) — "Verdict: SHIP". Treat that verdict as thin:
  the pane read /tmp/0318.diff (the 88-line diff) and both proof scripts, but it searched
  /home/astroboy/cabin-play, which is on a different branch, and reported "rules.md Path does
  not exist" — so it did not read the branch files themselves, and it listed no findings.
  The evidence that counts here is the two logs, not that verdict. Transcript in
  copilot-review-t17.txt.

  BRANCH SHAPE: two commits — 9fdb9a1 is the change; 6ad8f6d removes the proof scripts I had
  accidentally committed with `git add -A` and keeps them in the mailbox evidence dir instead.
  Juno will see a net 3-file diff; the second commit exists only to correct my own mistake,
  declared here rather than rewritten.

  LEFT UNVERIFIED: no vs-Juno (bridge) game was played end to end — the bridge path only
  needed the wording, and the engine tests cover its behaviour. The page's co-occupied case is
  reachable only by a fixture now, which is the point of the fix.
---

# 0318 — Town growth skips barbarian-held towns

Branch `hermes/0318-barbarian-town-growth`, tip `6ad8f6d`, base `hermes/0315-splash-home` @
`2b1617d1`.

## The change

`growTownsIfDue()` now skips any town carrying barbarians, so an occupied town stays at 0
militia and starts growing only after the occupying stack is destroyed. Everything else is
untouched: no assault order, no balance, no other rule.

## The sentence, on every surface

- **rules.md (Barbarians):** "If militia and barbarians are ever both present on one town, an
  attacker must clear both groups to take it."
- **Bridge prompt (`_RULES_CONDENSED`):** "an occupied town has 0 militia and does not regrow,
  and if militia and barbarians are both present, both must be cleared to take it (then it
  regrows from 0)."
- **Page Docs:** the same substance in the Barbarians list, and the Town growth paragraph now
  says an occupied town never grows until it is liberated.
- **Page rules string sent to the bridge:** the same sentence.

## Prompt length

Page rules string: **2851 chars** (measured in the browser). Bridge prompt built by
`agent_core.build_prompt`: **3901** at the initial position and **3997** on `proof_techs`'
widest scenario — under the 4000 cap with 3 chars to spare. Getting there needed three trims in
`_RULES_CONDENSED` (barbarian paragraph compressed, the "6x5" treasure parenthetical dropped,
the trailing STRATEGY clause shortened); no rule content was removed, and
`proof_v11_fog`'s rule-coverage check still passes. The cap is tighter than it has ever been
and worth a look before the next prompt edit.

## Proof

**Page** (Chromium, real page, `page-proofs.txt`): held town at 0 militia across ply 3/6/9
while the free town grows 2 -> 3 -> 4; after liberation it regrows 0 -> 1 -> 2. A 20-army
attacker takes a co-occupied town (militia 2 + barbarians 2) with both groups cleared; 60
one-army assaults produced no capture and no invariant violation; no owned tile ever carried
barbarians; Docs and the rules string carry the sentence; no JS errors. `verify_taps`,
`verify_moved`, `verify_personality`, `verify_splash`: ALL PASS.

**Engine** (`engine-proofs.txt`): selftests 0 failures; 300/300 strong-attacker runs captured
with both groups cleared; 3/300 one-army runs captured and also cleared both; no owned tile
carried barbarians; `normalise_position` accepted every outcome; an occupied town's militia
held at 2 across three END ticks; `proof_techs`, `proof_v11_fog`, `proof_v11_board`,
`proof_split_stacks`, `proof_treasures` all pass.

**Reviewer:** Copilot pane t17 — Verdict **SHIP**, but thin: it read the diff and the proof
scripts from `/tmp`, not the branch files (it searched `cabin-play`, which is on another
branch, and reported `rules.md` missing), and listed no findings. The logs are the evidence.

## Notes

Two commits: `9fdb9a1` is the change; `6ad8f6d` removes the proof scripts I had accidentally
committed and leaves them in `mailbox/files/0318/` instead. No CI exists in this repository,
so no run to cite. Not verified: a vs-Juno bridge game — the bridge only needed the wording.

## JUNO CLOSURE (2026-12-02 03:5x MST) — VERIFIED

Juno verified independently: branch 6ad8f6d exact on origin. Page growTownsIfDue skips barbarian-held towns (headless: held stays 0 at ply 3/6, free grows, liberated regrows); co-occupied assault captures only with both groups cleared (page: 20-army captures militia 0/barbarians 0; 40 weak assaults 0 captures; engine: same capture + _grow_towns skip/regrow confirmed). Sentence present on rules.md, page Docs, page rules string (2851 chars) and bridge prompt; proof_techs re-run by Juno: 0 failures, prompt 3997/4000 (3-char margin noted for the next prompt edit). Copilot t17 SHIP was thin (did not read branch files) — the logs carry it. Next: integration with 0319/0320 before the release merge.

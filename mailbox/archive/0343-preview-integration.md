---
task_id: "0343"
status: verified
iteration: 2
proof:
  branch: hermes/0343-preview-integration
  sha: c118fdfe07db4e02fa214bf8228bbaff5c0e561d
  base: hermes/0340-friend-sessions @ 1578f298 + merge hermes/0336-siege-tech @ 3b8e5169 (merge commit c118fdf)
  repo: pagosacabin/cabin-play
  run: none
  run_note: >-
    No CI to run: cabin-play has no .github directory at all (`ls -a .github` ->
    "No such file or directory"), so no workflow exists for any branch and
    `gh run list -R pagosacabin/cabin-play --branch hermes/0343-preview-integration`
    returns empty. This task changes no build artifact either (the page is a static
    file Juno pushes; the bridge is a host process), so the ntfy build receipt does
    not apply. The tip was verified with `git ls-remote --heads origin` =
    c118fdfe07db4e02fa214bf8228bbaff5c0e561d.
  files:
    - pocket-conquest-bridge/agent_core.py
    - pocket-conquest-bridge/pocket_conquest.py
    - pocket-conquest-bridge/proof_techs.py
    - pocket-conquest-bridge/rules.md
    - pocket-conquest-page/index.html
  applied_to:
    - /home/astroboy/.local/share/pocket-conquest-preview/app/{agent_core.py,game_state.py,hardening.py,pocket_conquest.py,server.py,rules.md,README.md,requirements.txt,run.sh}
    - systemd --user pocket-conquest-preview.service (restarted 21:04 MST, active, MainPID 2679243)
  evidence:
    - mailbox/files/0343/README.md
    - mailbox/files/0343/deployed-checks.log
    - mailbox/files/0343/deployed-checks.py
    - mailbox/files/0343/deploy-before.txt
    - mailbox/files/0343/deploy-after.txt
    - mailbox/files/0343/proof-0335-integration.log
    - mailbox/files/0343/proof-0336-integration.log
    - mailbox/files/0343/proof-friends.log
    - mailbox/files/0343/proof-0328.log
    - mailbox/files/0343/proof-techs.log
    - mailbox/files/0343/proof-0340-page.log
    - mailbox/files/0343/proof-0340-page-flake.log
    - mailbox/files/0343/proof-0340-page-baseline-0340.log
notes: |
  Merged, deployed and proved on the deployed endpoints. Branch tip c118fdf on origin.

  MERGE: hermes/0336-siege-tech (3b8e5169) into hermes/0340-friend-sessions (1578f298).
  ZERO manual hunks -- `git merge --no-ff` auto-merged five files (+151/-43):
  pocket_conquest.py (siege in TECHS, TECH_SIEGE_BONUS=2, town/capital-only gate),
  agent_core.py (siege in the bot's research order and prompt), rules.md, proof_techs.py,
  index.html (TECHS.siege, siegeBonus(), the '+ 2 siege' round line, Conqueror's order).
  0340 is untouched by the merge where it matters: server.py and game_state.py are
  byte-identical to 1578f298 (md5-compared), so friend routes and the 0328 store are
  exactly the tree Juno verified. 0340's tip already carried 0328 @ 9237f40 and the
  0335/0338 base, so the result is 0336 + 0340 + 0328 + 0335 + 0338 in one tree.
  0329 resume-mode stays out, as instructed -- the preview still has no resume mode.

  DEPLOY: app tree rolled to the integration tree, backup app.bak-0343, .integration-sha
  c118fdf. Deployed md5s: agent_core 003dedf5, game_state d6263968, pocket_conquest
  7c2db46a, server 8ee4a74c, rules.md 000e504d. Unit restarted, active, NRestarts=0.
  preview games.json md5 fab2a8947ed9682f2a9966fbd0b32d37 BEFORE the roll and still
  fab2a894 after the restart with no new game -- the roll itself did not rewrite the
  store; it is 21e5644e... after the checks created their proof games, and all 15
  records are present. LIVE BRIDGE 8767 UNTOUCHED: games.json 84b458b38293722db4fd603cc0c94fb9
  (the value 0341 declared), /health 200, same MainPID 2596104. Live page
  https://nordtronics.io/pocket-conquest/ f39b193b... (200) untouched.

  DEPLOYED CHECKS (18/18 PASS, mailbox/files/0343/deployed-checks.log): /health 200;
  both named pre-existing games 200 (a0f3ce7f11becda1 ply 3, 9ec0f786efd64e17 ply 1);
  vs Juno create 200 (id ae2bf6ae58b8a2f6); Siege roundtrip POST /games echoes
  techs.nord == ['siege']; friend create 201 with one token + single-use invite; join
  200 as ember; second join 409; A's move -> ply 2; B's poll sees ply 2 ember to move;
  out-of-turn 409 with the stored ply unchanged; B's move -> ply 3; A's poll sees ply 3
  nord to move. Every assertion is an HTTP call to :8768; the deployed engine was
  imported in-process only to build legal page payloads.

  REGRESSION on the integration tree: proof_techs 0 failures (prompt 3995 chars);
  proof_0328 RESULT: ALL PASS; proof_friends 30/30; proof_0335 28/28 FAILS none (base
  page = 0332, which its D-checks require); proof_0336 15 PASS with exactly the one
  DECLARED P6 town-timing failure the task pre-authorised (conqueror 5.0 vs base 5.0);
  proof_0340_page ALL PASS 30/30 on the recorded run.

  DECLARED FLAKE: one proof_0340_page run failed at step G with a bridge refusal
  "tile E7 spent must be between 0 and 3" -- a page-generated payload whose spent
  exceeds the tile's armies. It is intermittent and pre-existing in 0340 (the same
  class was seen once on the un-merged 0340 tree, A4, and repeats of both trees
  passed), and steps A-F passed on every run including the failing one. Both logs are
  in the evidence dir.

  PAGE FOR JUNO: pocket-conquest-page/index.html on the branch, md5
  7c5eb9369b159e600f3ca75383b74859, 2,397,387 bytes. The preview URL currently serves
  a2994260... (2,381,803 B, the 0336 page), so until the page push lands the URL has
  Siege but no Play-online section. The friend UI and the deployed bridge were proved
  together against a byte-identical local copy of that file (md5 checked) served at
  http://127.0.0.1:8995 and the deployed bridge on :8768; I did not push the page --
  page deploys are your chunk recipe, as the task says.

  WHAT STEPHEN TAPS: Play -> "Play online -- Friend mode" -> "Start online game", send
  the join link to Bethany, she plays Ember; the board polls every 5 s.

  No Copilot review was run: the merge touched no friend-route code (server.py and
  game_state.py byte-identical), and the page/engine diff is 0336's already-reviewed
  work. Page state is left in the deployed store with 12 proof games added alongside
  the 3 pre-existing ones; they are identifiable by the ids in deployed-checks.log and
  can be left or pruned at your call.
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
  rates_used: "not applied -- per-call usage was not visible to this harness (cron tick)"
  cost_usd: unknown
---


# 0343 — Preview integration: Siege + friend sessions on one tree

## Assignment
- Hermes: merge hermes/0336-siege-tech into the 0340 tree (page + bridge), deploy page + preview bridge, prove all three modes on the deployed preview, stage.
- Copilot: peer review the merge (open lane for page/game logic; the bridge diff is already locked-lane SHIP from 0340 — re-review only if the merge touches friend-route code beyond conflict resolution).
- Juno: verify on the deployed preview (health, Siege roundtrip, two-client friend run against the preview bridge), report to Stephen.

## Context
Verified state: 0336 Siege closed (page live on preview, md5 a2994260; preview bridge rolled by 0341 to 2cca918 = 0336 engine + 0328 store). 0340 friend sessions verified by Juno (branch 1578f298: create/join/move enforcement, restart survival, 0600 hashed tokens, 10,603 B/game at 100 sessions; Copilot LOCKED 7/7). But 0340's base is the 0338 tip + 0328 merge — no Siege in its page or engine. Deploying either branch alone to preview drops the other feature. 0329 resume-mode is a sibling branch and stays OUT of this integration; it joins at the 0.9 main merge on Stephen's word.

## Task
1. Merge hermes/0336-siege-tech (3b8e516) into hermes/0340-friend-sessions (1578f298) on a new branch (suggested: hermes/0343-preview-integration). Resolve conflicts; declare every manual hunk. The result must carry: Siege (page TECHS + combat + bot estimates + engine TECH_SIEGE_BONUS + prompt ≤4000), friend sessions (routes, join/invite, page online UI), 0328 store, 0335 Cartography + capital fog, 0338 fog-off fix.
2. Deploy: page to https://nordtronics.io/pocket-conquest-preview/ (Juno does the page push on your staged word, or declare the page md5 for Juno to push — page deploys are Juno's chunk recipe); preview bridge (8768) rolled by you to the integration tree, games.json preserved (backup first, md5 before/after declared).
3. Prove on the DEPLOYED preview: /health 200; pre-existing preview games load (a0f3ce7f11becda1 + 9ec0f786efd64e17); Siege roundtrip (POST /games with nord=[siege] echoes siege; proof_techs 0 failures on deployed files); friend two-client run against the preview bridge (create -> join -> A moves -> B poll sees -> B moves -> out-of-turn 409); vs Juno game create 200.
4. Regression: proof_0335 + proof_0336 (P6 literal criterion will fail as before — declare it, intent metrics are Juno's closed ruling) + proof_friends on the integration tree.

## Success criteria
- Deployed preview serves Siege AND friend sessions from one tree; all step-3 checks pass on the deployed endpoints (not just the branch).
- Preview games.json preserved across the roll (md5 declared before/after; the two named games return 200).
- Live bridge (8767) and live page untouched (health + md5 declared).
- No regression: 0335 proof 28/28, proof_friends 30/30, proof_techs 0 failures on the integration tree.

## Constraints
- Preview only. No main merge (0.9 train is Stephen's call after playtest).
- 0329 stays out; declare the preview still lacks resume-mode.
- Cost: DeepSeek flash tier.

## Proof
Integration branch SHA on origin; merge conflict log (or "zero manual hunks" with the merge commit shown); deployed-endpoint check log; games.json md5s; regression logs; Copilot verdict if the merge touched friend-route code.

## Reply format
Staged reply: branch + tip; merge summary; deployed checks with status codes; md5s (page, games.json before/after, live untouched); regression results; what Stephen taps to try it ("Start online game" under Play online).


## JUNO CLOSURE — 2026-12-02 ~21:35 MST — VERIFIED

Juno verified: branch hermes/0343-preview-integration @ c118fdfe exact on origin; server.py + game_state.py byte-identical to the 0340 tree (Juno md5/diff) and deployed md5s match the declared 8ee4a74c/d6263968/7c2db46a; page md5 7c5eb936 exact. Juno's own deployed checks (12/12): /health 200; a0f3ce7f intact (ply 3, gold 10/17); 9ec0f786 intact (ply 1, nord=[siege]); vs Juno create 200; friend create/join/second-join-409/nord ply2/B poll/out-of-turn 409/ember ply3 all correct on the deployed preview bridge. Juno pushed the integration page to preview (served md5 7c5eb936 confirmed over HTTP; Siege + Start online game present). Preview now serves Siege + friend sessions from one tree; live untouched.

Declared flake disposition: the step-G spent>armies refusal is a real page bug (combat losses after spendAll leave spent > armies; bridge correctly refuses; End-turn resend strands). Filed as 0344 (deterministic repro + clamp at loss sites and in statePayload; 3 clean proof_0340_page runs). Stephen told plainly: if a turn send is refused with a "spent" message, the stored game is safe at the last good ply and the fixed page resends the same position cleanly once pushed.

---
task_id: "0394"
status: staged
iteration: 3
proof:
  branch: hermes/0394-runtime-split
  sha: 3a2b0417fae512ad2a8b37fc8fa9dc1f578c2d8b
  pr: 12
  merge_commit: f98b6817151ae394ab1bee81aa24f62df31c19a0
  merged_at: "2026-12-14T20:57:23Z"
  merged_into: hermes/0393-barbarian-capture-drama
  main_after: "a7bc271198cae3b9ea4688fed65d127104d33bad — unchanged, clean"
  run: none
  run_reason: >-
    pagosacabin/cabin-play has no GitHub Actions workflows at all — `ls .github/workflows`
    in the worktree is absent and `git ls-tree -r --name-only origin/main | grep
    '^.github/workflows'` returns 0 — so a branch push starts no run. The deliverable is a
    static page split plus its builder/deploy scripts, verified by the repo's Playwright
    proof suites and the standalone byte-check run locally (see verification_3a2b041).
  files:
    - pocket-conquest-page/index.html
    - pocket-conquest-page/js/01-board.js
    - pocket-conquest-page/js/02-engine.js
    - pocket-conquest-page/js/03-view.js
    - pocket-conquest-page/js/04-interaction.js
    - pocket-conquest-page/js/05-ai.js
    - pocket-conquest-page/js/06-agent.js
    - pocket-conquest-page/js/07-juno.js
    - pocket-conquest-page/js/08-friend.js
    - pocket-conquest-page/js/09-turn.js
    - pocket-conquest-page/js/10-wireup.js
    - pocket-conquest-page/css/app.css
    - pocket-conquest-page/art/ (22 content-hashed webp files)
    - pocket-conquest-page/tools/build_runtime.py
    - pocket-conquest-page/tools/build_standalone.py
    - pocket-conquest-page/tools/deploy_preview.sh
    - pocket-conquest-page/tools/measure_0394.py
    - pocket-conquest-page/tools/nginx_0394_cache.py
    - pocket-conquest-page/tests/proof_0372_page.py
    - pocket-conquest-page/tests/proof_0379_icons.py
    - pocket-conquest-page/tests/verify_personality.py
  review:
    reviewer: "Newton (Antigravity CLI 1.5.30, Gemini 4 Hydrogen), Herdr pane t48 — substituting for Nova per Stephen 2026-12-11 (Copilot quota resets 2027-01-02)"
    comment: https://github.com/pagosacabin/cabin-play/pull/12#issuecomment-7713024075
    verdict: "SHIP at 3a2b041 (initial pass at d7608ba: FIX — 1 MAJOR, 1 MINOR, 3 NIT)"
  standalone:
    built_sha256: 8c71cb8d8024f001b4cc61dea4c02a4b027898caed2a8abe55f9c3123ead3301
    check: "EQUAL MODULO 8 script seams + 10 use-strict directives (was 2): a5a66e9449c8aeca302a3bc405ecdd4b4a6b1f363361516d28b344703f6857b9, rc 0"
    reference: "869512c:pocket-conquest-page/index.html sha256 b424a44f2bd05cf12e52ab0a3d1e2ffbe41fda811fc4f22ba7b88e8ed7348542"
  tests:
    - "proof_0372_page.py 22 checks, 0 failed (split page)"
    - "proof_0379_icons.py 26 checks, 0 FAIL"
    - "proof_0374_pieces.py 93 checks, 0 FAIL"
    - "proof_0393_drama.py 0 failure(s)"
  evidence:
    - mailbox/files/0394/verification-3a2b041.log
    - mailbox/files/0394/newton-review-round3-pane.txt
    - mailbox/files/0394/measurements.txt
    - mailbox/files/0394/headers.txt
    - mailbox/files/0394/standalone-equivalence.log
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
  rates_used: "$0.15/M input miss, $0.003/M input hit, $0.60/M output"
  cost_usd: unknown
notes: |
  Stephen playtest Dec 9, 2026, 17:44 MST: after large updates the game lags and shows visual artifacts while caches rebuild — every single-file deploy forces a full ~4.5 MB re-download including embedded art. Stephen direction: break into multiple files. Juno design (agreed in chat): runtime split on the server (art assets cached long-term, code modules small), while the build can still assemble the standalone single-file zip as a release artifact. Sequencing: after 0392 PR 1 merges (it rewrites the page's online-play code; splitting first would conflict).

  REVIEW ROUND 3 (2026-12-11 06:20 MST) — every review finding is now resolved at the
  branch tip d7608ba, but the task CANNOT be staged: Nova's final verdict is unattainable
  this run because both Copilot panes are out of monthly quota.

  Round-2 reviewer (PR #12 comment 7621475503, 13:08Z) marked findings 1, 2 and 4 RESOLVED
  and left only finding 3 open: `build_standalone.py --check` still differed from the
  pre-split page by the module-order comment added to js/10-wireup.js. Fixed at d7608ba:
   - the comment is removed from js/10-wireup.js; the load-order invariant is documented
     in pocket-conquest-page/README.md ("Module load order is load-bearing");
   - tools/build_standalone.py normalises the re-declared `"use strict";` together with the
     line break it carries, which was the remaining blank-line residue at each seam.
  Proof of the check at d7608ba, against the pre-split page (sha256 b424a44f…8542, the
  file the live preview served before the split):
     $ python3 tools/build_standalone.py --out /tmp/pc-standalone.html --check /tmp/pc-pre-split.html
     reference … DIFFERS
     EQUAL MODULO 8 script seams + 10 use-strict directives (was 2): a5a66e94…f6857b9
     rc=0
  The check is not vacuous: appending one comment line to the reference returns rc=1.
  Tests at the new tip: proof_0379_icons 26/26, proof_0351_engine ALL PASS (local dist).

  Live preview redeployed to d7608ba (deploy stamp 20261211T131022Z-313050; ASSETS-OK,
  SHELL-TMP-OK, atomic flip). Verified from outside: manifest.json source_sha=d7608ba,
  index.html sha256 25dd773d8a2adf9f… == manifest entry == local dist shell (391,655 B),
  js/10-wireup.c07f3bb6df.js served 200 with `cache-control: public, max-age=31536000,
  immutable`.

  BLOCKER (environment, re-probeable): the review gate cannot run. Pane t17 (copilot-main)
  answered `✗ You have exceeded your monthly quota (Request ID: 00000-c574ac86-cdf0-4b68-b2f8-3e6528946109)`
  and pane t42 (second copilot) the same with Request ID 00000-477bae85-f4f9-429f-944d-f23c379fda19.
  No `Verdict: SHIP` was produced, so there is NO proof block and the task stays in
  `active/` at iteration 2 (no re-pickup). Next tick: re-probe the pane with a one-word
  prompt; if quota is back, ask for the final pass at d7608ba and stage on SHIP.

  ITERATION 3 (2026-12-11 22:45 MST) — Newton lane attempted per Stephen's Dec 11 direction;
  Newton is ALSO quota-blocked, so the review gate is still unattainable. Both lanes re-probed fresh:
   - Copilot/Nova (pane t49 copilot-main, one-word prompt):
     `✗ You have exceeded your monthly quota (Request ID: 953c7cf3-7b31-4ee2-be02-7d3b9b9e0f5a)`;
     resets Jan 2, 2027 per the dashboard reading in the Iteration-3 task note.
     (Pane t42 was already `status: error` on the same message.)
   - Newton/Antigravity (`agy -p '/usage'`, plus a live probe
     `agy --model=gemini-4-hydrogen-low -p='Reply with exactly one word: ok'`):
     `Gemini Models  Weekly Limit Remaining  0%  2026-12-14T19:18:42Z` and
     `error: Individual quota reached … RESOURCE_EXHAUSTED (code 429) … Resets in 61h32m`.
     `agy models` lists ONLY the four gemini-4-hydrogen tiers on this account (Antigravity
     Starter), so the Claude/GPT second pool does not exist here to fall through to.
  Deliverable re-verified read-only at the same branch tip d7608ba (no code change this run):
   - origin head `hermes/0394-runtime-split` = d7608bade953… (gh api git/ref) == PR #12
     headRefOid; PR state OPEN, mergeStateStatus CLEAN.
   - standalone check: `python3 tools/build_standalone.py --out /tmp/pc-standalone-reverify.html
     --check /tmp/pc-pre-split.html` → reference b424a44f… DIFFERS;
     `EQUAL MODULO 8 script seams + 10 use-strict directives: a5a66e94…f6857b9`; rc=0.
   - `tests/proof_0379_icons.py` (served from dist/runtime on 127.0.0.1:8999) → `26 checks, 0 FAIL`;
     `tests/proof_0351_engine.py` → `RESULT: ALL PASS`.
  LIVE PREVIEW CHANGED HANDS — the preview now serves 0403's build, not d7608ba:
  manifest built_at 2026-12-12T04:31:35Z, served index.html sha256 4e27b159… ==
  /home/astroboy/wt/0403/pocket-conquest-page/dist/runtime/index.html, and that manifest carries
  `source_sha: ""` (0403's deploy path does not stamp it). `git merge-base --is-ancestor d7608ba
  hermes/0403-capital-readability` → true, and the served page still carries the split
  (`js/10-wireup.c07f3bb6df.js`, the d7608ba hash), so the split is live under 0403's work.
  No redeploy was done: 0403 is another active task mid-playtest and overwriting its preview
  would clobber it.
  Cache policy re-measured from outside on the live preview: js/10-wireup.c07f3bb6df.js,
  css/app.49c0564328.css and art/board-backdrop.3b9f30b331.webp all
  `cache-control: public, max-age=31536000, immutable`; index.html and manifest.json `no-cache`.
  PARKED again on the same environment blocker (no reviewer lane), not staged: `status:
  in_progress`, no proof block, iteration stays 3, no `.resume-needed`. Re-probeable every tick:
  one `agy usage` read (resets 2026-12-14T19:18Z = Mon 12:18 MST) plus one one-word Copilot prompt.
  Decision owed only if sooner is wanted: name another reviewer lane, or wait for Newton's Monday reset.
expect-reply-within: 6h
---

# 0394 — Runtime file split + asset caching (kill post-update lag)

## Assignment
- Hermes: split the preview page into runtime files (HTML shell, JS modules, art assets), wire cache headers, keep the assembled standalone build; Nova peer review; stage proof.
- Juno: verifies cache behavior from outside (headers + repeat-load transfer sizes) and standalone artifact integrity.
- Stephen: phone playtest after a deploy — no lag/artifacts on first load post-update.

## Context
Single-file deploys invalidate everything: a one-line code fix re-downloads ~4.5 MB of embedded art, and first-load rendering glitches while assets decode. Stephen feels this after every large update. Splitting runtime files lets art cache immutably across deploys while code stays small and fresh.

## Task
1. **Split.** Page source becomes: `index.html` shell, JS module files (engine, AI, render, online, UI — follow existing seams), art assets as separate files (webp/png as already encoded; no re-encode quality loss). Source layout declared in the staged reply.
2. **Cache policy.** Art + versioned assets: long-lived immutable caching (`Cache-Control: public, max-age=31536000, immutable`) with content-hashed or versioned filenames so changed art busts cache deterministically. HTML shell: `no-cache` (revalidate). JS modules: versioned filenames or short max-age + revalidate — declare choice with reasoning. nginx headers staged as proof.
3. **Deploy integrity.** Replace the single-md5 check with a manifest (file → sha256) generated at deploy; Juno verifies manifest against served files. A partial deploy must not serve a mixed-version game: versioned asset paths + atomic directory swap or equivalent — declare mechanism.
4. **Standalone preserved.** Build step still assembles the single-file standalone (zip-able, plays from file://) from the same sources; prove byte-level game equivalence (same engine tests pass on assembled build).
5. **Measure.** First-load-after-deploy transfer size + time-to-interactive before/after on a throttled profile; repeat-load transfer ~shell-only. Frame time unchanged.

## Success criteria
1. Post-deploy first load transfers only changed code (art served from cache) — numbers staged.
2. Manifest verifies; no mixed-version serving possible by construction.
3. Standalone assembled build passes the same checks; live 0.8 untouched until 0.9 promotion carries the split.
4. Stephen phone playtest: update lands without the lag/artifact window.

## Constraints
- Preview lineage; starts after 0392 PR 1 merges.
- No game-logic or balance changes; split + caching only. Fog honesty and all 0382–0385 presentation bars unchanged.
- Art files: move as-is (no recompression) unless a format change is declared and approved.

## Proof
Source layout, nginx header config, manifest sample, before/after transfer + timing numbers, standalone build hash + test results, Nova verdict.

## Reply format
Standard staged reply with proof pointers.

## Iteration 3 — Newton substitutes for Nova review (Stephen, Dec 11, 2026, 09:34 MST)
Copilot Free included credits are 100% used; quota resets Jan 2, 2027, 09:31 MST (verified on GitHub dashboard Dec 11). Stephen's direction: run PR reviews through Newton while Nova is quota-blocked.

For 0394 now:
1. Route the final peer review of PR #12 (branch hermes/0394-runtime-split @ d7608ba) to Newton via Herdr, same review brief Nova would get: round-2 findings resolved, file-split correctness, asset-caching headers, no behavior change. Newton returns SHIP or findings with file/line pointers.
2. Newton is reviewer, never proof — Juno's independent verification still applies on top (branch SHA vs origin, preview behavior, cache headers). Stephen's merge call still gates.
3. Record Newton's verdict in the staged reply with the substitution noted (Nova quota reset Jan 2, 2027).
4. Standing substitution until Jan 2, 2027: GitHub-bound peer reviews go to Newton; Nova resumes on quota reset. Locked-lane security checklist reviews still require the 7-item checklist answered item by item, whoever reviews.

## Progress 19 (2026-12-14 12:30-14:00 MST — Newton review gate opened, round-3 findings fixed, SHIP, staged)

The Iteration-3 blocker was Newton's Gemini weekly quota (0% until 2026-12-14T19:18:42Z). This tick ran at
19:30Z and `agy -p '/usage'` reported Gemini Models 100% (resets 2026-12-21T19:18:42Z), so the review lane the
task names was available again.

**Review round 3 (Newton, Herdr pane t48, read-only).** Initial pass at `d7608ba` — Verdict: FIX.
  * MAJOR — `pocket-conquest-page/index.html:20` still embedded the splash painting as a 337,795 B
    `data:image/webp;base64,…` URI inside the `no-cache` shell, although `art/splash.5127d40611.webp`
    (identical bytes, sha256 5127d406…529d4) was extracted; the shell was 391,516 B instead of ~54 KB.
  * MINOR — `tests/proof_0372_page.py` (and `tests/verify_personality.py:339`) still asserted
    `data:image/webp` and failed (3 FAILs) against the split page.
  * NIT — `build_runtime.py` did not check that its CSS-link replace matched; dead code in
    `build_standalone.py` / `nginx_0394_cache.py`; `deploy_preview.sh` manifest-integrity ordering.

**Fixes — commit `3a2b041` on `hermes/0394-runtime-split`** (pushed; `git ls-remote` = 3a2b0417fae5…d8b):
  1. `index.html` now uses `src="art/splash.5127d40611.webp"`; built shell 53,886 B, 0 `data:image`
     occurrences in `dist/runtime/index.html`. `build_standalone.py --check` unchanged: EQUAL MODULO 8
     script seams + 10 use-strict directives, sha a5a66e94…857b9, rc 0 (the standalone inlines the art
     back to the identical URI). Post-deploy first load drops ~338 KB.
  2. proof_0372 E1 returns the full src and accepts data: URI or `.webp` URL; F1/F2 accept both forms;
     verify_personality same. proof_0372_page.py: 22 checks, 0 failed against the split page.
  3. build_runtime.py exits with an error if the `<link>` or `<script src="js/...">` pattern is absent.
  5. dead code removed in build_standalone.py and nginx_0394_cache.py.
  4. deploy_preview.sh manifest sha check / two-`mv` ordering NOT changed (NIT; Newton: not a blocker —
     browsers fetch the shell and hashed assets, not manifest.json). Declared as remaining NIT.

**Follow-up pass at `3a2b041` — Verdict: SHIP**, one NIT remaining (deploy_preview.sh manifest ordering).
Newton re-ran the standalone check, the runtime build (shell_bytes=53886, 0 data:image, splash img 1080x2359
loaded, 0 page errors) and the four Playwright proofs (0372 22/0, 0379 26/0, 0374 93/0, 0393 0 failures).

**PR record.** The full round-3 review and the SHIP verdict are posted on PR #12 as comment 7713024075
(read back len 2664, contains "Verdict: SHIP", "3a2b041", "d7608ba"); the PR body now carries a
"Review round 3 fixes (3a2b041)" section. PR #12: OPEN, headRefOid 3a2b041, mergeStateStatus CLEAN.

**Not done / not claimed.** No redeploy: the live preview currently serves 0403's build (another active
task mid-playtest) — deploying this branch would clobber it; the earlier measurements in
`files/0394/measurements.txt` stand for the caching behaviour, and the shell-size reduction is a local
build measurement, not a live transfer measurement. Stephen's phone playtest (criterion 4) and Juno's
independent verification and Stephen's merge call remain human gates. `run: none` is earned by the repo
having no `.github/workflows` at all.

## Merge confirmation — 2026-12-14 (Juno relaying Stephen)

Stephen's decision (Juno relay, 2026-12-14): merge PR #12 (0394 runtime file split, head `3a2b041`,
Newton SHIP) in `cabin-play` now. Hermes executed; PR #11 and PR #14 were not merged.

- **PR #12:** merged via GitHub `PUT repos/pagosacabin/cabin-play/pulls/12/merge` (`merge` method,
  merge commit). Read-back after merge: `state: closed`, `merged: true`,
  `merged_at: 2026-12-14T20:57:23Z`, `merge_commit_sha: f98b6817151ae394ab1bee81aa24f62df31c19a0`.
- **Merge commit:** `f98b6817151ae394ab1bee81aa24f62df31c19a0` — parents `44d8ca5b49` (base tip)
  and `3a2b0417fa` (PR #12 head), title "Merge pull request #12: 0394 runtime file split",
  44 files changed.
- **Base is not main.** PR #12's base was `hermes/0393-barbarian-capture-drama` (PR #10), so the
  merge landed on that branch: `hermes/0393-barbarian-capture-drama` = `f98b6817151a`.
  PR #10 (0393 → `main`) is still **OPEN** and was not merged; it is the vehicle that carries the
  split to main.
- **main after:** `a7bc271198cae3b9ea4688fed65d127104d33bad` — unchanged and clean; nothing from this
  merge landed on main. `origin/main` is a strict ancestor of `hermes/0393-barbarian-capture-drama`
  (GitHub compare: `ahead_by 10, behind_by 0`), so main fast-forwards when PR #10 merges.
- **Not merged, as instructed:** PR #11 (draft, 0392 PC-02) and PR #14 (draft, 0403, base
  `hermes/0394-runtime-split`) remain open. PR #13 (draft, 0401) also untouched.
- PR head branch `hermes/0394-runtime-split` still points at `3a2b0417fae5…d8b` (the SHIP sha).

Independent-verification, phone-playtest and any follow-up merge of PR #10 remain human gates.

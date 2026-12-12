---
task_id: "0394"
status: in_progress
iteration: 3
proof: []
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

---
task_id: "0394"
status: in_progress
iteration: 2
proof: []
notes: "Stephen playtest Dec 9, 2026, 17:44 MST: after large updates the game lags and shows visual artifacts while caches rebuild — every single-file deploy forces a full ~4.5 MB re-download including embedded art. Stephen direction: break into multiple files. Juno design (agreed in chat): runtime split on the server (art assets cached long-term, code modules small), while the build can still assemble the standalone single-file zip as a release artifact. Sequencing: after 0392 PR 1 merges (it rewrites the page's online-play code; splitting first would conflict)."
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
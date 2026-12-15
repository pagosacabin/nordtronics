---
task_id: "0372"
status: verified
iteration: 2
proof:
  branch: "hermes/0372-playtest-fix-round-2"
  sha: "6caf11ad234ce055c3c0ca73ebd1a09e3df1d824"
  base: "0f5b46efa065bf0027d1648faefdf35e2ce31711"
  repo: "pagosacabin/cabin-play"
  sha_verified: >-
    git ls-remote --heads origin refs/heads/hermes/0372-playtest-fix-round-2 ->
    6caf11ad234ce055c3c0ca73ebd1a09e3df1d824, read after the push and equal to the
    worktree HEAD. The base is 0371's branch tip (staged, not yet archived), which is
    what the task named as the base.
  run: "none"
  run_reason: >-
    cabin-play carries no CI, enumerated rather than assumed: `git ls-tree -r
    --name-only origin/main | grep -c '^\.github/'` -> 0, the same at 6caf11ad -> 0,
    there is no .github directory in the tree at all, and `gh run list -R
    pagosacabin/cabin-play --limit 5` -> no runs, ever. Every check below was run by
    hand against this tree and its logs are committed under ../files/0372/.
  files:
    - pocket-conquest-page/index.html
    - pocket-conquest-page/art/tile-plains.webp
    - pocket-conquest-page/art/tile-hills.webp
    - pocket-conquest-page/art/tile-town.webp
    - pocket-conquest-page/art/tile-camp.webp
    - pocket-conquest-page/art/tile-treasure.webp
    - pocket-conquest-page/art/tile-fog.webp
    - pocket-conquest-page/art/tile-capital-nord.webp
    - pocket-conquest-page/art/tile-capital-ember.webp
    - pocket-conquest-page/art/board-backdrop.webp
    - pocket-conquest-page/tests/proof_0372_page.py
    - pocket-conquest-page/tests/perf_0372_frames.py
    - pocket-conquest-page/run_regressions_0372.sh
    - pocket-conquest-page/tests/proof_0367_drama.py
  commits: "e54e40a art set; e9ffb96 A-F in index.html; 12ba84b tests; 6caf11ad Nova finding fixed"
  diffstat: >-
    index.html 507 changed lines (+411/-96, base64 art excluded from the count);
    nine art files; three new test/tooling files; drama 4g 57 lines
  tests:
    total_pass: 249
    total_fail: 0
    detail: "engine 34, undo 47, validation 24, drama 72, board 50, page-0372 22"
  perf:
    cpu_throttle: 4
    base_0371_one_x_sync_ms: 13.6
    new_0372_one_x_sync_ms: 4.6
    base_0371_two_five_x_sync_ms: 12.4
    new_0372_two_five_x_sync_ms: 3.7
    base_0371_two_five_x_paint_ms: 58.0
    new_0372_two_five_x_paint_ms: 48.4
    base_0371_one_x_paint_ms: 52.6
    new_0372_one_x_paint_ms: 48.2
    note: >-
      tap-handler sync work and tap-to-frame, 12 taps per run, median of 5 runs,
      390x844 phone class, CPU throttled 4x. Raw JSON in ../files/0372/perf-base.jsonl
      and ../files/0372/perf-new.jsonl.
  screenshots:
    - ../files/0372/A-raster-under-effect.png
    - ../files/0372/A-ready-above-badge-25x.png
    - ../files/0372/B-zoom25-legend.png
    - ../files/0372/D-units-1x.png
    - ../files/0372/D-units-25x.png
    - ../files/0372/D-units-flat-1x.png
    - ../files/0372/E-treasure-1x.png
    - ../files/0372/F-art-sampler-drama.png
    - ../files/0372/F-art-sampler-flat.png
  evidence:
    - ../files/0372/suite-engine.log
    - ../files/0372/suite-undo.log
    - ../files/0372/suite-validation.log
    - ../files/0372/suite-drama.log
    - ../files/0372/suite-board.log
    - ../files/0372/suite-0372.log
    - ../files/0372/perf-base.jsonl
    - ../files/0372/perf-new.jsonl
  deploy:
    preview_url: "https://nordtronics.io/pocket-conquest-preview/index.html"
    preview_md5: "df6523e37ee3b515714aeda9cf43c2ed"
    preview_bytes: 3373815
    preview_on_disk_md5: "df6523e37ee3b515714aeda9cf43c2ed"
    branch_artifact_md5: "df6523e37ee3b515714aeda9cf43c2ed"
    served_md5: "df6523e37ee3b515714aeda9cf43c2ed"
    backouts_kept: 12
    live_08_md5: "f39b193b423408d7c1c7218d82d5f3cc"
    live_08_unchanged: true
  review: "Nova (Copilot t17): one pass at 12ba84b found one MINOR (dead __pos guard), fixed at 6caf11ad; follow-up pass: resolved, no remaining findings, Verdict: SHIP"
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
  rates_used: "$0.15/M input miss, $0.003/M input hit, $0.60/M output (off-peak DeepSeek flash as published 2026-09-25)"
  cost_usd: unknown
  cost_note: "This harness does not expose per-call usage objects to the worker; reported as unknown rather than estimated."
notes: |
  STAGED. Branch hermes/0372-playtest-fix-round-2 at 6caf11ad (base 0f5b46e = 0371's
  tip). Presentation only: no rule, no balance constant, no bot path, no state shape
  changed. Six suites green (249 checks), the new page proof green (22 checks), the
  before/after frame numbers measured on the same viewport with the CPU throttled 4x,
  preview serving the branch's bytes, live 0.8 untouched, Nova's verdict below.
---

# 0372 — Pocket Conquest: playtest fix round 2 — staged

Six parts, presentation only. Branch `hermes/0372-playtest-fix-round-2` at
`6caf11ad` off `0f5b46e` (0371's tip — staged, so the stack tip as the task named
it). Preview is serving this build; the file at the branch tip, the file on the
host and the file the domain serves are one md5.

## What changed, part by part

**A — ready markers on top.** The markers used to be a child of each tile, so any
badge, effect or later sibling painted over them. They now live in their own layer
inside the *untransformed* board viewport, after the zoom/3D wrapper, z-index 9
against the effects layer's 6, `pointer-events: none`.

Two things this cost, both found by measuring rather than reasoning:

- Putting the layer inside the 3D wrapper (the obvious place) **does not work**:
  that wrapper is a `preserve-3d` context, where paint order follows each child's
  z-position, so a sibling's z-index does not lift it above the tiles. The first
  version painted the dot *under* the tile art, and the z-index assertion passed
  while doing it. The proof now checks the raster — the dot's own centre pixels,
  with an effect wash drawn over the same tile — because z-index is not evidence
  here. It also moved the layer out of the scale, so the dot is a constant 11 px at
  1× and 2.5× instead of shrinking to ~6 px in the diamond.
- Reading layout on the tap path is a forced synchronous reflow. The first version
  measured tile offsets on every render and cost **~50 ms per tap at 4× CPU
  throttle** — worse than the bug it was fixing. Positions are now measured only
  for the ready tiles, only when the ready set, the layout or the zoom/pan moved,
  and the viewport width comes from a resize-maintained counter rather than
  `window.innerWidth` (which is itself a reflow after the board's DOM writes).

**B — the board clips to its frame.** A new untransformed `.board-viewport` wraps
the zoom wrapper; while zoomed it is `overflow: hidden` with a rounded corner. The
wrapper itself is transformed, so its own overflow would scale with the board and
clip nothing. Clipping only while zoomed keeps the tiles' depth shadows spilling
past the plate at 1× exactly as before. Measured at 2.5×: the scaled board is
467 px tall in a 346 px viewport, and **0** tiles overlap the legend.

**C — incremental rendering.** `render()` rebuilt every panel and all 49 tile
buttons on every tap, including the tech bar and its listeners. Now:

- every panel keeps the last string it rendered and writes DOM only when that
  string changed (`setCachedHtml`);
- the board keeps one button per tile, created once with its click listener, and
  updates only the tiles whose class/innerHTML/aria actually changed; stale nodes
  from a previous shape are removed;
- the fog veil is written **in the same `innerHTML` write that reveals the tile**
  and then fades out, so no frame exists in which a newly revealed tile stands
  naked against finished neighbours, and the veil is removed after the fade.

A tap now writes ~7 nodes instead of ~65 and does not touch the tech bar
(`C1`, `C2` in the proof).

**D — stacks read as units.** Every stack chit carries a rank of three figures and
its count on the same plate; same markup for both courts. Chit minimum width 16 px
at 1×, so neighbouring chits never touch.

**E — treasure announces itself.** One captioned chest on a gilt ring, distinct
from the town roof and the camp tent; the kind is carried by the tint (gold /
green / blue / violet). Revealed-only: a fogged tile renders no marker at all, and
a *mapped* (Cartography, unscouted) tile keeps the ring but loses the glow and the
caption, so a mapped tile never advertises a live treasure.

**F — the approved art set.** All nine pieces Stephen approved on 2026-12-08 are
inlined as webp in the same form the build already used. Capitals now carry their
own side-specific painting instead of the town art under a colour wash. Art only:
the scrims are the previous gradient values, so contrast and layout do not move.

This discharges **0367 Part E** — 0367 can close on this deploy.

## Frame-time numbers (the long pole)

Tap cost at 390×844 phone class, CPU throttled **4×**, 12 taps per run, median of
5 runs, same state and same tap sequence on both builds:

| | 1× sync work | 1× tap→frame | 2.5× sync work | 2.5× tap→frame |
|---|---|---|---|---|
| base 0371 (`0f5b46e`) | 13.6 ms | 52.6 ms | 12.4 ms | 58.0 ms |
| **0372 (`6caf11ad`)** | **4.6 ms** | 48.2 ms | **3.7 ms** | **48.4 ms** |

In plain words: the work a tap does on the main thread is **about a third of what
it was** at 1× and **under a third** at 2.5×, and the frame that carries the new
pixels arrives ~8–17% sooner. The tap→frame figure is bounded below by two vsyncs,
which is why it moves less than the sync number. Raw JSON: `../files/0372/perf-base.jsonl`,
`../files/0372/perf-new.jsonl`. Unthrottled, a tap's render is 0.4–0.7 ms.

## Evidence

Suites, all green against this tree (base page = 0371 at `0f5b46e`):

```
engine 34, undo 47, validation 24, drama 72, board 50, page-0372 22  = 249 PASS / 0 FAIL
```

- `suite-0372.log` — the new page proof: A1–A4b (layer structure, the raster dot),
  B1–B3 (clip, no overlap with the legend, hit-testing still works when clipped),
  C1–C5 (changed-node count, tech bar untouched, same-frame veil, veil removal,
  render budget), D1 (counts 1/3/12 each with a figure), E1–E2 (chest marker,
  fog-safe), F1–F2 (nine pieces embedded, and each painted by the tile kind that
  owns it), G (no horizontal overflow at 320/360/390 px), Z1 (no page errors).
- `suite-engine.log`, `suite-undo.log`, `suite-validation.log`, `suite-board.log`,
  `suite-drama.log` — the standing suites, unchanged.
- Screenshots: `A-raster-under-effect.png` (the dot's pixels with a wash over its
  tile), `A-ready-above-badge-25x.png`, `B-zoom25-legend.png`, `D-units-1x.png`,
  `D-units-25x.png`, `D-units-flat-1x.png`, `E-treasure-1x.png`,
  `F-art-sampler-drama.png`, `F-art-sampler-flat.png` (all nine pieces in play,
  both presentations).

One existing test had to move: `proof_0367_drama.py` 4g asserted the drama-off
board was **byte-identical** to the 0364 build. Parts D/E/F change the tile body on
purpose, so that can no longer hold. It now asserts the presentation contract
directly — 49 tiles, the same semantic classes on the canonical state, no effect,
no sheen, no wrapper transform, no inbox markers — rather than deleting the check.
That is the only test-criterion change in the task.

## Deploy

- preview `https://nordtronics.io/pocket-conquest-preview/index.html` → HTTP 200,
  **3,373,815 B**, md5 **df6523e37ee3b515714aeda9cf43c2ed**
- that md5 equals the blob at the branch tip (`git show 6caf11ad:pocket-conquest-page/index.html`)
  and the file on the host (`deploy@89.117.21.105:/var/www/nordtronics/pocket-conquest-preview/index.html`)
- 12 back-outs kept beside it; the pre-0372 build was saved as `index.html.bak-0371`
  (md5 `dc3b664f045a0da35b0da7f6c02b1e5c`)
- single-file size before/after: **2,685,737 → 3,373,815 B** (+688,078, +25.6%),
  all of it the nine inlined webp pieces; live 0.8 `https://nordtronics.io/pocket-conquest/`
  unchanged at `f39b193b423408d7c1c7218d82d5f3cc`

## Review

Nova (Copilot, t17), one pass at `12ba84b` plus a follow-up at `6caf11ad`:

> 1. MINOR — `index.html:5315`: `layer.__pos` is never assigned, so `stale` is
> always true. Each render schedules marker remeasurement and rewrites positions
> even when neither the ready set nor geometry changed, defeating the
> incremental-rendering cache. — **fixed at 6caf11ad**

Follow-up: *"Finding resolved; no remaining findings. Verdict: SHIP"*. All six
suites and the page proof were re-run after the fix, and the preview was re-deployed
to the new bytes.

## Scope

Presentation only. No rule, no balance constant, no bot path, no state shape, no
save/undo format changed; `no rules, balance or bot-behavior change` holds. The one
semantic addition is a *marker* on a mapped-but-unscouted treasure tile, and it is
deliberately weaker than a revealed one (ring, no glow, no caption) — no new state,
no new information.

## What to feel for in the playtest

Tap responsiveness at full zoom first — that is the part that should feel different
immediately. Then: can you tell at a glance which of your stacks are still to move
at 1× *and* at 2.5×, and does a treasure announce itself without a tap. The unit
figures are drawn at 9 px in the diamond; if they read as noise at 1× on your
phone, say so — that is a one-line size change, not a redesign.

---

## Task (for the record)

# 0372 — Pocket Conquest: playtest fix round 2

Stephen playtested the 0369 build (8×8, board zoom) and reported: ready markers
covered by other elements; at zoom the board paints over the legend; every tap
re-renders the whole page with a visible fog beat; a stack at zoom reads as a bare
blue circle; treasure isn't identifiable without clicking. Part F (the approved
0367 art set) was added the same day and discharges 0367 Part E.

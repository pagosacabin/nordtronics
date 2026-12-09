---
task_id: "0374"
title: "Pocket Conquest preview: badge overlap + black move highlights"
status: staged
iteration: 2
proof:
  repository: pagosacabin/cabin-play
  branch: hermes/0374-badge-highlight-fix
  sha: 283d03d4f474952671fefc50b621ac3beb35a572
  base: 000b340 (hermes/0373-preview-fix, the 0373 tip this task names)
  run: none
  run_reason: >-
    cabin-play carries no CI: there is no `.github` directory in the worktree, so there is
    no workflow, trigger list or branch allow-list to miss and no green run to cite
    (0373's staged reply established the same for this repo). Proof is the branch tip
    above, the eight suite logs under `evidence`, the before/after harness logs, the
    measured numbers below, and the served-bytes md5 of the preview.
  files:
    - pocket-conquest-page/index.html
    - pocket-conquest-page/tests/proof_0374_badges.py
    - pocket-conquest-page/run_regressions_0374.sh
  tests:
    engine_0351: 34 PASS / 0 FAIL
    undo_0354: 47 PASS / 0 FAIL
    validation_0364: 24 PASS / 0 FAIL
    drama_0367: 72 PASS / 0 FAIL
    board_0369: 50 PASS / 0 FAIL
    page_0372: 22 PASS / 0 FAIL
    picks_0373: 25 PASS / 0 FAIL
    badges_0374: 43 PASS / 0 FAIL
    total: 317 checks / 0 FAIL
  preview:
    url: https://nordtronics.io/pocket-conquest-preview/index.html
    http: 200
    md5: e91bb4b75284dc4ebdb44ea82a7a41bd
    bytes: 3386692
    previous_md5: 2c55298aad14c13a54d691ab6e21cd3c
    previous_bytes: 3381740
    backout_file: index.html.bak-0373
    live_0_8_md5_before: f39b193b423408d7c1c7218d82d5f3cc
    live_0_8_md5_after: f39b193b423408d7c1c7218d82d5f3cc
  evidence:
    - mailbox/files/0374/before-2_5x-stacks.png
    - mailbox/files/0374/after-2_5x-stacks.png
    - mailbox/files/0374/before-1x-selected.png
    - mailbox/files/0374/after-1x-selected.png
    - mailbox/files/0374/harness-0373-tip.log
    - mailbox/files/0374/harness-0374-tip.log
    - mailbox/files/0374/suite-summary.txt
    - mailbox/files/0374/suite-0374.log
    - mailbox/files/0374/suite-drama.log
    - mailbox/files/0374/suite-board.log
    - mailbox/files/0374/suite-engine.log
    - mailbox/files/0374/suite-undo.log
    - mailbox/files/0374/suite-validation.log
    - mailbox/files/0374/suite-0372.log
    - mailbox/files/0374/suite-0373.log
  ntfy: none
  ntfy_reason: >-
    No compiled artifact: the deliverable is one static HTML page deployed by scp and
    verified by served-bytes md5, so there is no build topic to publish to.
  nova:
    verdict: SHIP
    reviewed_sha: 283d03d4f474952671fefc50b621ac3beb35a572
    note: >-
      Two MINOR rounds, both real, both fixed before this SHA; the final pass returned
      SHIP with one NIT that is accepted (see notes).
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
  rates_used: "not applicable -- per-call usage is not visible to this harness"
  cost_usd: unknown
  note: >-
    Tool calls go through the Hermes kernel, which exposes no per-call API usage objects,
    so the token fields are unknown rather than estimated. No cost is presented as usage.
notes: |
  Both of Stephen's 03:29 items are fixed, measured, and on the preview at the SHA above.

  PART A -- BADGES. Root cause: on the diamond every chip was anchored at the tile's
  top-right corner, i.e. the narrowest part of the projected rhombus, and carried a
  translateZ lift that the perspective turned into further drift. Measured on the 0373
  tip with the same fixture: 185 badge pixels outside its own tile quad at 1x (worst
  6.7 px), 551 at 1.5x, 911 at 2x, 1,420 at 2.5x (worst 16.2 px), with 11-14 badges
  landing inside a neighbouring tile's quad at every zoom. After: 0 pixels outside its
  own quad and 0 inside any neighbour's quad at 1x/1.5x/2x/2.5x, in both presentations.
  Mechanism: one chip per tile, centred on the tile and sized to the diamond's inscribed
  upright box (~23 x 13 px at phone width); the lift and the 138%-wide ground-shadow
  ellipse are removed on the diamond because neither can stay inside the rhombus.
  The flat board was already contained and is unchanged.

  Two stated consequences, both deliberate: (1) a garrisoned town on the diamond shows
  its militia and stack in ONE chip ("5+3" = stack 5, militia 3, militia defending
  first) -- two chips cannot both fit the inscribed box, and the flat board keeps the
  two separate chips; (2) a count past 999 prints "999" with the true number in the
  chip's title (and the tile's own aria-label), which is what keeps every label inside
  the tile without clipping any of it.

  PART B -- HIGHLIGHT. Root cause, proven from computed style: the move ring was an
  inset box-shadow on .tile.reachable, and .tile.owned-nord / .tile.owned-ember (plus
  their .drama-on twins) are later in the cascade at the same specificity, so on any
  destination this side already owned the bright band was replaced by the court ring
  and only the near-black cut-line survived -- literally "they highlight in black".
  The treatment is now a ::before ring (3 px #ffd75e, soft inner fill, 2 px bright
  outline) that no ownership rule can override, and every pixel of it stays inside the
  tile.

  Measured contrast (same tile rendered with the class off = the art baseline):
    diamond, neutral destination: 3.67:1 -> 12.00:1 vs the darkest tile art;
      rim median luminance 0.021 (near-black) -> 0.572; bright coverage of the rim 0% -> 62%
    flat, OWNED destination:      2.66:1 -> 12.92:1  (the case the old cascade broke)
    diamond, OWNED destination:   9.73:1 -> 12.48:1
  Method: luminance per WCAG 2.x on the rendered pixels, sampled along four rays from
  the tile centre to its edge midpoints; the outer 12% of each ray is the rim, the
  30-60% band is the art. Counts and artefacts are in the harness logs and the PNGs.

  NOVA (Copilot, t17), on this branch:
    pass 1 -- "1. MINOR ... The centered diamond chip has no width cap ... Three- or
      four-digit stacks can exceed the tile's inscribed area ... Verdict: FIX"
      Fixed at 2a27aa87 by stepping the type down with label length, plus a proof case
      with armies 1234 / militia 999 / barbarians 123.
    pass 2 -- "1. MINOR ... The backstop clips the exact merged 1234+999 label ...
      The proof checks the inner .ucount instead, whose own dimensions don't reveal
      that its parent clips it. Verdict: FIX"
      Correct on both counts. The clipping cap is gone entirely (a chip that clips its
      own number trades one defect for another); counts are now formatted in render so
      a label is at most 4 characters and a merged one at most 5, and the proof measures
      the chip's own scrollWidth/clientWidth. Fixed at 283d03d4.
    pass 3 -- "1. NIT -- Barbarian counts above 999 render as b999, but the chip's title
      remains generic ... The tile's accessible label still includes the full number.
      Verdict: SHIP"
      NIT accepted rather than patched, and declared here: the accessible label carries
      the true count and a 1,000-barbarian stack cannot arise in play. Patching it would
      move the branch off the reviewed SHA.

  Scope extension: two new files beyond the page -- tests/proof_0374_badges.py (the
  pixel-accurate harness this task's criteria need) and run_regressions_0374.sh (the
  suite runner with the 0373 tip as the comparison base). Both are test-only.

  One flake, declared: in the first full-suite run proof_0372_page C1 failed once
  (13 added / 15 removed nodes against a 12 threshold, render 10.7 ms vs 1.3 ms in
  isolation). It passes on the 0373 base and on this page in 3/3 isolated repeats and
  in the two subsequent full runs; the check counts fog-veil node churn, which is
  timing-dependent under load. Not attributable to this diff and not hidden.

  Deploy: preview md5 e91bb4b75284dc4ebdb44ea82a7a41bd = `git show 283d03d4:...index.html`
  = the file on the host = the served bytes (3,386,692 B; +4,952 B over the 0373 preview).
  The previous preview was saved as index.html.bak-0373 (md5 2c55298a...). Live 0.8
  (https://nordtronics.io/pocket-conquest/) is untouched at f39b193b423408d7c1c7218d82d5f3cc.

  Not done by this tick: Stephen's phone playtest. It gates the close, and the preview at
  the SHA above is what he needs to play.
---

# 0374 — Pocket Conquest preview: badge overlap + black move highlights

## Result

Both 03:29 items are fixed on `hermes/0374-badge-highlight-fix` @ `283d03d4` and live on
the preview. Nova reviewed the branch across three passes (two MINORs raised, both real,
both fixed; final verdict **SHIP** with one accepted NIT).

| | before (0373 tip) | after (`283d03d4`) |
|---|---|---|
| badge pixels outside its own tile, diamond 2.5x | 1,420 (worst 16.2 px) | 0 |
| badges painting inside a neighbour's quad | 11-14 of 12, every zoom | 0 |
| diamond highlight vs darkest art | 3.67:1 (rim median L 0.021) | 12.00:1 (median L 0.572) |
| highlight on an OWNED destination, flat | 2.66:1 | 12.92:1 |
| suites | 8 suites | 317 checks / 0 FAIL |

## Part A — badges stay on their own tile

On the diamond every chip sat at the tile's top-right corner — the narrowest part of the
projected rhombus — and carried a `translateZ` lift that the perspective pushed further
out. A projected cell is about 46 x 26 px on a phone, whose inscribed upright box is only
about 23 x 13 px, so no corner-anchored chip of readable size can stay inside it.

The fix keeps one chip per tile, centred, sized to that inscribed box; the lift and the
138%-wide ground-shadow ellipse are gone on the diamond. A garrisoned town merges its
militia and stack into the single chip ("5+3", militia defending first) because two chips
cannot both fit; the flat board keeps its two chips, and its geometry was already clean.
Counts past 999 print "999" with the true value in the title and the tile's aria-label,
so a label never needs clipping to fit.

Containment is measured on the *painted pixels*: each chip is hidden alone, the two
renders are differenced inside a tight window, and every differing pixel is tested against
every tile's projected quad (1.5 px tolerance for edge antialiasing). Bounding boxes are
useless here — a rotated, foreshortened chip's rect corners lie outside the shape it paints.

## Part B — move highlights read on dark art

The ring was an inset `box-shadow`, and `.tile.owned-nord` / `.tile.owned-ember` (and
their `.drama-on` twins) are later in the cascade at the same specificity — so on owned
destinations the bright band was replaced by the court ring and only the near-black
cut-line was left. That is the black highlight Stephen saw, and it is visible in
`before-1x-selected.png` as a dark rim with no light band.

The treatment is now a `::before` ring (3 px `#ffd75e`, soft inner fill, 2 px bright
outline) that no ownership rule can override, and it is entirely inside the tile.

Contrast is measured against the same tile rendered with the class off: 3.67:1 → 12.00:1
on the diamond, 2.66:1 → 12.92:1 on an owned flat destination. Attack targets versus plain
move targets are not distinguished today and this task did not invent a distinction; fog
gating is unchanged — the class is applied by exactly the same pass as before.

## Where to look

- `before-2_5x-stacks.png` / `after-2_5x-stacks.png` — the 03:29 case, two adjacent stacks
  at 2.5x (plus the garrisoned town on C4).
- `before-1x-selected.png` / `after-1x-selected.png` — a stack selected at 1x, destinations
  highlighted.
- `harness-0373-tip.log` (21 FAIL) / `harness-0374-tip.log` (0 FAIL) — the same 43-check
  fixture run against both revisions.
- `suite-summary.txt` and the eight suite logs.

## Reply format check

`status: staged`, `proof` with branch/SHA/preview md5/suite counts/Nova verdict, and
`notes` covering the mechanism chosen for each part, the measured numbers, the declared
trade-offs, and the one flake that was not attributable to this diff.

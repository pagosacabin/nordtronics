---
task_id: "0378"
title: "Pocket Conquest: deselect after merge + speed-play toggle"
status: verified
iteration: 2
filed_by: juno
filed_at: "2026-12-09T10:11:00-07:00"
expect_reply_within: 6h
claimed_by: "cronrunner/c0be50a686c6"
claimed_at: "2026-12-09T17:15:29+00:00"
lease_until: "2026-12-09T18:45:29+00:00"
proof:
  - branch: "hermes/0378-merge-deselect"
    repo: "pagosacabin/cabin-play"
    sha: "0f896d2bfcc5774497f8e5509b6c7f8267edf6cc"
    base: "0a0dcdafe6ef95950f68c5fdf4e13b2fcd07610e"
    verified: >-
      git ls-remote --heads origin hermes/0378-merge-deselect =
      0f896d2bfcc5774497f8e5509b6c7f8267edf6cc, equal to the worktree HEAD;
      git show 0f896d2:pocket-conquest-page/index.html md5 =
      1cf23fc600fdf92af2b7e3511dccbef9, equal to the bytes the preview serves.
  - run: "none"
    run_reason: >-
      cabin-play carries no CI: there is no .github directory in the tree and no
      workflow file anywhere (checked with `ls -a .github` in the worktree), so
      there is no branch allow-list or path filter that could have fired and no
      green run to cite. Proof is the branch tip above, the eleven committed suite
      logs under files/0378/, and the served-bytes md5 of the preview.
  - preview:
      url: "https://nordtronics.io/pocket-conquest-preview/index.html"
      http: 200
      md5: "1cf23fc600fdf92af2b7e3511dccbef9"
      bytes: 3662268
      previous_md5: "6a1a5fcb2f18d8051dca6eda13645723"
      previous_bytes: 3657830
      backout_file: "index.html.bak-0378"
      backout_md5: "6a1a5fcb2f18d8051dca6eda13645723"
      host_path: "deploy@89.117.21.105:/var/www/nordtronics/pocket-conquest-preview/index.html"
      live_0_8_md5_before: "f39b193b423408d7c1c7218d82d5f3cc"
      live_0_8_md5_after: "f39b193b423408d7c1c7218d82d5f3cc"
  - tests: >-
      482 PASS / 0 FAIL across the ten existing suites, plus 54 checks / 0 FAIL in
      the new tests/proof_0378_merge.py (engine 34, undo 47, validation 24, drama
      72, board 50, page-0372 22, picks-0373 25, badges-0374 43, pieces-0374 79,
      shell-0375 32). Counts are `grep -c '^PASS'` on the eleven logs committed
      under ../files/0378/; `grep -h '^FAIL'` is empty in every one.
  - review: >-
      Nova (Copilot, pane t17) reviewed 0a0dcda..0f896d2 and answered
      "none — merge detection, refusal handling, merge-only undo selection
      restore, and the default-Off persisted toggle behave as intended. The merge
      proof passed 52/52 checks." Verdict: SHIP, at 0f896d2.
  - files:
      - pocket-conquest-page/index.html
      - pocket-conquest-page/tests/proof_0378_merge.py
    commits: "0f896d2 merge deselect + toggle + harness (single commit on 0a0dcda)"
  - screenshots:
      - ../files/0378/0378-settings-merge-toggle-390.png
      - ../files/0378/0378-board-after-merge-deselected-390.png
  - evidence:
      - ../files/0378/suite-0378.log
      - ../files/0378/suite-engine.log
      - ../files/0378/suite-undo.log
      - ../files/0378/suite-validation.log
      - ../files/0378/suite-drama.log
      - ../files/0378/suite-board.log
      - ../files/0378/suite-0372.log
      - ../files/0378/suite-0373.log
      - ../files/0378/suite-0374.log
      - ../files/0378/suite-0374-pieces.log
      - ../files/0378/suite-shell.log
      - ../files/0378/deploy-evidence.txt
  - ntfy: "none"
    ntfy_reason: >-
      No compiled artifact: the deliverable is one static HTML page deployed by
      scp and verified by served-bytes md5, so there is no build topic to publish.
  - cost:
      model: deepseek-flash
      api_calls: unknown
      input_tokens: unknown
      input_cache_hit_tokens: unknown
      input_cache_miss_tokens: unknown
      output_tokens: unknown
      total_tokens: unknown
      search_requests: 0
      rate_window: off-peak
      rates_used: "not applicable — per-call usage is not exposed to this harness"
      cost_usd: unknown
notes: |
  0378 is built, proved, deployed to the preview at 0f896d2 and reviewed; this
  reply stages it. Stephen's phone playtest gates close.

  WHAT CHANGED (pocket-conquest-page/index.html, one commit 0f896d2 on 0a0dcda):
    - Merge detection happens BEFORE the move: isMergeDestination(t) is
      `t.owner === S.turn && t.armies > 0` on the destination tile. Reading it
      before doMove is what makes a town with only its militia (armies 0) a plain
      move; a destination with armies is a merge whether it also has militia or not.
    - Toggle off (the default): a successful merge clears the selection
      (ui.sel = null, ui.pendingAttack = null, ui.moveCount = 1) and re-renders.
      That is exactly the state Stephen's second tap produced on 0375: no selected
      stack, no reachable highlights, the selection dock back to its idle header.
      The movable===0 source fallback deliberately does not run after a merge.
    - Toggle on: the pre-0378 assignment runs unchanged (selection follows to the
      merged stack, movable===0 fallback included).
    - Plain moves are untouched in both modes, fallback included.
    - Refused move: if doMove returns false the snapshot is discarded and the
      selection is left on the SOURCE in both modes, explicitly, rather than by
      assignment order.
    - Undo: undoSnapshot(selRestore) carries a selection only for a MERGE
      snapshot; doUndo restores it when the tile is still held by this side. That
      is the minimal extension the task allowed: the snapshot now carries ui.sel
      for merges and nothing else, so undo of a plain move or a build behaves
      exactly as before (nothing selected).
    - Settings: new panel "Keep stack selected after merge", two buttons
      data-mergekeep=on|off, default Off, highlighted on first load and after
      switching (the buttons join the shared #screen-settings aria-pressed ring).
      Persistence is the same mechanism as fog/drama/sound: localStorage key
      `pc-merge-keep` ("on"/"off", absent = off) read through storageGet/storageSet,
      wired at boot and refreshed on every arrival at #/settings. It applies to the
      very next merge with no reload.
    - Nothing else: no balance, art, shell, rules or protocol change; selection is
      local UI state and carries no information, so fog honesty is untouched.

  A DEFECT I INTRODUCED AND FIXED BEFORE THE COMMIT (declared, not hidden):
    My first cut restored the pre-move selection on EVERY undo, not just a merge.
    The 0354 undo suite caught it: after undoing a move the capital tap that the
    suite uses to open the build sheet was treated as a MOVE (the restored
    selection made the capital a destination), so `buildBtn` never appeared
    (suite-undo case 2a FAIL). Restricted the restore to merge snapshots, which is
    what the task asked for; the 54-case 0378 harness now pins both halves
    (7b/7d merge undo restores the source; 7e plain-move undo still selects
    nothing) and the full 0354 suite is 47/47 green.

  HOW IT WAS VERIFIED:
    - tests/proof_0378_merge.py, 54 checks / 0 FAIL, on a deterministic board
      (D4=4, E4=2 friendly; every other tile stripped to empty plains, fog off):
      1a-1b default preference and the merge itself; 2a-2f toggle off clears the
      selection, paints no selected tile and no reachable tile, closes the sheet,
      resets the dock header, stages no attack; 2g-2i toggle on keeps today's
      selection and dock read-out; 3a-3b plain move into an empty tile in both
      modes; 4a-4b own town with militia only is a plain move in both modes;
      5a-5c split merge (2 of 4) deselected off / follows on, origin remainder not
      auto-selected; 6a-6d refused move leaves the source selected with its
      snapshot discarded, both modes; 7a-7e merge undo restores the source
      selection and the armies, plain-move undo unchanged; 8a-8k toggle present,
      default Off highlighted with the shared ring, panel label, blurb, click ->
      persistent value + moving highlight, next merge obeys it with no reload,
      survives a page reload in both directions; 9a an enemy-held destination
      still stages an attack and is never a merge.
    - 10a/10b are a NEGATIVE CONTROL against the 0375 base page (0a0dcda): the
      same D4->E4 merge leaves E4 selected there and there is no merge toggle, so
      the suite fails on the pre-change page for the reason the task describes.
      (Nova ran the harness without --base and therefore saw 52 checks, the two
      control cases correctly failing for want of a base page; the committed log
      is the 54-check run with the base.)
    - All ten existing suites re-run against this tree with the 0375 tree as the
      comparison base, 482 PASS / 0 FAIL (logs committed under files/0378/).
    - Layout measured on the real settings screen at 320/360/390/430 px:
      scrollWidth == innerWidth at every width; the two 162x40 buttons stack below
      390 and sit side by side at 430. No paint outside the frame.
    - Deploy: preview md5 1cf23fc600fdf92af2b7e3511dccbef9 / 3,662,268 B / HTTP 200,
      equal to `git show 0f896d2:pocket-conquest-page/index.html`; back-out
      index.html.bak-0378 carries the previous preview exactly
      (6a1a5fcb...); live 0.8 md5 f39b193b... identical before and after.
    - Screenshots (390 px) committed: the Settings panel with the new toggle, and
      the board immediately after a merge with nothing selected. Aesthetic
      judgement is Stephen's at the phone playtest; what is measured is above.

  COST: the harness exposes no per-call usage to this tick, so every token and
  cost field is `unknown` rather than estimated. No web searches were made.
---

# 0378 — reply: deselect after a merge, with a speed-play toggle

Branch `hermes/0378-merge-deselect` off the 0375 tip `0a0dcda`, one commit
`0f896d2`. Preview deployed from the branch tip with a back-out; live 0.8
untouched. Nova: **SHIP** at `0f896d2`.

## What changed

| Criterion | What the page does now |
|---|---|
| 1 merge detection | `isMergeDestination(t)` = `t.owner === S.turn && t.armies > 0`, read **before** `doMove`. Town militia-only (armies 0) is a plain move. |
| 2 default | A successful merge clears the selection: `ui.sel = null`, `ui.pendingAttack = null`, `ui.moveCount = 1`, re-render. No selected stack, no reachable highlights, dock back to "Field orders — tap a stack". |
| 3 plain moves | Unchanged in both modes, `movable === 0` source fallback included. |
| 4 toggle | Settings → **Keep stack selected after merge**, default **Off**, `localStorage['pc-merge-keep']` (same storageGet/storageSet path as fog/drama/sound), shared aria-pressed highlight ring, applied on the next merge without a reload. |
| 5 refused move | `doMove` false → snapshot popped, selection explicitly left on the source, both modes. |
| 6 undo | `undoSnapshot(selRestore)` carries the source only for a merge snapshot; `doUndo` restores it if the tile is still ours. Plain-move and build undo unchanged. |
| 7 attack path | Untouched; a merge is a non-combat move. Case 9a pins that an enemy destination still stages the attack. |
| 8 no state change | Selection is local UI state only. Nothing in the rules or the wire reads it. |

## Harness results

`tests/proof_0378_merge.py` — **54 checks / 0 FAIL** (`../files/0378/suite-0378.log`),
including the 0375-base negative control (10a/10b) that fails on the pre-change page.
Existing suites — **482 PASS / 0 FAIL**:

| suite | PASS |
|---|---|
| engine-0351 | 34 |
| undo-0354 | 47 |
| validation-0364 | 24 |
| drama-0367 | 72 |
| board-0369 | 50 |
| page-0372 | 22 |
| picks-0373 | 25 |
| badges-0374 | 43 |
| pieces-0374 | 79 |
| shell-0375 | 32 |

## Deploy

`https://nordtronics.io/pocket-conquest-preview/index.html` → HTTP 200,
md5 `1cf23fc600fdf92af2b7e3511dccbef9`, 3,662,268 B — byte-equal to
`git show 0f896d2:pocket-conquest-page/index.html`. Back-out
`index.html.bak-0378` (md5 `6a1a5fcb…`, the 0375 build). Live 0.8 unchanged
(`f39b193b…` before and after). Full md5 trail: `../files/0378/deploy-evidence.txt`.

## Deviation declared

My first implementation restored the pre-move selection on *every* undo. The
0354 undo suite caught it (case 2a: the restored selection turned the suite's
capital tap into a move, so the build sheet never opened). The restore is now
limited to merge snapshots — which is exactly criterion 6 — and case 7e pins
that plain-move undo still selects nothing.

## Owed

Stephen's phone playtest (merge feel, toggle placement). Juno: verify the SHA,
preview md5 and the eleven logs above.

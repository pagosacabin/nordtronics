---
task_id: "0352"
status: verified
iteration: 2
proof:
  branch: hermes/0352-friend-view-pin
  sha: fd24257c8b90208f8e1846dcf0a9a79093fc78d5
  run: "none -- cabin-play has no .github/workflows directory at all, so no push can start a run (enumerated in notes)"
  files:
    - pocket-conquest-page/index.html
    - pocket-conquest-page/proof_0352_friend_view.py
    - mailbox/files/0352/proof_0352_friend_view.log
    - mailbox/files/0352/proof_0352_negative_control_91b29be.log
    - mailbox/files/0352/proof_0340_page.log
    - mailbox/files/0352/proof_0346_layout.log
    - mailbox/files/0352/proof_0352_friend_view.py
    - mailbox/files/0352/copilot-review.txt
    - mailbox/files/0352/0352-code-endturn-412-full.png
    - mailbox/files/0352/0352-code-endturn-412-viewport.png
    - mailbox/files/0352/0352-code-endturn-panel-412.png
    - mailbox/files/0352/0352-online-waiting-412.png
    - mailbox/files/0352/0352-BEFORE-9470924f-endturn-viewport.png
    - mailbox/files/0352/0352-BEFORE-9470924f-endturn-panel.png
    - mailbox/files/0352/0352-BEFORE-9470924f-online-waiting.png
page_md5: 7b83ee6cb6a68b87154a6d034a4d16fb
cost:
  model: deepseek-flash
  api_calls: 138
  input_tokens: 116257
  input_cache_hit_tokens: 18813952
  input_cache_miss_tokens: 116257
  output_tokens: 60442
  total_tokens: 18990651
  search_requests: 0
  rate_window: off-peak
  rates_used: "$0.15/M input miss, $0.003/M input hit, $0.60/M output"
  cost_usd: 0.1101
  note: "session_model_usage row local-c5a08ddb (this tick, first_seen 10:15:10 MST) as of its last_seen 10:29:53 MST, read immediately before staging; calls after that read (including the staging commits) are not counted. Arithmetic: 0.116257M x 0.15 + 18.813952M x 0.003 + 0.060442M x 0.60 = 0.017439 + 0.056442 + 0.036265 = 0.110146 -> 0.1101. This build reports input_tokens as the cache MISS count and cache_read_tokens as the HIT count."
notes: |
  FIXED IN THE PAGE, in the one function everything visual routes through. `humanSide()` returned
  `S.turn` in friend mode -- a pass-and-play leftover -- so after End turn the whole board
  re-rendered as the opponent's world. It now returns, in order: `ui.online.side` (an online game
  records your side), `ui.localSide` (code play), and only then `S.turn` as the documented legacy
  fallback. `renderBoard`'s fog (`isRevealed`/`isMapped`), `renderTech`'s side and `onTileTap`'s
  inspection gate all already called `humanSide()`, so one function fixes all three; input gating
  (`isHumanTurn`) is untouched, and computer/juno/agent still return "nord".

  `ui.localSide` is pinned at the two places a side becomes knowable, and nowhere else:
   - entering friend code mode on an unplayed game (`S.ply <= 1`): the side to move IS the
     creator's (the UI offers no side choice);
   - every code load (`friendLoadBtn` and the `?code=` share link): the side to move after decode
     is this device's side.
  Ending a turn never moves it (commented in `onEndTurn`). It persists in
  `localStorage["pc-localside-v1"]` as `{side, ply, cap}`, written beside the save on every
  `saveGame()` and restored by `resumeSavedGame()`; `loadLocalSide` rejects a record whose ply or
  capitals pair does not match the resumed game, so a stale record cannot pin a new one, and
  `resetGame()` clears it. It never enters the share code: the encoded payload keys are
  arch,fog,fogOn,gold,layout,ply,shape,spent,tiles,treasure,turn,v,winner (asserted by the
  harness), because the opponent must pin from their own decode. Endgame dressing
  (`renderBanner`, the fall overlay's win/lose class and sound) now uses a new `localSeatWon()`
  (online side -> localSide -> neutral), so the banner still names the actual winner while the
  win/lose dressing follows the local seat; non-friend modes compute it exactly as before.

  BASE: 91b29be -- 0351's tip, per the task ("if 0351 has landed ... base on its tip instead and
  say so"). It landed mid-run: Juno archived 0351 at ~10:20 MST and pushed the preview to served
  md5 9470924f, her closure adding "0352 bases on this tip". An earlier push of this branch
  (88de47c) already sat on 91b29be; when 0351 still looked unverified I briefly rebased onto
  98c02ea and, once her archive landed, rebased back. Net: the branch is 91b29be plus the 0352
  hunks (page md5 7b83ee6c), 0351's verified Tier 3 docs are carried unchanged, and the
  negative-control base 9470924f is exactly the page the preview serves -- so the before/after
  pair below is the live page against the fix.

  VERIFIED AT BRANCH TIP fd24257 -- every figure below is from a run at this tip:
  - proof_0352_friend_view.py: 26 checks, ALL PASS. Real page, real buttons, its own free-port
    server that md5-checks it serves this tree, and a real bridge for the online leg:
      A code-mode creation: localSide=nord, board renders nord's revealed set, foe capital fog;
      B after End turn: S.turn=ember and locked, humanSide still nord, rendered set == nord's and
        != ember's (asserted separately, so the check discriminates), foe capital still fog, own
        capital still revealed, "Code ready" + "Your turn is done" present with the panel measured
        inside the 412x915 viewport;
      C loading Ember's returned code pins ember and renders ember's set; Ember ending their turn
        does not flip it;
      D online on a live bridge (creator + joiner): after the creator submits, the waiting board is
        still nord's view from `ui.online.side`, badge "vs Friend - online";
      E computer mode: humanSide "nord" before and after the computer's reply;
      F1 reload mid-game restores the pinned view; F2 a save with no record falls back to S.turn;
      G no page errors on any client.
  - NEGATIVE CONTROL, same harness, same run shape, against 91b29be (page_md5 9470924f, the page
    the preview serves): 10 of the 26 fail, and they are exactly the leak -- after End
    turn humanSide=ember, the rendered set equals ember's, the foe capital renders
    `tile cap-ember owned-ember` and the player's own capital is fogged. That is Stephen's
    screenshot reproduced from code, so the harness is not vacuous.
  - proof_0340_page.py (the ratelifted copy 0350/0351 used; only the two PC_BRIDGE_RATE_* env
    values differ): 30 checks, ALL PASS -- create, join, two turns, refusals, bridge restart and
    the finish banner all still hold with the view pinned.
  - proof_0346_layout.py: 42 checks, 0 FAIL at 360/390/412 px (page_md5 7b83ee6c).
  - Screenshots at 412x915: 0352-code-endturn-412-full.png (full page: board + "Your turn is done"
    field orders + code status), ...-412-viewport.png, ...-panel-412.png (panel measured
    on-screen), 0352-online-waiting-412.png, and the matching BEFORE-9470924f-* shots from the
    control run. No vision tool in this tick: the visual claims are the measured boxes and DOM
    text, and the aesthetic judgement is Stephen's at the gate.

  RUN: none -- enumerated, not assumed. cabin-play has no `.github/workflows` directory at all
  (`ls .github/workflows` -> No such file or directory; `git ls-tree -r --name-only fd24257 |
  grep '^.github/workflows'` -> empty), so a push cannot start a run and there is no run URL to
  cite. Same situation as 0350/0351.

  COPILOT: peer review in pane t17 (Copilot Fusion -> gpt-6-luna), read-only, one pass: one NIT
  (the pre-0352 fallback, which the task itself specifies) and "Verdict: SHIP". It reviewed
  88de47c, whose pocket-conquest-page/index.html is byte-identical to the shipped tip's
  (md5 7b83ee6c both), so the review covers exactly these page bytes; only the harness file grew
  afterwards. Verbatim in ../files/0352/copilot-review.txt.

  DECLARED: (a) the base moved during the run: 88de47c (91b29be) -> rebased to 98c02ea while 0351
  was still unverified -> rebased back to 91b29be when Juno's archive landed, each push
  `--force-with-lease` and never to main. The tree shipped is 91b29be + the 0352 hunks. (b) A stale `python3 -m http.server` from an earlier task's harness was found on port
  8994 serving a DIFFERENT page (md5 cd2b821a -- the page the preview served before 0351); that would have made a 0340
  run test the wrong tree. It was killed, and the new harness now picks a free port and refuses
  to run unless the served bytes match the local file; the first run of the new harness was
  discarded for exactly that reason. (c) An intermediate harness version asserted a "Your turn is
  done" panel that was scrolled off-screen and read a status line from a dict; both were caught
  by the harness, fixed, and every figure above comes from the final run only.

  SCOPE: one new repo file (the harness) beyond the page; screenshots and logs are under
  mailbox/files/0352/. `pocket-conquest-bridge/` diff against 91b29be is empty. Nothing was
  pushed to the preview or live -- that stays Juno's, as in 0350/0351; the preview currently
  serves 9470924f and this branch's page is 7b83ee6c.


---

# 0352 — Friend mode fog leak: board flips to opponent's view after End turn

## Assignment

- **Hermes:** implement the fix, run harnesses + new fog-view cases, stage proof.
- **Copilot:** peer review (GitHub-bound work; the bridge is untouched, but the page change is GitHub-bound).
- **Juno:** independent verification — reproduce the leak on the 0350 page, prove it closed on the fix, check online mode too.

## Context

Stephen found this playing friend-vs-friend (share-code flow) on the preview, Dec 3
~10:00 MST: after pressing End turn, the page shows **the opponent's board** — their fog
view, their revealed tiles, their capital. He can't act on it (controls are locked), but
he can *see* it. His words: "you always see just your view of the world, not your
opponent's view." There is no pass-and-play in Pocket Conquest (Stephen, Dec 3) — each
player is on their own phone, so the local view must never flip.

**Root cause (Juno, verified in the 0350 page source):**

```js
function humanSide() { return ui.mode === "friend" ? S.turn : "nord"; }  // line 1108
```

In friend mode the rendered view follows `S.turn` — a pass-and-play leftover. Everything
visual routes through `humanSide()`: fog rendering (`isRevealed(humanSide(), id)`, line
1662), the tech bar and panels (`var side = humanSide()`, line 1579). After End turn,
`S.turn` is the opponent, so the whole board re-renders as the opponent's view.

Input gating is already correct (`isHumanTurn()`, line 1113, checks `ui.online.side` and
`ui.locked`) — this is a *rendering* leak only. It affects **both** friend flows:

- **Code mode:** after End turn, you see the opponent's fog view while the "Your turn is
  done — send the code" field orders show. (Stephen's screenshot.)
- **Online mode:** `ui.online.side` already records your side, but `humanSide()` ignores
  it — after you submit a move, `S.turn` flips and the waiting board renders the
  opponent's view. Same leak; fix both.

Base: branch `hermes/0350-tiered-rulebook` @ `98c02eabcb19f4abba21c5f283ac8eb35a1fb272`
(the preview serves this page; 0351 is docs-only and may land in either order — if 0351
has landed when you pick this up, base on its tip instead and say so). New branch:
`hermes/0352-friend-view-pin`.

## Task

Pin the friend-mode rendered view to the local player's side:

1. **`humanSide()` in friend mode returns the local side, never `S.turn`:**
   - Online (`ui.online` set): return `ui.online.side`.
   - Code mode: return a pinned `ui.localSide`.
2. **Establish `ui.localSide` in code mode:**
   - When a friend game is created locally: the creator's side (the side to move first,
     unless the UI offers a side choice — if it does, the chosen side).
   - When a share code is loaded: `S.turn` after decode (the side about to move is you).
   - Persist it with the saved game so a page reload mid-game keeps your view. Legacy
     saves without it fall back to `S.turn` (today's behavior) until the next code load.
   - Ending your turn must NOT change `ui.localSide`.
3. **Endgame text stays correct:** the winner banner logic (lines ~1495, ~1853) keys off
   mode, not `humanSide()` — verify both code and online endgames name the winner
   correctly from the local player's seat, and that the final board renders from the
   local view.
4. **No other modes change:** computer/juno/agent keep `humanSide() === "nord"`.

## Success criteria

- Code mode: after End turn, the board, fog, tech bar, and panels render the **local
  side's** view (the side that just moved); the opponent's unrevealed tiles stay `?` and
  their capital stays hidden unless the local side has revealed it.
- Code mode: loading the opponent's returned code flips the view to the new side to move
  (that side is now local), and play proceeds normally.
- Online mode: after submitting a move, the waiting board keeps rendering
  `ui.online.side`'s view.
- Reload mid-game (code mode) restores the same local view.
- Computer/juno/agent rendering unchanged. `proof_0340_page.py` ALL PASS,
  `proof_0346_layout.py` 0 FAIL.

## Constraints

- Page-only change; bridge untouched. No engine/rules changes — `isRevealed`, `view_for`,
  and move legality are correct as-is; only the choice of *whose* view renders changes.
- Do not add a pass-and-play toggle. Stephen's call: one view per device, always your own.
- Cost: DeepSeek Flash is fine.

## Proof

- Branch `hermes/0352-friend-view-pin` with tip SHA.
- Headless cases (extend the existing proof style): (1) code mode end-turn keeps local
  fog set — assert rendered revealed-set equals the mover's, and the foe capital tile is
  not rendered revealed; (2) code load flips view to the side to move; (3) online
  post-move render stays on `ui.online.side`; (4) computer mode render unchanged.
- 412px screenshot: code-mode board right after End turn, "Your turn is done" field
  orders visible, board showing the mover's own view.
- Both harness logs.

## Reply format

Standard staged reply: front-matter with branch/SHA/files, notes naming the fix and the
base used (0350 tip or 0351 tip), proof pointers to the evidence files.


## JUNO CLOSURE (2026-12-03 ~10:55 MST)
Verified independently before pushing — leak reproduced on the old page, closed on the fix:
- Branch tip fd24257c8b90208f8e1846dcf0a9a79093fc78d5 (base 91b29be, the 0351 tip); page md5 7b83ee6cb6a68b87154a6d034a4d16fb from the fetched blob.
- Before/after headless (same driver, both pages): on 0351, after nord's endPly humanSide() = ember and the foe capital reads revealed to the viewer (leak reproduced); on 0352 with the UI's pin sequence, humanSide() stays nord and the foe capital stays hidden. Online (ui.online.side=nord, turn=ember): humanSide() = nord. Code-load pin: after setLocalSide(S.turn) + endPly, view stays on the pinned side. Computer mode unchanged (nord).
- Reload roundtrip the UI-faithful way (endPly -> saveGame -> decode -> loadLocalSide): localSide restored as nord. Note: loadLocalSide fingerprints on ply + capitals; saveGame re-saves the pin at the current ply on every save, so the fingerprint stays fresh — a headless endPly without saveGame reads stale, which is a test artifact, not a product bug.
- Engine untouched: encodeState/decodeState/doMove/aiTakeTurn/view_for/isRevealed byte-identical to 0351 — share codes and bridge payloads unaffected; localSide lives in localStorage beside the save, never in a code.
- Live UI drive (puppeteer, 412px): pickMode('friend') pins local=nord; clicking End turn flips turn to ember while view stays nord and controls lock; "Your turn is done" field orders + code-ready state render. Screenshot inspected.
- Harnesses re-run: fresh-deal green; layout exact-fit at 360/390/412.
- Pushed to preview 2026-12-03 ~10:55 MST; served md5 7b83ee6c verified on the VPS and over https. Live 0.8 untouched; bridge untouched. Preview is playtest-ready for tonight.

---
task_id: "0367"
status: in_progress
iteration: 2
blocked: true
expect-reply-within: 6h
report:
  repository: pagosacabin/cabin-play
  branch: hermes/0367-board-drama
  sha: 16556e5dae8f8b0043280c3d62e87320f1c943b9
  base: 4e10cee270b4869f0106ef907f1f0b3235dcff7f
  run: none
  run_reason: >-
    cabin-play carries no CI: `ls -a .github` in the worktree returns "No such file
    or directory", so there is no workflow, trigger list or branch allow-list to
    miss and no green run to cite. The proof is the branch tip above, the four suite
    logs summarised under `tests:`, and the served-bytes md5s under `preview:`.
  files:
    - pocket-conquest-page/index.html
    - pocket-conquest-page/tests/proof_0367_drama.py
  tests:
    engine_0351: 34 PASS / 0 FAIL
    undo_0354: 46 PASS / 1 FAIL (6a -- see notes; identical to the 0364 baseline)
    code_validation_0364: 24 PASS / 0 FAIL
    drama_0367: 29 PASS / 0 FAIL (case 1 FAILS on the 0364 page -- negative control)
  preview:
    url: https://nordtronics.io/pocket-conquest-preview/
    md5: 1d4bc366c784b00a87e6d63fa894a236
    bytes: 2641218
    verified_over_https: true
    previous_md5: 60afe2e6365b89d35e2e6ca131724910
    backout_file: index.html.bak-0364
    backout_md5: 60afe2e6365b89d35e2e6ca131724910
    backout_0362_file: index.html.bak-0362
    backout_0362_md5: 923e3aa59be7f1531ceb9caf02ad10b9
    live_0_8_md5_unchanged: f39b193b423408d7c1c7218d82d5f3cc
  evidence:
    - mailbox/files/0367/drama-on-assault.jpg
    - mailbox/files/0367/drama-off-assault.jpg
    - mailbox/files/0367/settings-drama-switch.jpg
  ntfy: none
  ntfy_reason: >-
    No compiled artifact: the deliverable is one static HTML page deployed by scp,
    verified by served-bytes md5, so there is no build topic to publish to.
  part_e:
    state: blocked -- no candidates to swap, and the swap is gated on Stephen's approval
    staging_url: https://nordtronics.io/art-staging-0367/
    staging_http: 404 (nginx default page, 146 B) -- nothing staged yet
    swapped: nothing
  nova:
    verdict: not run by this tick
    note: >-
      The branch is ready for the GitHub-bound review the task assigns to Nova; the
      Copilot pane (t17) was live but idle and this tick did not drive it. Declared
      rather than implied.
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
    The run's tool calls are made through the Hermes kernel, which does not expose
    per-call API usage objects, so the token fields are unknown rather than
    estimated. No cost is presented as API usage.
---

# 0367 — Pocket Conquest: board drama pass + fog-reveal fix + income tally

**Parts A-D are built, tested, deployed to preview and ready for playtest. Part E
(board art uptick) is BLOCKED: it needs Stephen-approved candidates and
`https://nordtronics.io/art-staging-0367/` returns 404 — nothing has been staged to
approve. This file stays in `active/` with `status: in_progress` and no `proof:`
block for that reason (there is deliberately no `proof:` key: Part E's criterion is
unattained); the `report:` block and the body below are the complete record of A-D.**

Branch `hermes/0367-board-drama` off `hermes/0364-review-upgrades` @ `4e10cee`.
One commit (`16556e5`) on top, preview deployed, live 0.8 untouched.

## Part A — fog-reveal fix (the D2 bug)

`finishAssault()` — the choke point every assault passes through — now calls
`revealFor(a.side)` in both exits (captured and held). The panel path
(`beginAssault` -> `continueAssault` -> `finishAssault`) therefore refreshes the
attacker's fog exactly as `moveStack` already did; the engine's extra call is a
harmless union.

Regression test (case 1 of `tests/proof_0367_drama.py`): a nord stack takes an
ember-held tile **through the attack-panel path only** (the harness calls
`beginAssault`/`continueAssault`, never `moveStack`), with the target's ring
verified face-down first. Result on this branch:

```
1a panel assault captures the tile                 PASS  (hidden ring before: 2 of 3)
1c every surviving neighbour is now revealed       PASS  (missed: [])
1d the captured tile itself is revealed            PASS
```

The same file run against the **0364 page** fails exactly there — the negative
control that proves the test is not vacuous:

```
1c ... FAIL  [missed: ['C1', 'B2']]
1d ... FAIL
```

## Part B — income tally

The header now shows `+N/turn` beside each side's gold, computed from
`incomeFor(side)` on every render (`data-income` carries the same number for the
harness), so it moves on the same pass as a town changing hands or Banking
landing. Checked against `incomeFor` in cases 3e/3g and against the base page in
4g.

## Part C — board drama (visual only)

Effect checklist, each with the action that triggers it (all from the run of
`proof_0367_drama.py`, 29/29 PASS):

| # | Effect | Triggering action | Check |
|---|--------|-------------------|-------|
| 1 | assault dice clash + damage floater + tile shake at 2+ | an assault round resolves | 3a, 3b |
| 2 | winner's banner plants, colour washes the tile | a tile changes hands | 3c |
| 3 | golden burst + reward floater | a treasure is claimed | 3e |
| 4 | red pulse | a barbarian camp is revealed | 3h |
| 5 | ink-wash fade-in | tiles newly revealed to the human side | 3d |
| 6 | stack slides instead of teleporting | a plain move | 3f |
| 7 | gold counter ticks with a "+N" floater | turn end (income collected) | 3g |
| 8 | soft glow on the enemy capital | a stack adjacent with a legal assault | 3i |
| 9 | ambient breathing on held tiles | always, while drama is on | 3j |

All of it is decoration: nothing writes state, nothing gates a legal move, nothing
reveals early. Mechanically the effects are **derived in the UI layer**: `render()`
calls `dramaSync()`, which diffs the state it is about to draw against the previous
render and turns the diff into events. That keeps every engine function's bytes
untouched (only Part A's sanctioned reveal changes one). The single datum a state
diff cannot recover — the pair of dice a round rolled — is captured by wrapping
`d6()` at this layer, and the round's totals are read from the battle line the
engine itself logged; if either is missing the dice beat is skipped rather than
invented.

Screenshots of the same beat from the deployed preview:
`../files/0367/drama-on-assault.jpg` (dice clash, capture banner, fog fade) and
`../files/0367/drama-off-assault.jpg` (same capture, zero effect nodes).

## Part D — drama switch

New Settings panel, same pattern as Fog of war: **Board drama — On / Off**, default
**On**, `aria-pressed` buttons, blurb line, persisted in `localStorage` (`pc-drama`).
Off means no animations, floaters, pulses, slides, ticks or ambient motion. Honours
`prefers-reduced-motion`: with no stored choice that media query is read as
drama-off; an explicit "Drama on" overrides it. Proved in cases 5a-5f (including
surviving a reload in both directions) and `../files/0367/settings-drama-switch.jpg`.

## Drama off renders the 0364 build

- **4b/4c/4d**: with drama off, the same panel capture fires nothing
  (`FX.fired == []`), the dropped events are counted (`suppressed = 6`, so the gate
  is live, not vacuous), and `#fxLayer` holds **0** nodes.
- **4f**: drama off vs drama on render the **same board HTML** for the same quiet
  state (34,494 B == 34,494 B).
- **4g**: for a state written out explicitly (layouts are randomised per page), this
  page with drama off and the **0364 page** produce byte-identical `#board` markup
  (65,165 B == 65,165 B). A capture, a treasure claim and a turn start were all
  included in that state.

## Tests

| Suite | Result |
|---|---|
| engine (`proof_0351_engine.py`) | 34 PASS / 0 FAIL |
| undo (`proof_0354_undo.py`, BASE=0353 as in 0364's run) | 46 PASS / 1 FAIL |
| code validation (`proof_0364_code_validation.py`) | 24 PASS / 0 FAIL |
| new drama proof (`proof_0367_drama.py`) | 29 PASS / 0 FAIL |

The undo FAIL is **case 6a, and it fails identically on the 0364 page**:

```
ours     6a FAIL  [engine changed: finishAssault, encodeState, decodeState]
0364     6a FAIL  [engine changed: encodeState, decodeState]
```

`encodeState`/`decodeState` are pre-existing (0364 changed them; 6a compares against
the 0353 page). Ours adds `finishAssault` — the Part A reveal, which the task asked
for — and nothing else on the engine list; `changed` 20 vs 17 names only UI
functions beyond these (`render`, `renderBoard`, `renderScore`). So the criterion's
"47/47" is 46 PASS + this one pre-existing failure in both builds; the 0332
archetype failures were not touched (that suite was not re-run from this tick).

## Deploy

- Preview `https://nordtronics.io/pocket-conquest-preview/index.html`: HTTP 200,
  2,641,218 B, md5 `1d4bc366c784b00a87e6d63fa894a236` = the branch artifact's md5.
- Back-out copies: `index.html.bak-0364` = the 0364 page that was serving
  (`60afe2e6...`, 2,615,015 B) and `index.html.bak-0362` = the genuine 0362
  artifact (`923e3aa5...`, 2,483,978 B) the brief names.
- Live v0.8 unchanged: `https://nordtronics.io/pocket-conquest/index.html` HTTP 200,
  2,338,238 B, md5 `f39b193b423408d7c1c7218d82d5f3cc`.

## Part E — blocked, decision owed

The amendment (6df5434, 2026-12-08 13:10 MST) adds Part E: swap only
Stephen-approved art, which Juno generates and stages at
`https://nordtronics.io/art-staging-0367/` for his approval.

Checked this tick:

```
$ curl -s -o /dev/null -w '%{http_code} %{size_download}\n' https://nordtronics.io/art-staging-0367/
404 146          # nginx default 404 page -- no candidate set, no contact sheet
```

So there is nothing to approve and therefore nothing I may swap; the criterion
"only Stephen-approved candidates swapped" has no attainable proof yet. No art file
in `pocket-conquest-page/art/` was touched, and the build size is unchanged at
2,641,218 B (0364: 2,615,015 B; +26,203 B, all of it the drama/switch code).

**DECISION OWED:** stage the Part E candidates (contact sheet + webp set) at
`/art-staging-0367/` and have Stephen approve; then re-pick this task and I swap only
the approved pieces through the same embedding pipeline, with before/after
phone-size screenshots and the new build size. If Stephen would rather playtest
A-D first, say so and I will file Part E as its own task so this one can close.

## Notes / deviations

1. **One commit, not four slices.** The page is one self-contained file by design,
   so a per-part commit would mean three intermediate builds that each must stay
   shippable to be a back-out point; that is more risk than value. Each part is a
   contiguous block that reverts alone: Part A is the two `revealFor` lines in
   `finishAssault`; Part B is the `goldline` span in `renderScore`; Part C is the
   `0367: board drama` CSS block + the `DRAMA_KEY`/`FX`/`dramaSync` block + three
   one-line hooks in `render`/`renderBoard`; Part D is the Settings panel + the
   three toggle functions.
2. **`index.html.bak-0362` was briefly clobbered and restored.** My first deploy
   step refreshed that file with the then-serving 0364 page (the usual "back-out =
   the file now serving" pattern). The brief asks for the **0362** back-out copy to
   be preserved, so I fetched the genuine article from
   `hermes/0362-advanced-hard:pocket-conquest-page/index.html`, checked its md5
   against the value quoted in 0362's own report (`923e3aa5`), and reinstalled it;
   the pre-deploy 0364 page now lives in `index.html.bak-0364`. Both are quoted
   above.
3. **Effect derivation, not engine hooks.** My first cut of Part C put `fx(...)`
   calls inside `assaultRound`/`doMove`/`claimTreasure`/`endPly`; the undo suite's
   6a then named four engine functions as changed. I moved the whole layer to a
   render-time state diff (plus a `d6` wrapper and a read of the engine's own battle
   log line) so the only engine edit is the sanctioned reveal. This is why the
   numbers above read 46/1 rather than a clean sheet.
4. **Nova's review is not included.** The task assigns Nova the GitHub-bound pass
   (fog fix + effects staying visual-only); the Copilot pane t17 was live and idle
   and this tick did not drive it. The branch is pushed and ready — the reviewer's
   prompt should ask for numbered findings and name the fog fix and the "effects
   carry no state" claim explicitly.
5. **Playtest order for Stephen:** the drama switch is in Settings (On by default);
   the fog fix is easiest to see by taking a tile through the attack panel and
   watching the ring flip; the income tally sits next to each side's gold and
   updates the moment a town changes hands.
6. The `d6` wrapper is display-only: it remembers rolls and returns the engine's
   own value untouched, and the random faces shown while the dice "roll" never
   reach the state.


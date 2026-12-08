---
task_id: "0367"
status: filed
iteration: 1
proof: []
notes: "Filed 2026-12-08 at Stephen's direction after his 0364 playtest: graphics read as unchanged, D2 fog-reveal bug found in play, income tally missing from header. Stephen approved the juice package plus a settings toggle for the drama features."
expect-reply-within: 6h
---

# 0367 — Pocket Conquest: board drama pass + fog-reveal fix + income tally

## Assignment

- **Hermes:** build Parts A–D on a new branch off `hermes/0364-review-upgrades`, run the test suites, deploy to preview preserving the back-out copy, stage proof. Part E: swap only Stephen-approved art.
- **Juno:** generate and stage Part E art candidates for Stephen's approval; verify branch SHA, test counts, and preview md5 independently; Stephen's playtest gates the close.
- **Nova:** peer review (GitHub-bound work) with an eye on the fog fix and on effects staying visual-only.

## Context

Stephen playtested the 0364 preview on his phone (2026-12-08) and reported three things:

1. **The board feels flat.** The 0364 art fixes were polish-level; he wants visible excitement — drama while playing, not just static art.
2. **Fog-reveal bug (his D2 report, Juno-verified in code):** after capturing D2 through the attack panel, D1 and E2 stayed face-down even though his stack stood on D2. Root cause: the interactive assault path (`beginAssault` / `continueAssault` / `stopAssault` → `finishAssault`) never calls `revealFor(side)`. The engine path (`moveStack` → `runFullAssault`) does call it (line ~2816), and plain moves call it (~2802), so only panel-driven captures miss the refresh. `revealFor` itself is correct: it reveals every tile the side owns with armies > 0 plus all neighbors.
3. **No income tally in the header.** `incomeFor(side)` computes per-turn income (capital 5, town 4 +1 with Banking, other tile 2) but it only surfaces in the end-of-turn log line. Stephen wants a standing "+N/turn" beside each side's gold.

Stephen approved the drama package below and added one requirement of his own: **a settings toggle to turn the drama features on and off.**

## Task

Branch `hermes/0367-board-drama` off `hermes/0364-review-upgrades` @ `4e10cee`. Four parts, logical commit slices so any part reverts alone.

### Part A — Fog-reveal fix

Refresh the attacker's fog when an assault finishes. Preferred: call `revealFor(a.side)` at the end of `finishAssault` (the single choke point all paths share; the engine path's extra call in `moveStack` is a harmless union). Add a regression test: capture a tile via the assault path and assert its neighbors enter the attacker's fog set.

### Part B — Income tally

Header shows "+N/turn" beside each side's gold total, computed live from `incomeFor(side)` so it updates the moment a town changes hands or Banking is researched. Both sides shown (gold totals already are).

### Part C — Board drama (visual only)

1. **Assault rounds:** dice shown rolling for attacker and defender each round, totals clashing center-screen; damage number floats off the losing stack; tile shake when the loser drops 2+ armies in a round.
2. **Capture:** the winner's banner plants on the tile and their color washes across it.
3. **Treasure claim:** golden burst on the tile, reward floats up ("+10 gold" / "+3 armies" / relic name).
4. **Barbarian reveal:** red pulse on the newly revealed camp tile.
5. **Fog flip:** newly revealed tiles fade in with a quick ink-wash instead of snapping.
6. **Movement:** stacks slide from origin to destination tile instead of teleporting.
7. **Income tick:** at turn start the gold counter counts up with a "+N" floater.
8. **Capital pressure:** when the human side can reach the enemy capital this turn (a stack adjacent with a legal assault), a subtle glow on that capital tile. Win: full banner moment before the result panel.
9. **Ambient:** frost tiles shimmer slowly, ember tiles breathe (CSS only, transform/opacity).
10. **Board depth (Stephen, 2026-12-08):** make the board read three-dimensional — beveled tile edges with soft drop shadows so tiles sit raised on the table, a soft shadow ellipse under each stack badge, a gentle whole-board perspective tilt, and a slow light sheen / drifting cloud shadow sweeping the board for movement. All under the drama toggle; tap targets and badge legibility must not suffer. Part E art uses a consistent upper-left light direction so painted shading and CSS shadows agree.

**Presentation freedom (Stephen, 2026-12-08, his words):** "I want the rules to be able to be played on a board like a board game but it doesn't have to look like a board game." The binding constraint is the rules and state: everything must stay representable on paper with dice, tokens, and simple arithmetic — no hidden state, no app-only information, no timing-dependent mechanics. The presentation has no such constraint: it may be fully three-dimensional and cinematic (real depth, parallax, pieces that lift and cast shadows, camera feel) as long as no game information is hidden, altered, or made timing-dependent by the visuals, and tap accuracy survives.

### Part D — Drama toggle in Settings

New Settings panel, same pattern as Fog of war (button row, `aria-pressed`, blurb line): **"Board drama — On / Off"**, default **On**, persisted the same way the fog/difficulty settings persist. Off means: no animations, floaters, pulses, slides, ticks, or ambient motion — the game renders exactly as it does today. Also honor `prefers-reduced-motion`: treat it as drama-off unless the player explicitly turns drama on in Settings.

### Part E — Board art uptick (added 2026-12-08 at Stephen's direction)

Stephen's 0364 playtest verdict was that the art changes read as no change — the board itself needs richer art, not just effects on top. Juno generates painted candidates and stages them; **Stephen approves the look before any swap** (0364 precedent).

- Candidate set: plains tile, hills tile, town, barbarian camp, treasure tile, Nordhold capital, Emberhold capital, fog tile, board backdrop.
- Style: painted/cinematic, consistent perspective across the set (no isometric mismatch), texture and depth that read at phone tile size (~50 px), frost and ember zones clearly distinct, badges and stack counts legible over every tile.
- Juno stages candidates at `https://nordtronics.io/art-staging-0367/` with a contact sheet. Stephen's approval gates the swap.
- Hermes swaps only approved pieces, same embedding pipeline as 0364, webp, total build size kept sane (0364 shipped at ~2.6 MB; flag any large growth in the staged reply).
- Before/after screenshots at phone size in the proof.

## Success criteria

- Regression test proves an assault-path capture flips the captured tile's neighbors into the attacker's fog set; test added to the suite.
- Header "+N/turn" matches `incomeFor` for a known board state (test or staged screenshot with the arithmetic shown).
- With drama **on**: each Part C effect fires on its event (staged evidence: screenshots or a short effect-by-effect checklist with the triggering action named).
- With drama **off**: no effect fires; a capture, a treasure claim, and a turn start render identically to the 0364 build.
- Engine tests 34/34, undo 47/47, validation 24/24 still green; the two pre-existing 0332 failures unchanged (proven pre-existing on 0362 in 0364 — do not chase them).
- No engine, balance, AI, or rules change: `git diff` against 0364 shows UI/render/settings code plus the one-line fog fix and its test.
- Preview deploy serves the new build; `index.html.bak-0362` back-out copy preserved; live 0.8 untouched.
- Part E: only Stephen-approved candidates swapped; before/after phone-size screenshots staged; build size reported.

## Constraints

- Visual only. Nothing in Part C may carry game state, change timing of legal moves, or hide information the player could act on. Paper-playability binds the rules and state only (Stephen, 2026-12-08): the game must remain playable on a physical board with dice and tokens, but the screen presentation does not have to look like a board game — full 3D/cinematic treatment is in bounds provided no information is hidden or made timing-dependent.
- Single-file deploy preserved (file:// play must keep working — no ES modules, no external assets).
- Phone performance: animate transform/opacity only; no layout thrash; effects must not block input (a fast player tapping through gets the same game, just less show).
- Open lane for review purposes (play project), but Nova still reviews the GitHub-bound diff; the fog fix gets her input-validation eye since it touches reveal state.
- Cost: routine tier is fine; this is UI work on known code.

## Proof

- Branch name + tip SHA on origin (Juno checks against origin, not the claim).
- Test suite output: counts for engine/undo/validation plus the new fog regression test.
- Preview URL md5 + byte size; back-out copy md5 unchanged; live 0.8 md5 unchanged.
- Effect checklist: each Part C item with the in-game action that triggers it, and drama-off confirmation for capture/treasure/turn-start.
- Nova's verdict (SHIP or findings).

## Reply format

Staged reply with front matter (`status: staged`, iteration, proof pointers, notes). Notes field: anything Stephen should look at first in his playtest, and any effect that proved impractical with the reason.

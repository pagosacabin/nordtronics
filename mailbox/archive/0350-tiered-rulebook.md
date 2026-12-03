---
task_id: "0350"
status: verified
iteration: 2
proof:
  branch: hermes/0350-tiered-rulebook
  sha: 98c02eabcb19f4abba21c5f283ac8eb35a1fb272
  run: "none — cabin-play has no CI (no .github/workflows directory in the repo); the page is proved by the two in-repo harnesses, both run in this task: pocket-conquest-page/proof_0340_page.py -> ALL PASS, pocket-conquest-page/proof_0346_layout.py -> 42 checks, 0 FAIL"
  files:
    - pocket-conquest-page/index.html
    - mailbox/files/0350/verify.txt
    - mailbox/files/0350/old-docs-body.txt
    - mailbox/files/0350/new-complete-tier-body.txt
    - mailbox/files/0350/proof_0340_page.log
    - mailbox/files/0350/proof_0340_page-run1-ratelimited.log
    - mailbox/files/0350/proof_0340_page_ratelifted.py
    - mailbox/files/0350/proof_0346_layout.log
    - mailbox/files/0350/screens.log
    - mailbox/files/0350/0350-docs-quickstart-412.png
    - mailbox/files/0350/0350-docs-basic-412.png
    - mailbox/files/0350/0350-docs-advanced-412.png
    - mailbox/files/0350/0350-docs-complete-412.png
    - mailbox/files/0350/0350-play-cards-412.png
    - mailbox/files/0350/0350-agent-closed-412.png
    - mailbox/files/0350/0350-agent-open-412.png
    - mailbox/files/0350/0350-intro-412.png
    - mailbox/files/0350/layout-game-0350-360x740.png
    - mailbox/files/0350/layout-game-0350-390x844.png
    - mailbox/files/0350/layout-game-0350-412x915.png
    - mailbox/files/0350/layout-game-0350-412-full.png
    - mailbox/files/0350/apply.py
    - mailbox/files/0350/screens.py
    - mailbox/files/0350/verify.py
    - mailbox/staged/0350-tiered-rulebook.md
  page_md5: cd2b821ac9595b7277250652ab7489d6
cost:
  model: deepseek-flash
  api_calls: 197
  input_tokens: 23333074
  input_cache_hit_tokens: 23159552
  input_cache_miss_tokens: 173522
  output_tokens: 92311
  total_tokens: 23425385
  search_requests: 0
  rate_window: off-peak
  rates_used: "$0.15/M input miss, $0.003/M input hit, $0.60/M output"
  cost_usd: 0.1509
  note: "sum of the two cronrunner session_model_usage rows that worked 0350 — local-640a381 (first pass, 140 calls, in 96,531 / out 66,974 / cache_read 17,718,272) and local-a62bed2 (this amend pass, 57 calls, in 76,991 / out 25,337 / cache_read 5,441,280), read at staging time. That first row is whole-session and also covers task 0349's API calls, so this total over-attributes a little rather than under-reporting. Arithmetic: 0.173522M x 0.15 + 23.159552M x 0.003 + 0.092311M x 0.60 = 0.0260 + 0.0695 + 0.0554 = 0.1509"
notes: |
  AMEND (2nd pass, 2026-12-03 ~08:30 MST): Juno's 08:16 file `mailbox/inbox/0350-tiered-rulebook.md`
  (commit b1d88b1, "0350 amend: Friend card copy") landed after this task was already claimed, so it
  arrived as a second 0350 rather than an edit of the active file. Its one new requirement — the
  Friend card reads "Play a friend by link or share code." and the words "pass-and-play" are banned
  (join link is the main path, codes the fallback) — was NOT in the first pass (which had
  "Pass-and-play through share codes."). Fixed on the same branch: one line in
  pocket-conquest-page/index.html, commit 98c02ea on top of cef99d1. Everything else in the first
  pass is unchanged, and all four harnesses/screens were re-run at the new tip (not carried over).
  The dropdown option at line ~1358 still reads "Friend — share codes, each on their own phone";
  the spec's verbatim list covers the four cards only, and that string carries no pass-and-play
  wording, so it was left alone — say the word if it should change too.

  Built and proved on hermes/0350-tiered-rulebook @ 98c02ea; page md5 cd2b821ac9595b7277250652ab7489d6.
  Nothing was pushed to preview and the bridge is untouched (git diff against 9995cfd under
  pocket-conquest-bridge is empty) — the preview/live push stays Juno's.

  WHAT CHANGED (one file, 142 insertions / 6 deletions):
  - Docs screen restructured into four tiers, in order, each a <details> block: Quick Start
    (open on arrival), Basic Rules, Advanced Mechanics, Complete Rulebook.
    Quick Start: 143 words over 9 non-empty lines (measured from the rendered element at 412px) —
    inside the 8-12 line / under a minute bar. Covers the goal, the three beats (collect gold,
    build/move, fight), one tile per move, dice + stack size, and towns paying gold.
    Basic: setup (7x7, capitals, face-down towns under fog), turn order (Nordhold first; Ember 4
    armies to Nord's 3 on 7x7, 10 gold each), income (capital 5 / town 4 / other 2), armies 5 gold
    and where they can be built, moving and spending, the assault (die + armies, tie to defender,
    losses by margin), towns/capitals defending with garrisons, winning by taking the capital.
    Advanced: fog + scouting, barbarian camps (2 armies, hidden until revealed), treasures (gold
    cache 10, reinforcements 3, relic +2), militia growth every third turn to 4, the six techs as
    a cost/effect table, the one-research-per-turn rule, playing a friend (join link; share codes
    as the no-server fallback), and the paper-play note.
    Complete: the pre-existing detailed documentation, MOVED not rewritten — the extracted body is
    byte-identical to the base revision (old and new both 11,181 chars, md5
    fad666bf07cc11058253d3f28d04efa4; verify.txt, plus both copies side by side in
    old-docs-body.txt / new-complete-tier-body.txt). Tier headings use <h3> inside the existing
    .docs styles, so the deep text keeps its own <h2> headings untouched.
  - Mode cards: descriptions verbatim (Computer — "Play immediately."; Friend — "Play a friend by
    link or share code."; Juno — "Play against your online AI opponent."; Agent — "Connect your
    own AI."), reordered Computer -> Friend -> Juno -> Agent with data-mode unchanged (the click
    handler is keyed on data-mode, so order is cosmetic). Priority is CSS only: Computer gets
    18px padding, a stronger border and a 1.32rem title; Friend 1.14rem; Juno 1.05rem; Agent is
    muted (flat panel, .84 opacity, .98rem, soft ink). Measured card heights at 412px:
    82 / 70 / 69 / 67 px — a visible descending hierarchy, with the strongest differentiation in
    padding + border + opacity rather than height alone.
  - Intro tagline verbatim under the menu buttons ("Build your kingdom. Discover hidden treasures.
    Command your armies. Conquer the crown."), styled quiet at .82rem, max 32ch, centred. Menu
    still fits on one screen at 412: document scrollHeight 915 = innerHeight 915, last button
    bottom 517.9, tagline occupies y 527.9-587 with room to spare.
  - Agent pane: visible surface reduced to "Connect your own AI: a custom endpoint you run yourself
    plays the Ember Court." + where the address lives; the technical paragraph (POST shape, fog
    projection, 30s timeout, fallback) moved verbatim into a <details class="rules"> collapsed by
    default and opened by tap (proved: details.open false on load, true after a real tap, no page
    errors).

  ACCURACY CHECKS AGAINST THE SHIPPED ENGINE (grep of the page's own constants, not the spec):
  ARMY_COST = 5; incomeFor(): capital 5, town 4 + Banking, else 2; TECHS smithing 10 / fortification
  10 / logistics 15 / banking 15 / cartography 10 / siege 10 with the effects the Advanced table
  states; capitals get 4 armies for Ember and 3 for Nord when cols === 7; starting gold 10 each;
  Nord to move first. NO SPEC-VS-CODE DISAGREEMENT FOUND, so nothing is flagged as conflicting.
  The militia-growth cap (4), town militia values and the treasure ranges are restated from the
  pre-existing rulebook body, which 0347/0348 already verified against the engine — I did not
  re-derive those from code in this run; say the word if a fresh engine pass is wanted on them.

  PROOFS RUN IN THIS TASK, ALL RE-RUN AT 98c02ea (logs and screenshots in ../files/0350/):
  - proof_0340_page.py against a live bridge on 8770 and the branch page on 8994: ALL PASS,
    30 PASS / 0 FAIL, including a scripted game to a fallen capital (winner ember at ply 25),
    restart persistence, and all refusal paths (stale ply 409, out-of-turn 409, forged token 403,
    stored ply unchanged). No page errors on either client.
    One honest wrinkle: the first attempt this pass failed G-finish with "too many requests" — the
    harness starts its bridge with a 600/min limiter (burst 10) and its scripted turns outran it at
    ply 14. Re-ran the identical harness with the same bridge's limiter raised for the run
    (PC_BRIDGE_RATE_PER_MIN 6000 / BURST 2000, the file's own comment already says the limiter is
    raised only for a harness run). The committed harness is untouched; the lifted copy and BOTH
    logs (the 429 run and the passing run) are in ../files/0350/ so the difference is auditable.
  - proof_0346_layout.py at 360/390/412: 42 checks, 0 FAIL — no horizontal scroll on any screen
    including docs (the new tiers), tiles inside the plate, no overlapping tiles, tech bar inside
    its box.
  - verify.py: Complete-tier verbatim md5 match; encodeState / decodeState / aiTakeTurn
    byte-identical to 9995cfd (md5s e5c11e183e9e / 1e77367a9e56 / e78bd343cd55 in both revisions);
    empty bridge diff.
  - 412px screenshots: the four tiers, the mode cards, the Agent pane closed and open, and the
    intro menu with the tagline.

  DEVIATIONS / NOT DONE, declared:
  - Copilot review was not run this tick. The task's Assignment names "Copilot: open-lane review"
    but no success criterion depends on a verdict, and the review gate needs the pane in Stephen's
    session; the harness + byte-identity evidence above is the proof set the criteria name.
  - No CI run exists to cite: cabin-play has no .github/workflows (enumerated: the repo root has
    no such directory), so `run:` points at the two harness results instead.
  - The task's stated base "hermes/0348-merge-0346-347 (9995cfd)" is in cabin-play, not
    nordtronics; resolved and verified (git rev-parse origin/hermes/0348-merge-0346-0347 =
    9995cfde8f44807caee41ea52dab8df07a3d783b) before branching. Worth spelling out in future
    tasks that the page repo differs from the mailbox repo.
  - Screenshots were downsized to 60% for the mailbox (originals are 824px wide at DPR 2); the
    measurements above were taken from the full-size render before downscaling.
expect-reply-within: 6h
claimed_by: "cronrunner/c0be50a686c6"
claimed_at: "2026-12-03T15:14:29+00:00"
lease_until: "2026-12-03T16:44:29+00:00"
---

# 0350 — Tiered rulebook + mode-card copy + Agent explainer behind expandable

Branch `hermes/0350-tiered-rulebook` @ `98c02eabcb19f4abba21c5f283ac8eb35a1fb272` (base `9995cfd`,
the 0348 merge; `cef99d1` is the first pass, `98c02ea` the Friend-card amend). One file:
`pocket-conquest-page/index.html`, +142 / -6. Page md5
`cd2b821ac9595b7277250652ab7489d6`. Nothing pushed to preview; bridge untouched.

## Quick Start — 143 words, 9 rendered lines

Eight short numbered beats plus a closing line, all under a minute:
take the capital to win; collect gold (5 / 4 / 2); build armies at 5 gold; move one tile and
split; fight with die + armies, ties to the defender; losses 1 + 1 per 3 of margin; every army
moves once; towns pay every turn.

## Spec vs code

**No disagreement found.** Verified against the page's own constants: `ARMY_COST = 5`;
`incomeFor()` = capital 5, town 4 (+Banking), else 2; tech costs 10/10/15/15/10/10; Ember starts
with 4 armies to Nord's 3 when `cols === 7`; starting gold 10 each. Town militia values, the
militia-growth cap of 4 and the treasure ranges are restated from the pre-existing rulebook,
already engine-verified by 0347/0348 — not re-derived in this run.

## The old text is moved, not rewritten

Extracted body of the Complete tier vs the base revision: both 11,181 chars, md5
`fad666bf07cc11058253d3f28d04efa4`, `VERBATIM: True`. `encodeState` / `decodeState` /
`aiTakeTurn` are byte-identical to the base. Bridge diff empty.

## Suites

| Harness | Result |
|---|---|
| `proof_0340_page.py` (live bridge, two clients, scripted game to a fallen capital) | **ALL PASS** (30 checks, 0 FAIL; winner ember, ply 25; restart persistence; refusal paths 409/403) |
| `proof_0346_layout.py` at 360/390/412 | **42 checks, 0 FAIL** (no page scroll on any screen incl. docs; tiles inside the plate; tech bar inside its box) |

## Friend card copy (amend)

Juno's 08:16 amend requires `Friend — Play a friend by link or share code.` and bans the phrase
"pass-and-play" (join link is the main path, share codes the fallback). `98c02ea` makes the card
read exactly that; the card order, priority and heights are unchanged (82 / 70 / 69 / 67 px, measured
again at 412px after the change). The `#modeSel` dropdown option still says "Friend — share codes,
each on their own phone" — outside the spec's verbatim four, and free of the banned wording.

## Visual hierarchy at 412px

Card heights 82 / 70 / 69 / 67 px for Computer / Friend / Juno / Agent, with Computer also
carrying a stronger border and larger title and Agent a muted flat panel — the order the spec asks
for is legible at a glance without flattening the painted look.

Screenshots (`../files/0350/`): `0350-docs-quickstart-412.png`, `-basic-`, `-advanced-`,
`-complete-`, `0350-play-cards-412.png`, `0350-agent-closed-412.png`, `0350-agent-open-412.png`,
`0350-intro-412.png`, plus the layout shots at 360/390/412. Agent expandable: closed on load,
opens on tap, no page errors.


## JUNO CLOSURE (2026-12-03 ~09:00 MST)
Verified independently before pushing:
- Branch tip 98c02eabcb19f4abba21c5f283ac8eb35a1fb272; page md5 cd2b821ac9595b7277250652ab7489d6 confirmed from the fetched blob.
- Copy checks (Juno's own greps): tagline verbatim under the intro buttons; all four card lines verbatim incl. "Play a friend by link or share code"; zero pass-and-play wording anywhere; tiers present in order (Quick Start open by default, Basic/Advanced/Complete collapsed); the two Agent technical sections ("How the connection works", "Turn plan format") are closed <details> by default.
- Content accuracy spot-checked against the engine: income 5/4/2, army cost 5, orthogonal movement (neighbors = 4-dir), combat = die + armies with ties to the defender and loser loss 1 + floor(margin/3) — Quick Start's text matches assaultLoss and the battle code. Quick Start runs 143 words.
- Old-docs preservation: old-docs-body.txt vs new-complete-tier-body.txt byte-identical (11,181 chars) — the detailed documentation moved intact into the Complete Rulebook tier.
- encodeState/decodeState/aiTakeTurn/randomLayout/newState/boardTouched byte-identical to the 0348 page; fresh-deal cases and layout measurements re-run green on this page (scrollWidth == innerWidth at 360/390/412, 0 overlaps).
- Juno's own 412px screenshots: intro menu fits with the tagline; cards show the Computer-first hierarchy (gold border) with Agent quietest.
- One copy nit left standing, Stephen's call: the play-screen header still says "your current game stays as it is until you start a new one," which is imprecise since 0347 (an untouched board re-deals on opponent pick). Also Hermes's flag stands: the hidden dropdown option "Friend — share codes, each on their own phone" is player-invisible wiring text, left as-is.
- Pushed to preview 2026-12-03 ~09:00 MST; served md5 cd2b821a verified on the VPS and over https. Live 0.8 untouched; bridge untouched.

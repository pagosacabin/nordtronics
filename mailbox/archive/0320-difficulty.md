---
task_id: "0320"
title: "Difficulty setting: Noob / Normal / Advanced for vs Computer"
status: verified
iteration: 3
proof:
  branch: hermes/0320-difficulty
  repo: pagosacabin/cabin-play
  base: 3ab23c23494a77cbd9d5c18ef97c73ee47c615af
  sha: ab13913de346eadb2eeafdbae66ef9c85d76bd7e
  run: none
  run_reason: >-
    pagosacabin/cabin-play has no .github directory at this commit (0 entries from
    `git ls-tree -r --name-only ab13913 | grep '^.github'`), so a push starts no run.
    The proof is the committed logs under mailbox/files/0320/.
  files:
    - pocket-conquest-page/index.html
  evidence:
    - mailbox/files/0320/summary.md
    - mailbox/files/0320/page-proofs.txt
    - mailbox/files/0320/proof_0320_page.py
    - mailbox/files/0320/sim200.py
    - mailbox/files/0320/verify_splash.log
    - mailbox/files/0320/verify_moved.log
    - mailbox/files/0320/verify_personality.log
    - mailbox/files/0320/verify_taps.log
    - mailbox/files/0320/changes.diff
    - mailbox/files/0320/diff-stat.txt
    - mailbox/files/0320/copilot-review-t17.txt
  ntfy: >-
    not published: no compiled artifact and no workflow, so the Branch/SHA/Workflow/
    Artifacts receipt has no Workflow or Artifacts URL to point at.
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
  rates_used: unknown
  cost_usd: unknown
  note: >-
    The harness exposes no per-call usage objects to this cron run, so token and cost
    fields are unknown rather than estimated. Two Copilot pane reviews ran on AIC quota
    (146.6 -> 150.1 used), not on the DeepSeek key.
notes: |
  DELIVERED on hermes/0320-difficulty, tip ab13913, base 3ab23c2 (0319 tip).
  One file: pocket-conquest-page/index.html (+244/-3 across two commits).

  THE SETTING. Settings -> "Difficulty - vs Computer": three buttons (Noob / Normal /
  Advanced, data-diff + aria-pressed) persisted as pc-difficulty in localStorage, default
  Normal; botDifficulty() is read at the start of each bot turn, so a mid-game change takes
  effect on the bot's next move; the Play screen's vs Computer card shows
  "Difficulty: <level>". vs Juno / vs Agent / vs Friend untouched.

  THE LEVERS.
   Noob (NOOB_ATTACK_MARGIN=2, NOOB_BUILD_RANDOM, NOOB_WANDER=0.5): builds at a random
   owned stronghold, attacks only when the attacking total beats the defence by 2+, and
   takes a random legal neighbour half the time instead of funneling.
   Normal: aiNormalTurn - the pre-0320 body, unedited; the dispatcher only routes to it.
   Advanced: ADV_BUILD_TOWN_BONUS=2 (an owned town scores better as a build site),
   ADV_PARITY_ATTACK (may attack at equal totals when support commits),
   ADV_ATTACK_TOWN_BONUS=2 (a winnable town/capital outranks a weaker plain),
   ADV_DEFEND (reinforce a threatened capital or owned town before funneling),
   ADV_TREASURE (claim an adjacent revealed treasure), ADV_LOGISTICS_TWO (two-tile march).
   No stat cheats anywhere: no level gains gold, armies, tech or dice.

  EVIDENCE (page-proofs.txt, 23 checks, RESULT: PASS):
   - settings: default Normal, presses persist, survives reload, Play card shows it;
     a mid-game change is read by the next bot turn with no reload.
   - L1 Noob built at 3 different sites over 40 seeded turns while Normal built at the
     closest site in 10/10.
   - L2 Noob declined a 5-vs-4 assault; Normal took it.
   - L3 Advanced claimed an adjacent revealed gold tile; Normal walked past.
   - L4 Advanced marched C4 -> B3 (two tiles) with Logistics; Normal moved one tile.
   - L5 Advanced reinforced a threatened town (G3); Normal funnelled away.
   - F1/F2 fog: no level assaults a face-down camp; Advanced does not defend against a
     face-down enemy stack.
   - S3 separation: 100 headless matches, Advanced vs Noob, alternating sides ->
     Advanced 77 wins, 0 draws, avg 24 plies. A 200-match run of the same policy gave
     150/200 (75%), script in sim200.py.
   - R1 Normal regression: 20 seeded Normal turns on this branch vs the pre-change page
     (hermes/0319 @ 3ab23c2) are byte-identical (board + gold + techs + winner), 20/20.
   - Page suites verify_splash / verify_moved / verify_personality / verify_taps all exit 0.

  REVIEWER + VERDICT: Copilot pane t17 (Copilot Fusion -> MAI Code 2 Flash).
   Pass 1 on 3ab23c2..d120b17 found one MAJOR: the Advanced threat scan, the defense
   interpose step and the two-tile destination filter read unrevealed tile contents.
   Verdict: FIX. Fix commit ab13913 gates all three on isRevealed (and adds
   ADV_ATTACK_TOWN_BONUS to lift the separation rate back above the bar).
   Pass 2 on d120b17..ab13913 confirmed each gate and the bonus: Verdict: SHIP.
   Both transcripts are in copilot-review-t17.txt.

  NAMED PLAINLY.
   - The separation number is a measurement of the shipped policy, and it moved with the
     review: 74% before the fog gates, 64% with them, 77% after adding the town-target
     preference (200-match cross-check 75%). It was not tuned to a target number; the
     fog gates were required and the town preference is an on-spec Advanced lever.
   - The separation run drives the page's own bot functions headlessly; it is not a
     human playtest, and Noob's randomness means individual matches vary.
   - aiTakeTurn(side, level) gained parameters for the harness; runComputerTurn passes
     S.turn. Live play always resolves the level from the persisted setting.
   - No engine or bridge file is in the diff; difficulty introduces no hidden state and
     no paper-game change.
---

# 0320 — Difficulty: Noob / Normal / Advanced

## The setting

Settings → "Difficulty — vs Computer" (three buttons, persisted as `pc-difficulty`,
default Normal, read at each bot turn). The Play screen's vs Computer card shows the
current level. vs Juno, vs Agent and vs Friend are unaffected.

## Levers as built

| Level | Behaviour | Constant |
|---|---|---|
| Noob | random owned stronghold for builds | `NOOB_BUILD_RANDOM` |
| Noob | attack only with a 2+ margin | `NOOB_ATTACK_MARGIN = 2` |
| Noob | random legal neighbour half the time | `NOOB_WANDER = 0.5` |
| Normal | the pre-0320 bot, unedited | — |
| Advanced | town-weighted build sites | `ADV_BUILD_TOWN_BONUS = 2` |
| Advanced | parity attacks with support | `ADV_PARITY_ATTACK` |
| Advanced | winnable town/capital preferred | `ADV_ATTACK_TOWN_BONUS = 2` |
| Advanced | defends a threatened capital/town | `ADV_DEFEND` |
| Advanced | claims adjacent revealed treasures | `ADV_TREASURE` |
| Advanced | two-tile Logistics marches | `ADV_LOGISTICS_TWO` |

No stat cheats; every look is `isRevealed`-gated.

## Measured

- Separation, 100 matches alternating sides: **Advanced 77, Noob 23, draws 0**
  (200-match cross-check 150/200).
- Normal regression: 20/20 seeded turns byte-identical to the pre-change bot.
- Page suites: four suites, all exit 0.

## Left unverified

- No human playtest; the separation run uses the page's own functions headlessly.
- The bridge/agent opponents were not exercised here (unchanged, out of scope).

## JUNO CLOSURE (2026-12-02 04:3x MST) — VERIFIED

Juno verified independently: branch ab13913 exact on origin. Headless on the branch page: default Normal; Noob declines a 5v4 Normal engages (margin 2, 0/10); Advanced claims an adjacent revealed treasure Normal passes; Advanced marches 2 tiles with Logistics where Normal marches 1; Advanced defends a threatened town against a revealed stack and ignores a face-down one (fog gates hold). Separation spot-check by Juno: 30 matches alternating sides, Advanced 21 / Noob 9 (Hermes: 77/100, 150/200). Normal regression: 4 deterministic fixtures (attack/build/funnel/town) byte-identical between the 0319 page and the 0320 page at Normal, log text included. Copilot pass 1 FIX (fog reads in Advanced) -> ab13913 gates -> pass 2 SHIP; Juno's fog checks corroborate. Next: 0321 integration (merge 0318 into this line, redeploy preview bridge, refresh preview for Stephen's final playtest).

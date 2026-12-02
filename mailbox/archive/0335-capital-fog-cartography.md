---
task_id: "0335"
status: verified
iteration: 2
proof:
  branch: hermes/0335-capital-fog
  sha: 89f97819171e8da62c9df37e3c1946c443887efe
  base: hermes/0332-research-discipline @ 3ce0e237 (declared at pickup)
  repo: pagosacabin/cabin-play
  run: none
  run_reason: >-
    cabin-play has no CI at all, so no workflow can trigger on the branch. Enumerated, not
    assumed: `ls -a .github` in the worktree -> "No such file or directory";
    `git ls-tree -r --name-only HEAD | grep -c '^\.github/'` -> 0;
    `gh run list --branch hermes/0335-capital-fog -R pagosacabin/cabin-play` -> empty.
    Full transcript: mailbox/files/0335/ci-enumeration.txt. The proof is the branch tip plus
    the 28-check Playwright harness and the four existing page suites, listed below.
  files:
    - pocket-conquest-page/index.html
  evidence:
    - mailbox/files/0335/proof-0335-final.log
    - mailbox/files/0335/proof_0335.py
    - mailbox/files/0335/audit-summary.md
    - mailbox/files/0335/suite-verify_taps.py.log
    - mailbox/files/0335/suite-verify_splash.py.log
    - mailbox/files/0335/suite-verify_moved.py.log
    - mailbox/files/0335/suite-verify_personality.py.log
    - mailbox/files/0335/01-fog-on-capital-face-down.png
    - mailbox/files/0335/02-fog-off-cartography-absent.png
    - mailbox/files/0335/ci-enumeration.txt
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
    This worker run has no per-call usage object for its own model calls (the harness
    reports only tool calls), so the token and cost fields are unknown rather than
    estimated; the audit's Playwright runs are local and cost no API tokens.
notes: |
  DONE, staged against branch tip 89f9781 (git ls-remote matches). One file changed:
  pocket-conquest-page/index.html, built off hermes/0332-research-discipline @ 3ce0e23.

  WHAT CHANGED
  - Capital fog (fog-ON 7x7 only): setupReveal no longer hands both capitals to both
    sides. Each side starts with its own capital and its ring; the foe capital is an
    ordinary face-down tile until one of that side's stacks comes adjacent (the existing
    revealFor rule). The human board draws it as fog automatically.
  - Every bot read of the foe capital is gated by foeCapitalKnown(side): build targeting,
    funnel pressure, the two-tile march and the town-strike path all use it. Unknown ->
    explore (nearest unrevealed tile, prefer the step lifting more fog). Normal's fog-OFF
    behaviour is untouched: the gate returns the capital when fog is off, and the seeded
    fog-off share code is byte-identical to the 0332 page (check C4).
  - Cartography, 10 gold, one per side per game, offered only while capital fog is live
    (`capsFogInPlay()`); absent with fog off and on the 6x5 board. On purchase it reveals
    the foe capital and every FIXED feature (towns, camps, treasure tiles) through a
    separate `S.map` set -- a map, not spies: mapped tiles carry terrain/name/treasure
    presence but no army, militia or barbarian count, and never enter the reveal set.
  - Research orders per the spec's suggested starting point: Explorer second after
    Logistics, Conqueror second after Smithing, Economist and Balanced after Banking;
    Normal's preference list gets Cartography last (measurement below).
  - UI/help: research panel shows the card with cost and effect text; How to Play gains
    capital fog + Cartography lines and the tech table's fifth row; 4-tech blurbs -> 5.

  VERIFICATION ACTUALLY PERFORMED (all quoted in mailbox/files/0335/)
  - 28/28 checks PASS in proof_0335.py against the branch page, with the 0332 page served
    as a control on :8996 (proof-0335-final.log). Setup, cartography, fog-off, share codes,
    poison, audits, no page errors.
  - Poison test (the criterion that matters): fog ON, six seeds, hidden capital relocated
    to A7/G1, and separately a hidden Ember stack moved between unrevealed tiles -- bot
    action log, fog set and every non-poisoned tile snapshot identical in 6/6. The same
    capital poison with the capital VISIBLE changes decisions in 3/6, so the test
    discriminates.
  - Existing suites on the branch: verify_taps, verify_splash, verify_moved,
    verify_personality -- all "ALL PASS" / 0 failures (suite-*.log).
  - Paired audit, 40 games per arm on the same seeds (Nord = Advanced with the archetype
    cycled, Ember = Normal; baseline = both capitals visible at setup, everything else
    identical): first-mover 45.0% vs 55.0%, draws 0%/0%, mean length 23.0 vs 20.4 plies.
    Discovery: Advanced median ply 9 (range 5-19), Normal median ply 12. Cartography is
    bought in 40/40 Advanced and 38/40 Normal games (median ply 9 and 12). Full numbers
    and the reading: audit-summary.md. Cartography at 10g is close to mandatory for both
    bots -- reported as Stephen's balance evidence, not retuned; the spec fixes the price.

  CORRECTIONS / DEVIATIONS (declared)
  1. The task said "fog state + techs already travel" in share codes. Techs did NOT
     travel: encodeState never wrote them. A decoded Cartography game would have had the
     map with no tech behind it, so I added an OPTIONAL `techs` field (and the optional
     `map` field the feature needs). Old codes carry neither and decode exactly as before;
     old pages ignore both. Declared as a scope extension inside the same file.
  2. Pre-0335 share codes handle themselves: every fog-ON code written before this change
     has BOTH capitals inside its reveal sets (the old setup reveal), so it decodes and
     plays with capitals face-up. Verified D3 against a code produced by the 0332 page.
  3. Normal's research list had Cartography placed second at first; measurement showed it
     bought the map on turn 1 with its starting 10 gold, which made capital fog nearly
     meaningless for that side. Moved to last in Normal's list (it now buys around ply 12).
     Advanced orders follow the spec's suggested positions and buy at median ply 9.
  4. The bot builds no new attack logic for a mapped-but-unscouted tile: a Cartography
     capital is known as a LOCATION (funnel target) but its garrison is not, so the
     existing revealed-defender gates still decide whether an assault is attempted.

  Not done / not claimed: no preview deploy (Juno's), no merge (Stephen's word after his
  playtest), no Copilot review pass on this branch (the assignment lists it as the
  GitHub-bound lane; the branch is pushed and ready for it). The two PNG renders are the
  page's own screenshots; the aesthetic judgement is Stephen's at the preview.
---

# 0335 — Capital fog + Cartography

Branch `hermes/0335-capital-fog` @ `89f97819171e8da62c9df37e3c1946c443887efe`
(base `hermes/0332-research-discipline` @ `3ce0e23`), repo `pagosacabin/cabin-play`.
One file: `pocket-conquest-page/index.html`.

## What it does now

With fog ON in the 7x7 game, neither side starts knowing where the other's capital
is. Your own capital and its ring are revealed to you; the enemy capital is a
face-down tile until one of your stacks comes adjacent to it, exactly like any
other hidden tile. Every bot read of the foe capital goes through the same gate:
build targeting, funnel pressure, the two-tile march and the town-strike path all
use `foeCapitalKnown(side)`, and while it is unknown the bot explores (nearest
unrevealed tile, preferring the step that lifts more fog) rather than beelining.

**Cartography** (10 gold, once per side, fog-on only) buys the knowledge: the foe
capital and all fixed terrain -- towns, camps and treasure tiles -- for the rest
of the game. It is a map, not spies: a mapped tile shows terrain, name and
treasure presence but no army, militia or barbarian count, and mapped tiles do not
enter the reveal set. Enemy stacks stay fogged.

Fog OFF is exactly today's game: capitals face-up, Cartography not offered, and
the seeded fog-off share code is byte-identical to the 0332 page.

## Verification

- `proof_0335.py`: 28/28 checks against the real page in Chromium, with the 0332
  page as a control server. `proof-0335-final.log`.
- Poison test: hidden capital relocated (6 seeds) and a hidden stack moved (6
  seeds) -- no bot decision changes; the visible-capital control DOES change
  decisions, so the test discriminates.
- Existing page suites: taps, splash, moved, personality -- all green.
- Paired audit (40 games/arm): first-mover 45.0% capital-fog vs 55.0% visible,
  0% draws, mean length 23.0 vs 20.4 plies; Advanced median discovery ply 9,
  Normal ply 12; Cartography bought 40/40 Advanced, 38/40 Normal. Numbers and
  reading in `mailbox/files/0335/audit-summary.md`.

## Renders

- `../files/0335/01-fog-on-capital-face-down.png` -- fog on, enemy capital
  face-down, Cartography on the research bar.
- `../files/0335/02-fog-off-cartography-absent.png` -- fog off, capitals
  face-up, no Cartography card.

## Declared deviations

1. Share codes did not carry research (the task assumed they did); added optional
   `techs` + `map` fields so a map always arrives with its tech. Old codes and
   old pages are unaffected.
2. Pre-0335 codes decode with both capitals revealed because that is what their
   reveal sets contain -- the old behaviour, verified against a 0332-produced code.
3. Normal's research order places Cartography last (measured: second place bought
   it turn 1 and erased the fog for that side).
4. No preview deploy, no merge, no Copilot pass on this branch yet.

## JUNO CLOSURE — verified 2026-12-02 ~16:20 MST (with 0338's fix)

Independently verified by Juno (see 0338's closure for the fog-off fix that completes this task):
- Branch hermes/0335-capital-fog @ 89f97819171e8da62c9df37e3c1946c443887efe confirmed on origin; base 0332 @ 3ce0e23.
- Juno's harness 14/14: setup ignorance (neither side knows the foe capital), capital poison 6/6 (relocated hidden capital changes zero first decisions), Cartography semantics (capital + fixed terrain mapped, armies not revealed, mapped != scouted), fog-off gates, share-code roundtrip carrying techs + map.
- Paired audit (Juno, 200 games): Advanced 58.0%, first-mover 47.0%, 0 draws, mean 21.6 plies; Cartography bought 200/200 Advanced, 190/200 Normal — near-mandatory at 10g, reported to Stephen as his balance call (price to 15 if scouting should be the real fork). Discovery median ply 9 (Advanced) / 8 (Normal).
- Declared scope extension accepted: optional `techs` (+ `map`) fields in share codes — fixes the latent bug that researched techs never traveled in vs Friend codes; old codes decode exactly as before (pre-0335 codes carry both capitals in their reveal sets and play face-up).
- Fog-off regression defect found by Juno, root-caused and fixed by Hermes in 0338 (researchPlan starvation, not isRevealed — Juno's hypothesis corrected by measurement). Copilot SHIP on the fixed branch (0338).

Capital fog + Cartography live on preview via the 0338 tip (md5 3b50a520). Merge rides Stephen's playtest + word.

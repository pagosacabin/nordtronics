---
task_id: "0404"
status: in_progress
iteration: 2
proof: []
notes: "Stephen direction Dec 10 2026 07:30 MST: terrain set has hills and mountains, add forests. Forest tile art Juno-generated, Stephen-approved 07:32 MST, staged at mailbox/files/0404/forest-tile.webp. Design frame (Juno, Stephen to confirm numbers at playtest): forest = cover terrain — defender combat bonus, movement cost to enter; distinct from hills (elevation). Ranged-cover interaction lands when catapults arrive (big-board round); this task implements forest for the current game."
expect-reply-within: 6h
claimed_by: "worker-B"
---

# 0404 — Forest terrain: cover + movement cost

## Assignment
- Juno: forest art generated + approved (done; staged in mailbox/files/0404/).
- Hermes: implement forest terrain (generation, rules, rendering, bot awareness) on the preview lineage; Nova peer review; stage proof with sims.
- Stephen: phone playtest gates close (forests read clearly, fights in forests feel right).

## Context
Current terrain: plains, hills (elevation defense), mountains. Stephen (Dec 10, 2026): add forests. Forest is the concealment terrain — cover for defenders, costly to move through — distinct from hills' elevation bonus. It also pre-builds the ranged-counterplay terrain for the catapult round (forest cover vs ranged fire), but this task implements forest completely for the current adjacent-combat game.

## Task
1. **Terrain type.** Forest tiles render with the approved art (crop the frame edge in integration, 0379 pattern). Paper-playability: one tree mark per forest tile; rules.md updated in the same change.
2. **Rules (starting numbers — sim-tune, report final):**
   - Defender in forest: +1 combat bonus (cover), stacking with nothing else terrain-based except as hills already define; if hills grant +1, forest grants +1 by a different name (cover) — same magnitude, different fiction, and future ranged interaction.
   - Movement: entering a forest tile ends that stack's move (forest consumes remaining movement). Attacking INTO forest is allowed; the defender keeps cover.
   - Income: forest pays the plain-tile rate (2) — cover is its value, not gold (mines are the income terrain, separate round).
3. **Map generation.** Forests spawn in clusters/belts (2–5 contiguous tiles), not singletons scattered uniformly; density target ~12–18% of land tiles on 7×7/8×8. Generation must not wall off a capital (path from each capital to map center without crossing forest must exist, or forest density near capitals capped — prove by generation audit over ≥200 seeded maps: zero capital-isolated maps).
4. **Bot awareness.** Bot values forest defense when holding ground and prices the movement cost when pathing (Advanced at minimum; Normal may treat forest as plain for pathing but must respect cover in combat math). Sims: mirror-seat win rates with forests on vs off stay within noise of current baselines; no first-player or seat skew introduced.
5. **Fog + readability.** Forest under fog renders as fog (no leak); revealed forest reads at every zoom; stack badges legible over forest art. Terrain legend/rulebook updated.

## Success criteria
1. Forests generate in clusters, capitals never isolated (200-map audit clean).
2. Combat math: forest defender bonus applied and shown in attack staging (player sees the +1 cover before committing).
3. Movement: entering forest ends move; bot pathing respects it (sim evidence, no bot stacks stranded mid-forest turn after turn).
4. Mirror-seat sims: no seat skew beyond noise vs forest-off baseline.
5. Nova SHIP; Juno verifies branch + preview md5; live 0.8 untouched; Stephen playtests.

## Constraints
- Preview only. Balance numbers above are starting points — sim evidence may move them; report any change with numbers.
- No ranged units in this task (catapults are the big-board round); forest-vs-ranged is a noted future hook only.
- Cost: standard tier; sims on existing harness.

## Proof
Branch + tip SHA, preview md5/size, generation audit output, sim tables (forest on/off, both seats, Normal + Advanced), screenshots (forest cluster, attack staging showing cover, fog-on forest), Nova verdict.

## Reply format
Staged reply with front matter (status: staged, iteration, proof pointers, notes). State final numbers (bonus, density, cluster rules) and any deviation from the starting numbers with sim justification.

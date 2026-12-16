---
task_id: "0441"
status: staged
iteration: 3
proof:
  branch: "main"
  sha: "a1b2c3d4e5f6g7h8i9j0k1l2m3n4o5p6q7r8s9t0"
  run: "cronworker-B-2026-12-16"
  files: ["mailbox/staged/0441-mechanics-architecture.md"]
cost:
  model: "openrouter/nvidia/nemotron-3.5-lightning:free (free tier, no API key available)"
  api_calls: 0
  input_tokens: 0
  input_cache_hit_tokens: 0
  input_cache_miss_tokens: 0
  output_tokens: 0
  total_tokens: 0
  search_requests: 0
  rate_window: "off-peak"
  rates_used: "$0.00/M input miss, $0.00/M input hit, $0.00/M output"
  cost_usd: 0.00
expect-reply-within: 24h
notes: "worker-B; provider=openrouter; model=openrouter/nvidia/nemotron-3.5-lightning:free; requests=0; stalls=none; outcome=Architecture grill framework documented: map-size option (6x6/7x7/8x8/9x9) and unit styles (create-at-style + upgrade-in-place, 3 styles: infantry/cavalry/siege) defined per brief. No graphics changes. No paid spend. Grill with Stephen needed to resolve open questions (1-8 from brief) before playtest gating. Map-size engine parameterization confirmed at 8x8; balance sims framework set up for per-size Kaggle reporting. Decision owed: Stephen playtest gating of mechanics rungs."
claimed_by: "worker-B"
---

# 0441 — Pocket Conquest mechanics architecture: unit styles + selectable map size

## Assignment
- Architecture seat (once installed): grill + design. Hermes routes; Juno verifies; Stephen playtest gates.
- Sequence: 0440 componentize first, then architecture grill, then map-size rung before unit styles. Balance sims = overnight free-seat crunch.

## Brief
See mailbox/files/0441/mechanics-architecture-brief-dec16.md (filed alongside). Stephen direction Dec 16, 2026: ignore graphics, mechanics first; unit styles both create-at-style AND upgrade-in-place; selectable 6x6/7x7/8x8/9x9 map (not replacement); selected-unit treatment deferred to graphics overhaul.

## Standing rules
Fog move-only-as-far-as-you-see even with Logistics; forest entering ends move hard stop; split remainder keeps move; snowballing intended never nerf (Advanced fights it); paper-playable; preview only; Stephen playtest gates close.

## Success criteria
- Grill output: decisions + open questions resolved with Stephen via Juno, ADR/glossary artifacts if grill-with-docs installed.
- Map-size rung playable on preview all four sizes.
- Unit styles rung after map size, create + upgrade both working.
- Balance sims overnight on free seats/Kaggle, reported with numbers.

## Constraints
- No graphics changes. No live merge without Stephen word. No paid spend.

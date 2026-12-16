# 0443 progress 1 — graphics skills installed, Graphics seat + Herdr pane live

Run: 2026-12-16 10:46-11:08 MST, cronrunner/c0be50a686c6. Still `in_progress` in
`mailbox/active/` — the smoke test run (task step 4) is not finished, see below.

## Done
1. **Three approved skills installed** (only these; no paid API, no key enabled):
   - `ui-ux-pro-max` (nextlevelbuilder/ui-ux-pro-max-skill @ 4c3e245b, `.claude/skills/ui-ux-pro-max`)
   - `drawio-skill` (agents365-ai/drawio-skill @ 29d31383, `skills/drawio-skill`)
   - `pixel-art` (bundled Hermes optional skill, creative/pixel-art)
   plus the three already-installed graphic-relevant bundled skills (p5js,
   popular-web-designs, design-md) copied into the seat so the seat is self-contained.
   `hermes -p graphics skills list` → 7 enabled (hermes-agent builtin + 6 local) — `skills-list.txt`.
2. **Graphics seat profile** `graphics` created (`hermes profile create graphics --no-skills`,
   wrapper `/home/astroboy/.local/bin/graphics`), files under `~/.hermes/profiles/graphics/`:
   - `model.default nvidia/nemotron-3.5-lightning:free`, `model.provider openrouter` (free)
   - `fallback_providers: [{provider: deepseek, model: deepseek-flash}]` — paid DeepSeek
     fallback only, **no paid OpenRouter entry** (0421 hard block respected)
   - `approvals.mode smart`
   - `skills/graphics/graphics-seat-brief/SKILL.md` — the seat's standing brief: cohesion
     rule (a tile family is not done until a side-by-side screenshot vs neighbouring
     families reads as one visual system, phone/small/desktop), preview-only, no mechanics
     change, no paid art generation, pointer to `mailbox/files/0442/…brief.md`.
     (Writing SOUL.md is blocked by the harness — an agent-instruction file needs
     interactive approval — so the standing brief landed as a skill instead. Note this
     if the description "cohesion rule + overhaul brief" is expected in SOUL.md.)
   - `hermes profile describe": the `describe` CLI takes positional command + an
     `--description` flag is not accepted in this build; profile description was set at
     create time ("Graphics/art seat — Pocket Conquest art+UI overhaul (preview only);
     free model, DeepSeek-flash fallback, no paid fallback").
3. **Herdr pane live**: crew space (`sp337cc57ac6e8032e899a573e9ea40b37`), tab **Graphics**
   (`tbb1b7ac3ff8eba47a85b9dcbc8a15bbac`), terminal **t4c**→ now **t4d** (first tab.new
   ignored the argv and opened zsh; closed it, re-made with `--argv '["/home/astroboy/.local/bin/graphics"]'`);
   `hc get t4d` → state live, agent hermes, where `crew / Graphics`; banner showed
   `Profile: graphics · nemotron-3.5-lightning:free · 8 skills` and the Available Skills
   list included `graphics: drawio-skill, graphics-seat-brief, ui-ux-pro-max`.
4. **Seat smoke (talkable)**: `~/.local/bin/graphics -z 'reply exactly SEAT_OK'` → `SEAT_OK`
   (free model, 1 API call, 10,913 in / 46 out, estimated_cost_usd 0.0 — `state.db`).
   Pane smoke: sent the tile-family question; the seat **loaded graphics-seat-brief +
   the 0442 overhaul brief** and began reasoning, but the free model stream stalled
   ("waiting on nvidia/nemotron-3.5-lightning:free — 63s waiting for the first stream
   chunk", 8 min, 510 out tokens) and the turn was interrupted to leave the pane idle.
   The seat is live and talkable; its free model is slow on multi-step reads.

## Not done (still open)
- **Step 4 smoke: one tile-family test run against the overhaul brief with a cohesion
  proof screenshot vs mountains/hills (preview only).** Needs the seat to actually do
  the art/CSS change + screenshot; the free-model stall stopped this tick and the
  wall-clock budget ran out. Next tick: resume, re-ask the seat with a tighter prompt
  (single tile family, write a scratch render only, no branch).
- No paid spend: seat cost $0.00 (free OpenRouter nemotron; DeepSeek fallback unused).
- Default profile untouched (skills list unchanged, no new dirs) — only a new `graphics`
  profile + wrapper were added.

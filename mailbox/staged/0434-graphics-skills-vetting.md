---
task_id: "0434"
status: staged
iteration: 2
expect-reply-within: 24h
proof:
  branch: none
  sha: none
  run: none
  run_reason: >-
    Read-only vetting task: no repository file changed and nothing installed
    (files: []). Enumerated .github/workflows/ (android-build.yml,
    android-companion-v0.yml, backend.yml, detection-sim.yml, platformio.yml,
    website-check.yml): none validates a mailbox reply or a vetting report;
    website-check.yml triggers on push to [main, hermes/0068-, 0070-, 0093-]
    branches and lints website HTML, so the staging push to main starts it and
    it is unrelated to this work.
  files: []
  evidence:
    - mailbox/files/0434/vetting-report.md
    - mailbox/files/0434/installed-inventory.tsv
    - mailbox/files/0434/optional-skills.tsv
    - mailbox/files/0434/external-repos.tsv
    - mailbox/files/0434/validator-drawio.log
    - mailbox/files/0434/validator-uiuxpromax-data.log
    - mailbox/files/0434/validator-uiuxpromax-tests.log
    - mailbox/files/0434/commands.txt
  clones:
    - agents365-ai/drawio-skill @ 29d31383a52a0b0093455e20690a77fb15d77bcb
    - nextlevelbuilder/ui-ux-pro-max-skill @ 4c3e245ba35b05be63768977a7e185acb95d77d4
    - nexu-io/open-design @ a23b2a34d55db8ffc1159d877993c630c1f55f5f
    - black-forest-labs/skills @ 8907d515b0ac270a988ec7a239add81ee13d6cba
  saved_at: "2026-12-16T15:56Z"
cost:
  model: deepseek-flash
  api_calls: 118
  input_tokens: 163208
  input_cache_hit_tokens: 14689792
  input_cache_miss_tokens: 163208
  output_tokens: 48503
  total_tokens: 14901503
  search_requests: 9
  rate_window: off-peak
  rates_used: "$0.15/M input miss, $0.003/M input hit, $0.60/M output + $0.00075/search — DeepSeek off-peak; usage snapshot 2026-12-16T15:56Z from ~/.hermes/profiles/cronrunner/state.db session_model_usage (estimated_cost_usd 0.097652, arithmetic matches); + 9 web_search queries x $0.00075 = 0.00675"
  cost_usd: 0.10440
notes: |-
  0434 GRAPHICS/DESIGN SKILLS VETTING (2026-12-16 08:00-08:40 MST, iteration 2).
  RESUME by cronrunner/c0be50a686c6 (worker-A): the task was claimed by worker-B
  (claimed_by: worker-B, no claimed_at/lease_until written by claim_task.sh), whose
  job has been failing on provider stalls; its last tick claimed 0438/0439 and
  never returned to 0434. This tick completed and staged it.

  ZERO INSTALLS: no `hermes skills install`, no pip/npm, nothing copied into any
  Hermes profile. Each external repo was shallow-cloned into scratch
  (~/.hermes/profiles/cronrunner/cache/scratch/0434/clones), read, grepped, and its
  own validators run where one exists. Nothing paid was called or signed up.

  What Stephen's candidates actually are:
  - p5js generative art -> ALREADY INSTALLED (~/.hermes/skills/creative/p5js,
    bundled in hermes-agent/skills/creative/p5js); 0 skill_view calls.
  - popular-web-designs (54 design systems) -> ALREADY INSTALLED; 54 templates,
    0 skill_view calls.
  - design-md -> ALREADY INSTALLED (from bundled optional-skills/creative).
  - Hyperframe -> equals bundled optional `hyperframes` (heygen-com, Apache-2.0,
    node+ffmpeg+npx, all present); not installed.
  - Draw Your Font -> equals bundled optional `draw-your-font` (MIT, node/npx,
    runs locally); not installed.
  - UI UX PRO MAX -> nextlevelbuilder/ui-ux-pro-max-skill @ 4c3e245b (MIT, 164k
    stars); INSTALL candidate.
  - Agents365-ai/drawio-skill @ 29d31383 (MIT, 11.3k stars); INSTALL candidate.
  - open-design -> nexu-io/open-design @ a23b2a34 (Apache-2.0, 112k stars) is a
    3.6 GB pnpm app (171 skills, 116 design systems inside); SKIP as install.
  - black-forest-labs/skills @ 8907d515 (MIT, 154 stars, 10 skills); needs
    BFL_API_KEY, paid (1 credit = $0.01, megapixel pricing); INSTALL-LATER.

  Validators run (all exit 0):
  - drawio-skill: python3 -m unittest discover -s tests -> 300 tests OK
    (skipped=4, the opt-in Electron/draw.io e2e tests) -> validator-drawio.log
  - ui-ux-pro-max: scripts/validate_data.py -> OK: validated 12 domain files,
    23 stack files, and ui-reasoning.csv -> validator-uiuxpromax-data.log;
    python3 -m unittest discover -s scripts/tests -> 296 tests OK ->
    validator-uiuxpromax-tests.log; offline query `search.py "pixel art game
    tile" --domain style` returned the pixel-art style entry.
  - open-design, black-forest-labs: no validators shipped / not run.

  Inventory basis: 124 installed SKILL.md (122 distinct names); 135 bundled
  optional skills (31 creative, only design-md installed); 531 skill_view calls
  across 58 distinct names ever, 47 of 124 installed names viewed, 0 for ANY
  graphics skill. Host: node v26.8.2, npx 11.19.1, ffmpeg, dot, magick, Pillow,
  Playwright chromium cache present; drawio desktop CLI ABSENT; no GPU (AMD
  Lucienne iGPU, 7 GB RAM) -> local ComfyUI not viable; no installed image-gen
  skill and no paid image API key.

  Corner findings: (a) drawio-skill native export needs draw.io desktop CLI >=30,
  which is absent, but core .drawio authoring/validation is stdlib-only and works;
  (b) every candidate SKILL.md description exceeds Hermes' 60-char cap (429/495/
  180 chars) - trim on install, same nit 0435 found; (c) no hardware GPU and no
  image API key means painted asset generation is the seat's real gap - the free
  path is p5js/pixel-art procedural art; paid FLUX is a Stephen decision.

  Installation needs Stephen's approval (per the task), so nothing was installed.
claimed_by: "worker-B"
---

# 0434 — Graphics/design skills vetting: what Hermes has, what to add, and the Graphics seat

**Summary.** Zero installs (as the task requires). Three of Stephen's candidates are
**already installed** (`p5js`, `popular-web-designs`, `design-md`) and two more are already
bundled-optional under different names (`hyperframes` = "Hyperframe", `draw-your-font` =
"Draw Your Font"). Two external packs earn an **install**: `nextlevelbuilder/ui-ux-pro-max`
(MIT, 164k★, 296 tests + data validation PASS, offline search of 80 styles / 194 palettes /
141 UX rules) and `Agents365-ai/drawio-skill` (MIT, 11.3k★, 300 tests PASS, stdlib-only
editable `.drawio` architecture diagrams). `nexu-io/open-design` is a 3.6 GB pnpm app —
skip as an install; `black-forest-labs/skills` is good FLUX guidance but needs a paid
`BFL_API_KEY`.

Full report with every measurement: `mailbox/files/0434/vetting-report.md`. Evidence:
`installed-inventory.tsv`, `optional-skills.tsv`, `external-repos.tsv`,
`validator-*.log`, `commands.txt` in the same directory.

## What the task's candidates turn out to be

| Candidate (Stephen) | Actually | State on this host | Verdict |
|---|---|---|---|
| p5js generative art | `skills/creative/p5js` (MIT, p5.js 1.11.3 via CDN, optional Puppeteer export) | **installed** (204 KB, 17 files) | already installed — use it |
| popular-web-designs (54 design systems) | `skills/creative/popular-web-designs` (MIT, 54 templates, offline) | **installed** (956 KB) | already installed — use it |
| design-md | bundled `optional-skills/creative/design-md` (MIT, `npx @google/design.md`) | **installed** | already installed |
| Agents365-ai/drawio-skill | 11.3k★ MIT; `skills/drawio-skill` = 1.9 MB, 46 .py; stdlib core; draw.io CLI only for raster export | not installed | **install** |
| UI UX PRO MAX | `nextlevelbuilder/ui-ux-pro-max-skill` 164k★ MIT; `ui-ux-pro-max` skill 4.6 MB; offline Python search; 296 tests PASS | not installed | **install** |
| open-design | `nexu-io/open-design` 112k★ Apache-2.0; 3.6 GB pnpm app (171 skills / 116 design systems inside) | not installed | **skip as install** |
| black-forest-labs/skills (FLUX) | 10 skills, MIT, 154★; requires `BFL_API_KEY`; paid (1 credit = $0.01) | not installed, no key | **install-later (paid)** |
| Hyperframe | bundled optional `hyperframes` (heygen-com, Apache-2.0; node+ffmpeg+npx present) | not installed | install-later |
| Draw Your Font | bundled optional `draw-your-font` (MIT, node/npx, local only) | not installed | install-later |

## Installed graphics inventory — and nobody has opened any of them

- 124 installed SKILL.md / 122 distinct names; 135 bundled optional (31 creative).
- 531 `skill_view` calls ever, 58 distinct names, 47 of 124 installed names viewed.
- **All graphics-related installed skills have 0 views** (`p5js`, `popular-web-designs`,
  `design-md`, `claude-design`, `architecture-diagram`, `baoyu-infographic`, …).
- No installed image-generation skill. Host has **no GPU** (AMD Lucienne iGPU, 7 GB RAM),
  so local ComfyUI is not viable; no image API key exists on this host.
- Present tooling: node v26.8.2, npx 11.19.1, ffmpeg, Graphviz `dot`, `magick`, Pillow,
  Playwright chromium 1243. **Absent: draw.io desktop CLI.**

## Ranked list (install / install-later / skip)

| # | Source | Rank | Why |
|---|---|---|---|
| 1 | `nextlevelbuilder/ui-ux-pro-max-skill` @ 4c3e245b — `ui-ux-pro-max` dir only | **install** | MIT, 164k★; offline Python search over 80 styles (51 active), 194 palettes, 74 font pairings, 141 UX guidelines, 105 icons, 20 GSAP presets, 25 chart types, 23 stacks; `validate_data.py` OK; 296 tests OK; no key/network |
| 2 | `Agents365-ai/drawio-skill` @ 29d31383 — `skills/drawio-skill` dir only | **install** | MIT, 11.3k★; editable .drawio architecture/ERD/sequence/BPMN diagrams, code/IaC/SQL/OpenAPI importers, whiteboard-photo→diagram; 300 tests OK; stdlib core offline (draw.io CLI absent = no raster export yet) |
| 3 | bundled optional `pixel-art` | **install** | MIT, era palettes (NES/Game Boy/PICO-8), Pillow present; closest bundled skill to tile/sprite work |
| 4 | `p5js` (installed) | already installed | generative/canvas art, shaders, 3D; 0 views |
| 5 | `popular-web-designs` (installed) | already installed | 54 design systems as offline templates |
| 6 | `design-md` (installed) | already installed | DESIGN.md token spec + WCAG lint CLI |
| 7 | `claude-design` (installed) | already installed | design process/taste for one-off HTML artifacts |
| 8 | bundled `sketch`, `excalidraw`, `draw-your-font`, `hyperframes` | install-later | mockups / hand-drawn diagrams / fonts / motion video; zero-dep or npx, no keys |
| 9 | bundled `archify`, `anatomy`, `system-atlas`, `concept-diagrams`, `tldraw-offline` | install-later | diagram/visual explainers (Node-only) |
| 10 | `black-forest-labs/skills` @ 8907d515 | install-later (paid) | FLUX prompting/API skills; needs `BFL_API_KEY`; paid per image |
| 11 | bundled `comfyui` | skip (now) | needs local GPU (none) or paid Comfy Cloud |
| 12 | `nexu-io/open-design` @ a23b2a34 | skip as install | 3.6 GB pnpm app; cherry-pick source only (Apache-2.0 NOTICE) |

**Risks/costs:** zero installs, zero paid calls. Licences: MIT for every recommended
source except hyperframes (Apache-2.0) and open-design (Apache-2.0, NOTICE if copied).
Paid dependencies flagged: BFL API, ComfyUI Cloud, OpenDesign Cloud — none keyed here.
Compat nit: all candidate SKILL.md descriptions exceed Hermes' 60-char cap
(drawio-skill 429, ui-ux-pro-max 495, bfl-api 180) — trim on install.

## Proposed Graphics seat composition

1. **Profile** `graphics` — `hermes profile create graphics --no-skills`, `.no-bundled-skills`
   marker, wrapper `~/.local/bin/graphics` (0429 pattern). No such profile exists yet.
2. **Model** — free first (as 0435); the seat must *see* images for tile/sprite review
   (deepseek-flash accepts images; a free OpenRouter vision model is the alternative).
   Stephen picks; verify a model live with a probe before creating the profile. No paid
   fallback_model.
3. **Skills (~10 + core)** — new `graphics-seat-charter` (owns tile art, sprites, UI/design
   systems, diagrams, image generation; evidence rule: measure contrast/cohesion; no installs
   or paid API without Stephen); `ui-ux-pro-max`, `drawio-skill`, `pixel-art`, `p5js`,
   `popular-web-designs`, `design-md`, `claude-design`, `sketch`, `excalidraw`; shared core
   `hermes-agent`, `github`.
4. **Herdr pane** — one visible tab named `Graphics` in the crew space (`herdr-app do
   tab.new --name Graphics --space sp337cc57ac6e8032e899a573e9ea40b37 --argv
   '["/home/astroboy/.local/bin/graphics"]' --focus false`), per 0430 standing rule.
5. **First smoke task** — "painted forest tile cohesion review": audit the 0424 forest tile /
   0404 terrain art against a measured palette, deliver a 1-page cohesion report with
   measured contrast ratios and 2 alternative palettes, no paid API. That is the 0424
   "nobody's job" failure the seat exists to close.

Install list needs Stephen's approval; nothing was installed.

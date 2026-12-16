# 0434 — Graphics/design skills vetting report

Date: 2026-12-16 (08:00–08:40 MST), worker `cronrunner/c0be50a686c6` (DeepSeek).
Scope: read-only vetting of the graphics-seat candidates Stephen named, plus what Hermes
already has installed / bundled. **Zero installs**: no `hermes skills install`, no pip/npm,
nothing copied into any Hermes profile. All four external repos were shallow-cloned into
scratch (`~/.hermes/profiles/cronrunner/cache/scratch/0434/clones`), read, grepped, and
their own validators run where one exists.

Evidence in this directory:
`installed-inventory.tsv` (124 installed SKILL.md), `optional-skills.tsv` (135 bundled
optional), `external-repos.tsv` (repo metadata + clone SHAs), `validator-drawio.log`
(300 tests), `validator-uiuxpromax-data.log`, `validator-uiuxpromax-tests.log` (296 tests),
`commands.txt` (every command run).

## 1. What Hermes already has (default profile)

Inventory basis: `~/.hermes/skills` **124 SKILL.md / 122 distinct names**; bundled
`~/.hermes/hermes-agent/optional-skills` **135 names** (31 in `creative/`). `skill_view`
counts come from both state.db files (531 calls, 58 distinct names ever viewed; 47 of 124
installed names viewed at least once). **Every graphics-relevant installed skill has 0
`skill_view` calls** (see `installed-inventory.tsv`).

Graphics-related installed skills (default profile):

| Skill | What it does | files | size | skill_view |
|---|---|---|---|---|
| `p5js` | p5.js sketches: gen art, shaders, interactive, 3D | 17 | 204 KB | 0 |
| `popular-web-designs` | 54 real design systems (Stripe, Linear, Vercel) as HTML/CSS | 55 | 956 KB | 0 |
| `design-md` | Author/validate/export Google's DESIGN.md token spec files | 2 | 16 KB | 0 |
| `claude-design` | Design one-off HTML artifacts (landing, deck, prototype) | 1 | 28 KB | 0 |
| `architecture-diagram` | Dark-themed SVG architecture/cloud/infra diagrams as HTML | 2 | 24 KB | 0 |
| `baoyu-infographic` | Infographics: 21 layouts × 21 styles | — | — | 0 |
| `ascii-video`, `manim-video`, `humanizer`, `songwriting-and-ai-music` | creative utilities | — | — | 0 |

Bundled `optional-skills/creative/` **not installed** in the default profile (only
`design-md` is installed): `pixel-art`, `excalidraw`, `sketch`, `draw-your-font`,
`hyperframes`, `archify`, `anatomy`, `system-atlas`, `concept-diagrams`, `comfyui`,
`auteur`, `impeccable`, `tldraw-offline`, `baoyu-comic`, `baoyu-article-illustrator`,
`dream-loop`, `ip-as-logo`, `mono-color`, `meme-generation`, `pretext`, `brag`,
`brag-slim`, `ai-presenter-video`, `creative-ideation`, `kanban-video-orchestrator`,
`social-media-content-calendar`, `unreal-mcp`, `heartmula`, `simple-english`,
`ascii-art`.

**No installed image-generation skill exists.** Host has **no GPU** (`nvidia-smi` absent;
`lspci` = AMD/ATI Lucienne iGPU; 7 GB RAM) → local ComfyUI is not viable; image generation
would need a cloud/paid API. Host does have `node` v26.8.2, `npx` 11.19.1, `ffmpeg`, `dot`
(Graphviz), `magick`, Pillow (13.0.0 worker python / 12.3.0 `/usr/bin/python3`), and a
Playwright chromium cache (`chromium-1243`, `chromium_headless_shell-1243`); **no `drawio`
desktop CLI**.

## 2. Candidate by candidate

### 2.1 p5js generative art — ALREADY INSTALLED (bundled `skills/creative/p5js`)
- `~/.hermes/skills/creative/p5js` (and bundled in `hermes-agent/skills/creative/p5js`),
  MIT, author SHL0MS/Hermes. Single self-contained HTML per project; p5.js 1.11.3 +
  p5.sound from CDN (no build step). Optional headless export: Node + Puppeteer
  (`scripts/export-frames.js`, `scripts/render.sh`, ffmpeg).
- Network: CDN only at render time; no API key, no cost. Validator: none shipped;
  `scripts/setup.sh` is a dependency check.
- Pertinence: procedural/generative art — tile-pattern experiments, background/atmosphere
  passes, data-viz for dashboards; not sprite-level tile art (pixel-art/pixel tools are
  better) and cannot generate painted-style tiles.
- Verdict: **already installed — no action** (0 views; enable on the seat).

### 2.2 popular-web-designs (54 design systems) — ALREADY INSTALLED (bundled)
- `~/.hermes/skills/creative/popular-web-designs`, MIT, 54 templates under
  `templates/<site>.md` (55 files, 956 KB); load a template with `skill_view(file_path=...)`.
- Offline markdown; no scripts, no network, no key.
- Pertinence: nordtronics site/branding; the style-vocabulary half of UI work
  (pair with `claude-design` for process).
- Verdict: **already installed — no action**.

### 2.3 design-md — ALREADY INSTALLED (from bundled optional)
- `~/.hermes/skills/creative/design-md`, MIT; formal DESIGN.md token spec; upstream
  `google-labs-code/design.md`. CLI `npx @google/design.md` for lint/WCAG/diff/export
  (npx available; CLI not pre-fetched).
- Pertinence: a machine-readable design contract for the graphics seat / site tokens.
- Verdict: **already installed — no action**.

### 2.4 Agents365-ai/drawio-skill — INSTALL candidate
- Clone `29d31383a52a0b0093455e20690a77fb15d77bcb`; MIT; 11,305★; pushed 2026-12-13;
  active (v3.5.0).
- Skill surface: `skills/drawio-skill/` — 1.9 MB, 110 files, 46 Python scripts. The repo
  root (9.4 MB) also holds docs/assets/examples/tests; install only the skill subdirectory.
- Runtime: core (`diagramctl.py doctor/build/sync/views/query/test/review/whatif/story/
  publish/transform`) is Python 3 stdlib only, offline. **Native export needs the draw.io
  desktop CLI ≥30 — absent on this host** (`which drawio` empty); Graphviz `dot` is present
  and optional. Optional MCP server `scripts/diagramctl_mcp.py`.
- Network: none at rest; skill metadata allows WebFetch.
- Validator: `python3 -m unittest discover -s tests -q` → **300 tests OK (skipped=4)**
  in 10.0 s (skips are the opt-in Electron/draw.io e2e tests; deterministic suite passes).
- Pertinence: editable `.drawio` architecture/ERD/sequence/BPMN/network/swimlane diagrams,
  whiteboard-photo → editable diagram (`raster2drawio.py`), code/IaC/SQL/OpenAPI importers,
  CI architecture rules — strong for nordtronics docs (backend, firmware, PCB block
  diagrams). Less relevant to tile/sprite art.
- Verdict: **install** (copy `skills/drawio-skill/` only).

### 2.5 nextlevelbuilder/ui-ux-pro-max-skill ("UI UX PRO MAX") — INSTALL candidate
- Clone `4c3e245ba35b05be63768977a7e185acb95d77d4`; MIT; **164,423★**; pushed 2026-12-16.
- Repo is a 32 MB app (cli/gallery/screenshots/docs); the skill lives at
  `.claude/skills/ui-ux-pro-max/` (4.6 MB, 7 skills in `.claude/skills/`:
  `ui-ux-pro-max`, `ui-styling` 5.8 MB, `design-system`, `design`, `brand`, `banner-design`,
  `slides`). Install `ui-ux-pro-max` (optionally `design-system`) only.
- Runtime: `python3 scripts/search.py "<query>" --domain <domain>` — Python stdlib, no
  dependencies, offline CSV data: 80 searchable styles (51 active), 194 product palettes,
  74 font pairings, 141 UX guidelines, 105 icons, 20 GSAP presets, 25 chart types,
  23 stacks.
- Validators: `scripts/validate_data.py` → `OK: validated 12 domain files, 23 stack files,
  and ui-reasoning.csv`; `python3 -m unittest discover -s scripts/tests -q` → **296 tests
  OK** (18.5 s). Sample query `"pixel art game tile" --domain style` returned the
  `pixel-art` style entry offline.
- Network: none; no API key; no cost.
- Pertinence: design taste + palettes/typography/UX rules for Pocket Conquest screens and
  the nordtronics site — directly the "art cohesion" gap (palette + font pairing choices,
  contrast/accessibility rules).
- Verdict: **install** (`ui-ux-pro-max` dir only; skip the app).

### 2.6 nexu-io/open-design ("open-design") — SKIP as install (cherry-pick source only)
- Clone `a23b2a34d55db8ffc1159d877993c630c1f55f5f`; Apache-2.0; 112,442★; pushed
  2026-12-16; GitHub reports repo size ~3.6 GB (shallow clone 524 MB).
- It is an **application**: pnpm workspace (`packageManager pnpm@10.33.2`), daemon,
  apps/, cloud/BYOK proxy, Figma plugin, e2e. It does contain 171 `skills/` dirs,
  116 `design-systems/`, and many `design-templates/` — but as data for its daemon.
- No validator run (not a skills package; needs pnpm install to build).
- Pertinence: too heavy to install as a skill; its `skills/` dir duplicates things already
  available (design-md, algorithmic-art, ui-ux-pro-max, etc.). If a single template is
  wanted later, cherry-pick it with the Apache-2.0 NOTICE.
- Verdict: **skip as install**.

### 2.7 black-forest-labs/skills ("FLUX prompting/API") — INSTALL-LATER (paid key required)
- Clone `8907d515b0ac270a988ec7a239add81ee13d6cba`; MIT; 154★; pushed 2026-09-09;
  404 KB, 10 skills (`flux-image-best-practices`, `bfl-api`, `flux-3-video` router + 7
  `flux-3-*` specialists).
- Runtime: markdown + curl/Python/TS examples calling the BFL API. **Requires
  `BFL_API_KEY`; paid**: 1 credit = $0.01, megapixel-based FLUX.2 pricing, FLUX.3 video
  endpoints; result URLs expire in 10 min. No key on host; no signup done.
- Validators: none shipped.
- Pertinence: text-to-image/video prompting craft for real painted asset generation — the
  capability the seat lacks locally — but only if Stephen funds a BFL key.
- Verdict: **install-later (blocked on paid key)**; the prompting guidance
  (`flux-image-best-practices`) is useful reading even without a key.

### 2.8 Hyperframe → bundled optional `hyperframes`
- `optional-skills/creative/hyperframes` (upstream `heygen-com/hyperframes`, author
  heygen-com, Apache-2.0). Prerequisites `node`, `ffmpeg`, `npx` — all present.
  CLI `npx hyperframes init/lint/preview/render/doctor`; HTML compositions → MP4/WebM.
- Not installed in the default profile. No validator run.
- Pertinence: motion/explainer video (demo reels, launch films) — not tile art.
- Verdict: **install-later** (only if the seat does motion).

### 2.9 Draw Your Font → bundled optional `draw-your-font`
- `optional-skills/creative/draw-your-font` (MIT; author Danilo Znamerovszky; ported by
  Hermes). `required_commands: [node, npx]`; pinned CLI `npx -y draw-your-font@0.1.0`,
  runs locally (handwriting photo → TTF/woff). Not installed. No validator run.
- Pertinence: niche brand typography; not needed for the first smoke task.
- Verdict: **install-later**.

### 2.10 Extra bundled graphics candidates (not named by Stephen, worth adding to the list)
- **`pixel-art`** (dodo-reach, MIT, v2.0.0) — pixel art with era palettes (NES, Game Boy,
  PICO-8); needs Pillow (present). Closest bundled skill to Pocket Conquest tile/sprite
  work. **Install.**
- **`sketch`** — throwaway HTML mockups, 2–3 variants (adapted GSD; MIT): design
  exploration. Install-later.
- **`excalidraw`** — hand-drawn Excalidraw JSON diagrams (dependencies: []); optional upload
  needs `cryptography` (present). Install-later.
- `archify`, `anatomy`, `system-atlas`, `concept-diagrams`, `tldraw-offline` — diagram/visual
  explainers, mostly Node-only (anatomy needs a browser; Playwright chromium cache present).
  Install-later / as needed.
- `comfyui` — local or Comfy Cloud diffusion; prerequisite is a GPU or a cloud key. **Skip
  for now** (no GPU here; cloud paid).
- `auteur`, `impeccable`, `dream-loop`, `ip-as-logo`, `mono-color`, `meme-generation`,
  `baoyu-comic`, `baoyu-article-illustrator` — design/illustration extras; install-later or
  skip per seat scope.

## 3. Ranked list

| # | Source | Rank | Why |
|---|---|---|---|
| 1 | `nextlevelbuilder/ui-ux-pro-max-skill` @ 4c3e245b — `ui-ux-pro-max` dir | **install** | MIT, 164k★; offline searchable styles/palettes/UX rules; 296 tests + data validation PASS; stdlib only; no network/key |
| 2 | `Agents365-ai/drawio-skill` @ 29d31383 — `skills/drawio-skill` dir | **install** | MIT, 11.3k★; editable .drawio architecture diagrams + importers; stdlib core; 300 tests PASS; needs draw.io CLI only for raster export (absent) |
| 3 | bundled optional `pixel-art` | **install** | MIT; era palettes (NES/GB/PICO-8); Pillow present; closest match to tile/sprite art |
| 4 | `p5js` (installed) | already installed | generative/canvas art; 0 views — use it |
| 5 | `popular-web-designs` (installed) | already installed | 54 design systems as offline templates |
| 6 | `design-md` (installed) | already installed | DESIGN.md token spec + WCAG lint |
| 7 | `claude-design` (installed) | already installed | one-off HTML artifact design process |
| 8 | bundled `sketch`, `excalidraw`, `draw-your-font`, `hyperframes` | install-later | mockups / diagrams / font / video; zero-dep or npx, no keys |
| 9 | bundled `archify`, `anatomy`, `system-atlas`, `concept-diagrams`, `tldraw-offline` | install-later | diagram/visual explainers; Node only |
| 10 | `black-forest-labs/skills` @ 8907d515 | install-later (paid) | FLUX prompting/API; needs BFL_API_KEY; paid per-image |
| 11 | `comfyui` (bundled) | skip (now) | needs local GPU (none) or paid Comfy Cloud |
| 12 | `nexu-io/open-design` @ a23b2a34 | skip as install | 3.6 GB pnpm app; 171 skills; cherry-pick source only (Apache-2.0 NOTICE) |

Compat nit: every candidate SKILL.md description exceeds Hermes' 60-char description cap
(drawio-skill 429 chars, bfl-api 180, ui-ux-pro-max 495) — trim on install, same finding
as 0435.

## 4. Proposed Graphics seat composition

1. **Profile** `graphics` — `hermes profile create graphics --no-skills`,
   `.no-bundled-skills` marker, wrapper `~/.local/bin/graphics` (0429 pattern). No such
   profile exists yet (`~/.hermes/profiles` = cronrunner, jobsearch, security-officer, tim).
2. **Model** — free first, as 0435 proposed; the seat must *see* images for tile/sprite
   review (deepseek-flash accepts images; a free OpenRouter vision model is the alternative).
   Stephen picks; verify the model live with a probe before creating the profile. No paid
   fallback_model.
3. **Skills (about 10 + shared core)** — `graphics-seat-charter` (new, self-written: owns
   tile art, sprites, UI/design systems, diagrams, image generation; evidence rule —
   measure contrast/cohesion, no installs or paid API without Stephen), `ui-ux-pro-max`,
   `drawio-skill`, `pixel-art`, `p5js`, `popular-web-designs`, `design-md`,
   `claude-design`, `sketch`, `excalidraw`; shared core `hermes-agent`, `github`.
4. **Herdr pane** — one visible tab named `Graphics` in the crew space
   (`herdr-app do tab.new --name Graphics --space sp337cc57ac6e8032e899a573e9ea40b37
   --argv '["/home/astroboy/.local/bin/graphics"]' --focus false`), per 0430 standing rule.
5. **First smoke task** — "painted forest tile cohesion review" variant: review the 0424
   forest tile / 0404 terrain art against a measured palette, produce a 1-page cohesion
   audit with measured contrast ratios and 2 alternative palettes, no paid API. This is
   exactly the 0424 "nobody's job" failure the seat exists to fix.

## 5. Risks and costs

- **No installs, no paid calls, no paid signups** this run; nothing written outside
  this task's evidence dir and the scratch clones.
- Licences: MIT for drawio-skill, ui-ux-pro-max, black-forest-labs, p5js, popular-web-designs,
  design-md, pixel-art; Apache-2.0 for hyperframes and open-design (NOTICE if copied).
- Paid dependencies to flag: BFL API (`BFL_API_KEY`); ComfyUI Cloud; OpenDesign Cloud.
  None has a key on this host.
- draw.io native export unavailable until the desktop CLI is installed (apt/rpm or AppImage;
  the skill's core authoring/validation works without it).
- Large skills: ui-ux-pro-max 4.6 MB, ui-styling 5.8 MB; recommend only `ui-ux-pro-max`
  (and optionally `design-system`).
- Third-party content quality: ui-ux-pro-max is a widely-used community pack (164k★) but
  its data is its own; we did not audit every CSV row beyond its validator + tests.

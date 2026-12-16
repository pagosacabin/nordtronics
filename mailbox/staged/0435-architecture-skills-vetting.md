---
task_id: "0435"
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
    branches only and lints website HTML, so the staging push to main starts it
    and it is unrelated to this work.
  files: []
  evidence:
    - mailbox/files/0435/vetting-report.md
    - mailbox/files/0435/builtin-inventory.tsv
    - mailbox/files/0435/external-repos.tsv
    - mailbox/files/0435/validator-addyosmani.log
    - mailbox/files/0435/validator-nix2828.log
    - mailbox/files/0435/validator-int2t05.log
    - mailbox/files/0435/validator-mcbridedm.log
    - mailbox/files/0435/validator-ormus.log
    - mailbox/files/0435/commands.txt
  clones:
    - addyosmani/agent-skills @ 57d90c8b288b6d87787e6451f24af6e095ef4488
    - Nix2828/system-design-skills @ a70772efb956e8c9b78ef5b7538dee00cc3b9263
    - Ormus-Solutions/LibreArch-Claude-Code @ 1cc882ee778796893cb767619b980232999fd035
    - int2t05/engineering-skills @ 8854e902189eb3a1e5541f26d64f1de3ebe8088e
    - mcbridedm/claude-skills @ 1582bed696aa8d933ea056a997991ec0cec415fe
    - obra/superpowers @ 522986dabe61efd8bee711a6ffe30df679cf6195
    - github/spec-kit @ a5f53678faceb3264f7c5ebeb62ef6221eefb652
    - bongrealty/skillcraft @ 1126c16f9f2bb0a659d20500712e26a27548eef6
    - seokjushin/spec-driven-dev-skill @ 83c51e3e22d9cf8de57f46bb17c965d1e6594768
  saved_at: "2026-12-16T14:10:00Z"
cost:
  model: deepseek-flash
  provider: deepseek
  api_calls: 62
  input_tokens: 121666
  input_cache_hit_tokens: 6336256
  input_cache_miss_tokens: 121666
  output_tokens: 37922
  total_tokens: 6495844
  search_requests: 12
  rate_window: off-peak
  rates_used: "$0.15/M input miss, $0.003/M input hit, $0.60/M output + $0.00075/search — DeepSeek off-peak; usage snapshot 2026-12-16T14:10Z from ~/.hermes/profiles/cronrunner/state.db session_model_usage (estimated_cost_usd 0.060012, arithmetic matches; + 12 web_search queries x $0.00075 = 0.0090)"
  cost_usd: 0.06901
notes: |-
  0435 ARCHITECTURE-SKILLS VETTING (2026-12-16 06:30-07:10 MST, cronrunner/c0be50a686c6,
  iteration 2). ZERO INSTALLS: no `hermes skills install`, no `hermes plugins install`, no
  pip/npm; each repo was cloned --depth 1 into scratch, read, grepped, and its own validator
  run where one exists. Nothing was copied into any Hermes profile or plugin dir.

  Inventory basis: ~/.hermes/skills 124 SKILL.md / 122 distinct names; state.db skill_view
  counts (47 of 122 distinct installed names ever viewed, 75 never); optional-skills/ 142
  bundled-but-not-installed; cronrunner .hub index cache 108,491 entries (1,244 keyword
  matches; registry-only hits named but NOT vet in depth — declared).

  Validators run: addyosmani validate-skills.js PASS (26 skills, 0 err) + validate-reference-
  links.js PASS + validate-commands.js PASS; Nix2828 meta/evals/run_checks.py "all checks
  passed"; int2t05 scripts/validate-skills.sh PASS (48 skills, 0 err); mcbridedm
  scripts/validate.mjs OK; Ormus sync-grok-manifest.py --check PASS (21 plugins) — Ormus's
  only full validator scripts/check.sh was NOT runnable (needs `claude` and `grok` CLIs, both
  absent on host). obra/superpowers node tests not run (need npm install).

  Findings declared:
  - The installed default-profile `addyosmani-agent-skills` wrapper contains ONLY SKILL.md
    (assets/references/scripts dirs are empty); the 30 sub-skills it lists are not on disk.
    The real collection is addyosmani/agent-skills (26 skills, validator PASS).
  - All 9 clones' SKILL.md descriptions exceed Hermes' 60-char description cap (compat nit).
  - 4 repos ship Claude-Code hook JSON/bash (not Hermes hooks; do not copy).
  - seokjushin/spec-driven-dev-skill has NO LICENSE file -> skip.
  - The task's blind-brief path ~/workspace/proactivity/2026-12-15-architecture-seat/
    petfinder-blind-brief.md is unreachable here (~/workspace does not exist) -> declared as
    an open question; no values guessed or used.

  No finding is a blocker; the install list needs Stephen's approval, so nothing was installed.
claimed_by: "cronrunner/c0be50a686c6"
claimed_at: "2026-12-16T13:31:00+00:00"
lease_until: "2026-12-16T15:01:00+00:00"
---

# 0435 — Architecture-skills vetting: built-in inventory, ranked list, seat proposal

**Summary.** Zero installs (as the task requires). Inventoried the installed Hermes profile
(124 SKILL.md / 122 distinct names) plus 142 bundled optional skills and the 108,491-entry
registry index, then read-vetted **9 external repos** (shallow clones; 5 validators run; 4 log
files). Best candidates: **`addyosmani/agent-skills`** (26 skills incl. ADR/spec/plan/idea-refine,
MIT, 125k★, 3 node validators PASS) and **`Nix2828/system-design-skills`** (22 systems-design
building blocks + stdlib BOTEC calculator, MIT, eval suite PASS), plus four zero-dependency
bundled Hermes optional skills (`code-wiki`, `grill-me`, `one-three-one-rule`,
`concept-diagrams`). The default profile's `addyosmani-agent-skills` is a **wrapper only** — its
folder holds just SKILL.md and none of the 30 sub-skills it lists.

Full report: `mailbox/files/0435/vetting-report.md`. Evidence: `builtin-inventory.tsv`,
`external-repos.tsv`, `validator-*.log`, `commands.txt` in the same directory.

## Ranked list

| # | Source | Rank | Why |
|---|---|---|---|
| 1 | `addyosmani/agent-skills` @ 57d90c8b — subset | **install** | `documentation-and-adrs`, `spec-driven-development`, `planning-and-task-breakdown`, `idea-refine`, `doubt-driven-development`, `constraint-driven-development`, `interview-me`, `api-and-interface-design`, `source-driven-development`; MIT; 3 validators PASS; markdown-only skills |
| 2 | `Nix2828/system-design-skills` @ a70772ef — all 22 | **install** | building-block systems design reasoning + `botec.py` stdlib calculator; `meta/evals/run_checks.py` all PASS; MIT |
| 3 | bundled Hermes optional: `code-wiki`, `grill-me`, `one-three-one-rule`, `concept-diagrams` | **install** (already local) | zero deps, official; docs/diagram/decision-brief support |
| 4 | bundled Hermes optional: `system-atlas`, `archify`, `anatomy`, `pr-lens`, `sketch`, `excalidraw` | install-later | diagram/visual; need node/`npx` (excalidraw `pip install`) |
| 5 | `Ormus-Solutions/LibreArch-Claude-Code` @ 1cc882ee — subset | install-later | ADR/pattern templates but Java-enterprise samples; hooks plugin; `check.sh` needs claude+grok CLI (absent) |
| 6 | `mcbridedm/claude-skills` @ 1582bed6 — `architecture-review`, `design-review` | install-later | review gates; needs per-project review profile; `validate.mjs` OK |
| 7 | `obra/superpowers` @ 522986da — 5 skills | install-later | Hermes plugin, 338k★; 4 of its skills already installed (adapted); generic |
| 8 | `int2t05/engineering-skills` @ 8854e902 — 03-design subset | install-later / skip | 48 skills validator PASS; overlaps addyosmani lineage |
| 9 | `github/spec-kit` @ a5f53678 | skip as skills | Python CLI toolkit (`specify-cli`), not a skills package |
| 10 | `bongrealty/skillcraft` @ 1126c16f | skip | marketing pack; "systems-architect" is a web blueprint prompt |
| 11 | `seokjushin/spec-driven-dev-skill` @ 83c51e3e | skip | no LICENSE, stale (2025-12-24) |

## Built-in inventory (installed)

Nothing installed covers ADRs, system design, architecture review or spec/plan authoring. The
architecture-adjacent built-ins (`grilling`, `grill-me`, `research`, `grounded-citations`,
`llm-wiki`, `arxiv`, `architecture-diagram`, `design-md`, `claude-design`, `spike`,
`systematic-debugging`, `codebase-inspection`, `simplify-code`, `hermes-agent-skill-authoring`,
`requesting-code-review`, `test-driven-development`, `tdd`, `code-review`,
`weekly-review-planning`, `meeting-action-items`, `document-to-action-items`,
`addyosmani-agent-skills` wrapper) have **0 `skill_view` calls** except `grilling` (1,
2026-09-22) and `research` (12, 2026-09-22); shared core used: `github` 12, `hermes-agent` 10,
`opencode` 2. Overall 47 of 122 distinct installed names have ever been viewed, 75 never.
Evidence table: `mailbox/files/0435/builtin-inventory.tsv`.

## Proposed Architecture seat composition

1. **Profile** `architecture` — `hermes profile create architecture --no-skills`,
   `.no-bundled-skills`, wrapper `~/.local/bin/architecture` (0429 pattern).
2. **Model** — free first: host caches two free OpenRouter models
   (`nvidia/nemotron-3-ultra-550b-a55b:free`, `nvidia/nemotron-3.5-lightning:free`) and Newton's
   Gemini Flash pool is free; no paid fallback_model (0429 used `deepseek-flash`/`deepseek` with
   no fallback). Stephen picks free vs deepseek-flash.
3. **Skills (~12)**: self-written `architecture-seat-charter` (output shape: problem framing →
   constraints → 2–3 options with trade-offs → recommendation → risks → open questions; evidence
   rule; no leakage of Juno's/Stephen's concepts before its own are staged; no installs/no
   secrets); addyosmani's `documentation-and-adrs`, `spec-driven-development`,
   `planning-and-task-breakdown`, `idea-refine`, `doubt-driven-development`, `interview-me`;
   Nix2828's `requirements-scoping`, `back-of-the-envelope`, `system-design`,
   `service-decomposition`, `architecture-diagram`; bundled `one-three-one-rule`, `code-wiki`,
   `grill-me`; shared core `hermes-agent`, `github`, `model-verification`.
4. **Herdr pane** — one visible tab named `Architecture` in the crew space running
   `~/.local/bin/architecture` (per 0430 standing rule).

## Blind first task (PetFinder) — one reachability gap declared

The brief path in the task, `~/workspace/proactivity/2026-12-15-architecture-seat/petfinder-blind-brief.md`,
**does not exist on this host** (`~/workspace` absent — Juno's local tree, in no branch), so no
values from it were used or guessed. Plan once supplied (or filed in the repo): the seat gets
the competition brief/rubric/rules only; returns 3 concepts × {pitch, why it wins on the metric,
data needs, method, free-Kaggle compute, risks, rubric scorecard}; comparison with Juno's and
Stephen's sets happens only after stage. Their concept files are likewise not present here,
which is consistent with keeping them sealed. Open: file the brief, or ask me to fetch the
public Kaggle PetFinder pages as the brief (not fetched this tick).

**Addendum (same run, after staging).** Juno filed the blind brief on main while this tick was
finishing: `mailbox/files/0435/petfinder-blind-brief.md` (commit cc4053d, 07:41 MST). The
reachability gap is therefore closed — the seat's first task can use that file verbatim; it
contains the competition facts (prize, deadlines, submission, rubric weights 30/30/20/10/10,
no live-site scraping) and the ask (2-3 concepts, scored, one picked). The staged report above
is unchanged; this note only records that the brief now exists in the repo.

## Risks

- MIT on every recommended source; `seokjushin` has NO licence → skip.
- Several repos ship Claude-Code hook JSON/bash (Ormus, addyosmani, int2t05, superpowers) —
  Hermes does not run these; copy SKILL.md folders only.
- All 9 clones' SKILL.md descriptions exceed Hermes' 60-char description cap (same compat nit
  0427 found) — trim on install or accept.
- Small/zero-star repos (Nix2828 0★, Ormus 1★, mcbridedm 0★, int2t05 3★): content-only
  markdown (plus Nix2828's stdlib calculator and Ormus's hooks) — quality risk, not execution risk.
- Not executed: only shallow clones, validators, file reads; no `hermes skills/plugins install`,
  no pip/npm. Registry-only hits (anthropics/knowledge-work-plugins/architecture,
  cursor/plugins/architect, vercel/ai/adr-skill, google/skills/agent-platform-architecture,
  wshobson/agents/architecture-decision-records) were **not** vetted in depth — next-pass list.

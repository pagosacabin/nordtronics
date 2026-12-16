# 0438 — Matt Pocock Skills & Teknium Optional Picks Vetting Report

Date: 2026-12-16
Scope: Read-only vetting of `mattpocock/skills` (full 39-skill set) and Teknium official optional picks (`system-atlas`, `pr-lens`, `ast-grep`) for the Architecture seat, mapped against Hermes built-ins and the 0435 candidate list.
**Zero installs, zero paid APIs, zero repo edits outside `mailbox/files/0438/`, zero commits.**

Evidence tables in this directory:
- [inventory.tsv](file:///home/astroboy/nordtronics/mailbox/files/0438/inventory.tsv) — all 42 skills (39 `mattpocock/skills` + 3 Teknium optional picks) with license, last activity, dependencies, paid-API needs, invocation mode, description length, and security read
- [overlap.tsv](file:///home/astroboy/nordtronics/mailbox/files/0438/overlap.tsv) — 16 functional slots mapped across `mattpocock/skills`, Teknium optional picks, Hermes built-ins, and 0435 candidates, with one-per-slot winners
- [ranking.tsv](file:///home/astroboy/nordtronics/mailbox/files/0438/ranking.tsv) — full 42-row ranked verdict table (`install` / `install-later` / `skip`)

---

## 1. Executive Summary

Vetted `mattpocock/skills` at commit `0cf239c83ccd814b53e8d526dd7bef0e9a49aca3` (pushed `2026-12-16T08:07:36Z`, `MIT` license, 349,266★) plus the three bundled Hermes optional picks from `hermes-agent/optional-skills/` (`system-atlas`, `pr-lens`, `ast-grep`, all `MIT`).

- **Install now for Architecture seat (3 new picks to combine with 0435):**
  1. `mattpocock/skills`: **`codebase-design`** (plus `DEEPENING.md`, `DESIGN-IT-TWICE.md`) — fills a genuine gap not covered by `Nix2828` (distributed infra) or `addyosmani` (API/spec docs): Ousterhout deep-module vocabulary, dependency seam categorization, and parallel Design-It-Twice interface exploration.
  2. `mattpocock/skills`: **`domain-modeling`** (plus `ADR-FORMAT.md`, `GLOSSARY-FORMAT.md`) — owns strict DDD `GLOSSARY.md` (devoid of implementation details) and a sharp 3-condition ADR gate (`hard-to-reverse` + `surprising` + `real trade-off`), complementing `addyosmani/documentation-and-adrs`.
  3. Teknium optional: **`system-atlas`** (upgraded from 0435's `install-later` to **`install`**) — verified `node` v26.8.2 is already on host and `assets/build.mjs` uses Node stdlib only (`node:fs`, `node:path`, `node:url`, zero `npm install` needed). Builds an explorable isometric `atlas.html` + generated `SYSTEM.md` twin + `Q-` question tracking.
- **Key duplicate finding:** Hermes built-ins (`~/.hermes/skills/productivity/grilling` and `grill-me`) were already ported from `mattpocock/skills`, and bundled optional `software-development/grill-me` v2.0.0 already absorbed Pocock's frontier-rounds mechanic alongside phase discipline. **Skip** Pocock's `grilling`, `grill-me`, and `grill-with-docs` (a 1-line wrapper) to avoid triple-installing the same interview primitive.
- **Remaining Teknium optional picks:** **`pr-lens`** belongs on a PR/Review seat (`install-later`; downloads `@coldtea/pr-lens-cli@latest` via `npx` at runtime, has opt-in `prlens.dev` upload + paid LLM `analyze` mode); **`ast-grep`** belongs on a Coding/Refactor seat (`install-later` / **skip** for Architecture; binary absent on host and `/usr/sbin/sg` is `util-linux` `setgroups`).

---

## 2. Inventory & Metadata Summary

### 2.1 `mattpocock/skills` (`0cf239c83ccd814b53e8d526dd7bef0e9a49aca3`)
- **License:** `MIT` (root `LICENSE`, Copyright (c) 2026 Matt Pocock).
- **Last activity:** `2026-12-16T08:07:36Z` (repo `pushed_at` and tip commit).
- **Repo shape:** 236 total files (`60` non-markdown: `package.json`, `package-lock.json`, `LICENSE`, `.gitignore`, `39` `agents/openai.yaml` metadata files, `scripts/link-skills.sh`, `scripts/list-skills.sh`, `scripts/check-frontmatter.mjs`, `scripts/sync-plugin-version.mjs`, `wizard/template.sh`, `diagnosing-bugs/scripts/hitl-loop.template.sh`, `git-guardrails-claude-code/scripts/block-dangerous-git.sh`, `setup-ts-deep-modules/dependency-cruiser.config.cjs`, `.claude-plugin/{marketplace,plugin}.json`).
- **39 `SKILL.md` files across 4 active buckets** (`skills/deprecated/` is empty, 0 skills):
  - `engineering/` (20): `ask-matt`, `code-review`, `codebase-design`, `diagnosing-bugs`, `domain-modeling`, `grill-with-docs`, `implement`, `implement-spec`, `improve-codebase-architecture`, `pr`, `prototype`, `research`, `retro`, `setup-matt-pocock-skills`, `tdd`, `to-spec`, `to-tickets`, `triage`, `wayfinder`, `wizard`
  - `productivity/` (7): `grill-me`, `grilling`, `handoff`, `teach`, `to-questionnaire`, `wait-what`, `writing-for-agents`
  - `in-progress/` (9 beta, excluded from `.claude-plugin/plugin.json`): `claude-handoff`, `ea`, `loop-me`, `perfect-docs`, `setup-ts-deep-modules`, `software-factory`, `writing-beats`, `writing-fragments`, `writing-shape`
  - `misc/` (3 unpromoted): `git-guardrails-claude-code`, `migrate-to-shoehorn`, `scaffold-exercises`
- **Frontmatter & Hermes compatibility:** PyYAML parse of all 39 `SKILL.md` files showed `bad_fm=0`, `dup_names=0`, and **`32/39` descriptions > 60 chars** (compatibility nit with Hermes `skill_manage` 60-char cap — trim on copy if using `skill_manage`, or install via directory copy as in 0435).
- **Paid APIs:** **None required** across all 39 skills (`software-factory` surveys external trackers/runners conceptually; `wizard` helps humans populate project `.env`/`gh secret` only when a project itself uses paid services).

### 2.2 Teknium Official Optional Picks (local `~/.hermes/hermes-agent/optional-skills/`)
| Skill | License | Last local commit | Host prereqs | Paid API needed |
|---|---|---|---|---|
| `creative/system-atlas` | MIT | `2026-12-08` (`f03136bd`) | `node` v26.8.2 present (`0` npm deps; stdlib only) | No |
| `software-development/pr-lens` | MIT | `2026-09-19` (`626bc82f`) | `node` + `npx` 11.19.1 present (fetches `@coldtea/pr-lens-cli@latest` on demand); `gh` 2.97.0 (`< 2.99`, lacks `--attach`) | No for manual `graph.json` (`analyze` subcommand needs user LLM API key) |
| `software-development/ast-grep` | MIT | `2026-11-21` (`ed9b42ff`) | **`ast-grep` binary missing on host** (`/usr/sbin/sg` is `util-linux` `setgroups`); Python 3 stdlib helper | No |

---

## 3. Security Read (0427 / 0435 Pattern)

Mechanical scan across all `236` files in `mattpocock/skills` and all `26` files across `system-atlas` (7), `pr-lens` (5), `ast-grep` (14), followed by manual read of all `39 + 3` `SKILL.md` files and every executable script/template:

- **Symlinks:** `0` symlinks in any of the 4 trees.
- **Prompt injection:** `0` hits for override/exfiltration directives (`ignore previous`, `disregard`, `/etc/passwd`, `~/.ssh`, `base64 | curl`).
- **`curl | sh` / `wget | sh`:** `0` hits across all 4 trees.
- **Credential / secret exposure:** `0` hardcoded secrets. The 7 `GITHUB_TOKEN`/`GH_TOKEN` hits in `mattpocock/skills` are GitHub Actions workflow refs (`.github/workflows/`) and conceptual docs in `skills/in-progress/software-factory/{GIT-HOSTS,TICKET-TRACKERS}.md`.
- **Per-item executable / network caveats inspected:**
  1. `wizard/template.sh` (Pocock): Interactive human setup script using `tput`, browser opener (`xdg-open`/`open`/`wslview`), `write_env` (`umask 077`, `0600` `.env`), and `gh secret set` / `gh variable set`. Safe; not needed on read-only Architecture seat.
  2. `git-guardrails-claude-code/scripts/block-dangerous-git.sh` (Pocock): Safe 25-line Claude Code `PreToolUse` blocker (`jq` + regex on `git push`, `reset --hard`, `clean -f`, `branch -D`); Claude-only hook, skip for Hermes.
  3. `improve-codebase-architecture/HTML-REPORT.md` (Pocock): Loads `cdn.tailwindcss.com` and `cdn.jsdelivr.net/npm/mermaid@11` in browser at view time; safe, though breaks offline/airgapped viewing.
  4. `scripts/link-skills.sh` (Pocock): Maintainer dev symlink installer (`rm -rf` only on non-symlink collisions inside `~/.claude/skills` and `~/.agents/skills`); we do not run or install it.
  5. `diagnosing-bugs/scripts/hitl-loop.template.sh` (Pocock): Benign interactive bash prompt helper.
  6. `system-atlas/assets/{build.mjs,template.html}`: `build.mjs` reads local `data.mjs` + `template.html` and writes `SYSTEM.md` + `atlas.html` locally; `template.html` links one Google Fonts stylesheet (`fonts.googleapis.com`), no third-party JS/telemetry.
  7. `pr-lens` (`SKILL.md` §4b, §6, Pitfalls): **Two data-egress caveats** if misused: `npx @coldtea/pr-lens-cli@latest` fetches an unpinned npm package at runtime, and optional `canvas push` uploads `.pr-lens/drawn.graph.json` to third-party `prlens.dev` returning a write-capability `#w=...` secret URL. Must stay opt-in and never used on private/sealed designs without consent.
  8. `ast-grep` (`install.sh`, `scripts/ast_grep_helper.py`): `ast_grep_helper.py` is 764 lines of clean Python 3 stdlib enforcing dry-run before `--apply`; `install.sh` downloads a pinned `0.45.0` release zip from `github.com/ast-grep/ast-grep` if no package manager succeeds (two `rm -rf "$TMP"` cleanup traps on `mktemp -d` only).

**Overall security verdict:** All `install` candidates (`codebase-design`, `domain-modeling`, `system-atlas`) are clean (no arbitrary shell execution hooks, no credential harvesting, no prompt injection).

---

## 4. Overlap Map vs Hermes Built-ins & 0435 Candidates (One Per Slot)

Full 16-slot matrix in [overlap.tsv](file:///home/astroboy/nordtronics/mailbox/files/0438/overlap.tsv). Key de-duplication decisions:

- **Plan grilling (`grilling` / `grill-me` / `grill-with-docs`):** Built-in `productivity/grilling` and `grill-me` already come from `mattpocock/skills`, and bundled optional `software-development/grill-me` v2.0.0 already merged Pocock's frontier-rounds mechanic with adversarial coverage & verification gates. **Slot winner: bundled optional `grill-me` v2.0.0** (+ 0435 `addyosmani/interview-me` & `doubt-driven-development`). **Skip** Pocock `grilling`, `grill-me`, `grill-with-docs`.
- **Domain glossary & ADRs (`domain-modeling` vs `addyosmani/documentation-and-adrs`):** Complementary sub-slots — `domain-modeling` enforces strict `GLOSSARY.md` hygiene (zero impl details) + 3-bar ADR gate (`docs/adr/`), while `addyosmani/documentation-and-adrs` handles broader tech/architecture docs. Keep **both** on the Architecture seat (and keep `Ormus/adr-patterns` skipped/later).
- **Module-level deep design (`codebase-design` vs `Nix2828` / `addyosmani`):** **Zero overlap.** `Nix2828` covers distributed systems (caches, LBs, sharding, queues); `addyosmani/api-and-interface-design` covers API contracts. `codebase-design` supplies code-module depth, seams, adapters, and Design-It-Twice. **Slot winner: `mattpocock/codebase-design`.**
- **Specs & tickets (`to-spec` / `to-tickets` vs `addyosmani`):** Direct overlap with 0435's `spec-driven-development` + `planning-and-task-breakdown`, and Pocock's versions depend on `setup-matt-pocock-skills` tracker setup. **Slot winner: `addyosmani`** (`to-spec` → `skip`; `to-tickets` → `install-later` only if blocking-DAG tracker issues are desired).
- **Interactive architecture map (`system-atlas` vs `code-wiki` / `concept-diagrams` / `architecture-diagram`):** Distinct roles: `code-wiki` = repo reference docs + Mermaid; `concept-diagrams` = flat educational SVGs; `system-atlas` = interactive isometric map + `SYSTEM.md` + `Q-` tracking. **Slot winner: install all three** (`system-atlas`, `code-wiki`, `concept-diagrams`); retire static `architecture-diagram` from active seat clutter or keep as fallback.
- **Research, spikes, TDD, debugging, review (`research`, `ea`, `prototype`, `tdd`, `diagnosing-bugs`, `code-review`, `pr`):** All duplicate installed Hermes built-ins (`research`, `grounded-citations`, `llm-wiki`, `spike`, `tdd`/`test-driven-development`, `systematic-debugging`, `code-review`/`requesting-code-review`) or belong to Coding/Review seats (`pr-lens`, `ast-grep`, `code-review` → `install-later` on non-Architecture seats).

---

## 5. Combined Ranked List (0438 + 0435 Reconciliation)

See [ranking.tsv](file:///home/astroboy/nordtronics/mailbox/files/0438/ranking.tsv) for all 42 evaluated rows (`3` `install`, `15` `install-later`, `24` `skip`). Combined Architecture-seat approval list integrating 0435 + 0438:

| Priority | Source | Skills | Verdict | Role on Architecture seat |
|---|---|---|---|---|
| 1 | `addyosmani/agent-skills` @ `57d90c8b` (0435) | `documentation-and-adrs`, `spec-driven-development`, `planning-and-task-breakdown`, `idea-refine`, `doubt-driven-development`, `constraint-driven-development`, `interview-me`, `api-and-interface-design`, `source-driven-development` | **install** | Specs, ADRs, planning, interface design, adversarial doubt & discovery |
| 2 | `Nix2828/system-design-skills` @ `a70772ef` (0435) | `requirements-scoping`, `back-of-the-envelope` (`botec.py`), `system-design`, `service-decomposition`, `architecture-diagram` (or all 22) | **install** | Distributed systems reasoning & BOTEC cost/capacity math |
| 3 | `mattpocock/skills` @ `0cf239c8` (0438) | `codebase-design` (+ `DEEPENING.md`, `DESIGN-IT-TWICE.md`), `domain-modeling` (+ `ADR-FORMAT.md`, `GLOSSARY-FORMAT.md`) | **install** | Deep-module seam design, Design-It-Twice, DDD glossary & 3-bar ADRs |
| 4 | Hermes optional (`hermes-agent`) | `grill-me` (v2.0.0), `one-three-one-rule`, `code-wiki`, `concept-diagrams`, **`system-atlas`** (upgraded from 0435 `install-later`) | **install** (local copy) | Frontier-rounds interview, 1-3-1 decision briefs, codebase wiki, SVGs, interactive atlas |
| 5 | `mattpocock/skills` + Hermes optional | `improve-codebase-architecture`, `wayfinder`, `to-tickets`, `software-factory`, `to-questionnaire`, `handoff`, `writing-for-agents`, `retro`, `perfect-docs`; plus non-Arch seats: `pr-lens`, `ast-grep`, `code-review`, `pr`, `diagnosing-bugs`, `wizard` | **install-later** | Multi-session roadmaps, code-health surveys, PR/Review/Coding seats |
| 6 | `mattpocock/skills` duplicates & misc | `grilling`, `grill-me`, `grill-with-docs`, `to-spec`, `research`, `ea`, `prototype`, `tdd`, `implement`, `implement-spec`, `triage`, `setup-matt-pocock-skills`, `ask-matt`, `setup-ts-deep-modules`, `git-guardrails-claude-code`, `claude-handoff`, `loop-me`, `teach`, `wait-what`, `writing-beats`, `writing-fragments`, `writing-shape`, `migrate-to-shoehorn`, `scaffold-exercises` | **skip** | Duplicates built-ins/0435, coding-only, Claude-specific, or off-scope |

---

## 6. Proposed Architecture Seat Composition (Labeled Herdr Pane)

Per standing rule [0430-seat-panes-herdr.md](file:///home/astroboy/nordtronics/mailbox/staged/0430-seat-panes-herdr.md):

1. **Profile & Launcher:** `hermes profile create architecture --no-skills` with `.no-bundled-skills` marker and wrapper `~/.local/bin/architecture`.
2. **Herdr Pane (required at seat creation):** One visible tab in the `crew` Herdr space (`sp337cc57ac6e8032e899a573e9ea40b37`) created via `herdr-app do tab.new --name Architecture --space sp337cc57ac6e8032e899a573e9ea40b37 --folder /home/astroboy --argv '["/home/astroboy/.local/bin/architecture"]' --focus false`, visibly labeled **`Architecture`** (`crew / Architecture`), routed via `hc send` / `hc read`.
3. **Model Policy:** Free-first (`nvidia/nemotron-3-ultra-550b-a55b:free` or `nvidia/nemotron-3.5-lightning:free`, or Newton Gemini Flash free pool, or `deepseek-flash`/`deepseek` per 0429 if Stephen prefers) with `fallback_model` unset (zero paid fallback).
4. **Curated Skill Set (~18 skills total, zero duplicates):**
   - **Self-written charter (1):** `architecture-seat-charter` (fixed output contract: problem framing → constraints → 2–3 options with trade-offs → recommendation → risks → open questions; evidence-citation rule; zero leakage of Juno/Stephen concepts before staging; read-only / no self-installs / no secrets).
   - **0435 `addyosmani` (6–9):** `documentation-and-adrs`, `spec-driven-development`, `planning-and-task-breakdown`, `idea-refine`, `doubt-driven-development`, `interview-me` (plus `constraint-driven-development`, `api-and-interface-design`, `source-driven-development` if full 0435 subset approved).
   - **0435 `Nix2828` (5 core or all 22):** `requirements-scoping`, `back-of-the-envelope`, `system-design`, `service-decomposition`, `architecture-diagram`.
   - **0438 `mattpocock/skills` (2):** `codebase-design`, `domain-modeling`.
   - **Hermes optional (5):** `grill-me` (v2.0.0), `one-three-one-rule`, `code-wiki`, `concept-diagrams`, `system-atlas`.
   - **Shared core (3):** `hermes-agent`, `github`, `model-verification`.

---

## 7. Blind PetFinder Brief Check

Confirmed [mailbox/files/0435/petfinder-blind-brief.md](file:///home/astroboy/nordtronics/mailbox/files/0435/petfinder-blind-brief.md) exists on `main` (commit `cc4053d`, 22 lines). It contains only public PetFinder.my competition facts (prize pool, deadlines, scoring rubric 30/30/20/10/10, no live-site scraping, low/no paid APIs) and the blind 2–3 concept ask, with explicit sealing notice against Juno's and Stephen's concepts. No Juno concepts were sought or read. Once Stephen approves the combined install list and the `Architecture` pane is created, this file is ready to feed verbatim as the seat's first proving task.

---

## 8. Open Approvals & Cost

- **Approvals needed from Stephen:**
  1. Approve combined install list: 0435 (`addyosmani` subset + `Nix2828` + `one-three-one-rule`/`code-wiki`/`concept-diagrams`/`grill-me` v2) + 0438 (`mattpocock/codebase-design`, `mattpocock/domain-modeling`, `optional/system-atlas`).
  2. Confirm `Architecture` seat model (free tier vs `deepseek-flash`, `fallback_model` unset) and authorize creating the profile + `Architecture` Herdr tab.
- **Cost & execution note:** Performed in this session on Gemini 4 Hydrogen (High) with zero paid API calls, zero web searches, zero installs, and zero commits (cloned `mattpocock/skills` `--depth 1` into `/tmp/0438-mattpocock-skills` and read local `~/.hermes/` files).

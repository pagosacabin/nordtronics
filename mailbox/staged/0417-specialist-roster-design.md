---
task_id: "0417"
status: staged
iteration: 2
expect-reply-within: 6h
proof:
  branch: none
  sha: none
  run: none
  run_reason: >-
    Design/inventory only — no repository code changed; the deliverable is this staged reply plus
    the evidence bundle under mailbox/files/0417/. Enumerated .github/workflows/ (android-build.yml,
    android-companion-v0.yml, backend.yml, detection-sim.yml, platformio.yml, website-check.yml):
    no workflow validates a mailbox reply. website-check.yml triggers on push to main with no path
    filter, so the staging push will start it; it lints the website HTML and is unrelated to this
    work (same situation as every prior staged reply on main).
  files: []
  evidence:
    - mailbox/files/0417/README.md
    - mailbox/files/0417/skill-inventory.tsv
    - mailbox/files/0417/external-candidates.tsv
    - mailbox/files/0417/profile-evidence.txt
    - mailbox/files/0417/commands.txt
  saved_at: "2026-12-14T17:45:00Z"
cost:
  model: deepseek-flash
  api_calls: unknown
  input_tokens: unknown
  input_cache_hit_tokens: unknown
  input_cache_miss_tokens: unknown
  output_tokens: unknown
  total_tokens: unknown
  search_requests: 5
  rate_window: off-peak
  rates_used: "n/a — the harness in this cron run does not expose per-call usage objects"
  cost_usd: unknown
notes: |-
  0417 SPECIALIST ROSTER DESIGN (2026-12-14 10:20-10:45 MST, cronrunner/c0be50a686c6, iteration 2).
  Design/inventory only: NO profile created, NO config changed, NO skill installed (as the task
  requires). Deliverable: inventory of the 122 skills installed in the default profile mapped to
  the four archetypes (usage from state.db: 208 skill_view calls, 47 distinct skills viewed, 75
  never viewed), profile mechanics stated from the source + live `hermes profile` output, external
  /community candidates researched per archetype with GitHub metadata + a SKILL.md pattern scan,
  loadouts per archetype, and one recommended first seat (security officer) with build steps.
  Headline: 75 of 122 installed skills have never been loaded once; the security-officer seat has
  no existing skill that answers the locked-lane 7-item checklist — it needs one written. External
  candidates worth Stephen's decision: openai/skills `security-best-practices` + `security-threat-
  model` (clean prompt scan; no license declared), skills.sh getsentry `security-review`, and
  obra/superpowers for the coder/reviewer seats (MIT, but it installs a Hermes plugin + hooks, so
  it needs a real read first). Nothing installed.
claimed_by: "cronrunner/c0be50a686c6"
claimed_at: "2026-12-14T17:20:50+00:00"
lease_until: "2026-12-14T18:50:50+00:00"
---

# 0417 — Specialist roster design: map Hermes skills to archetypes

## Reply — plain summary first

**Recommendation: build the Security officer seat first, on `deepseek-flash`, with a narrow
self-written locked-lane checklist skill plus the `github` and `code-review` skills; create no
other seat until it passes a fresh-session test.** Its blocker is real today (the locked-lane
review lane has been quota-stuck since Dec 11 — Nova out to Jan 2, Newton resets weekly,
OpenCode is the only working reviewer) and its loadout costs the least to build: no external
install is needed for v0.

Three things the inventory turned up:

1. **The default profile carries 122 skills; 75 of them have never been loaded once** (208
   `skill_view` calls in `~/.hermes/state.db` across 47 distinct skills). The dead weight is
   concentrated in `creative/` (10/10 unused), `productivity/` (15/20), `research/` (4/4),
   `media/` (3/3), `apple/` (4/4 — macOS-only skills on a Linux host), and half of
   `software-development/` (12/24). A narrow specialist profile is therefore not a new idea so
   much as the same pruning done by construction.
2. **No installed or published skill answers our locked-lane 7-item checklist.** The closest
   public candidates are generic (security best practices, threat modelling, diff fuzz). The
   checklist itself already exists verbatim in `mailbox/README.md` lines 400-407; a ~60-line
   local skill wrapping it is the missing piece, and writing it is the main build task for the
   first seat.
3. **Profiles isolate config, skills, memory, sessions, cron and MCP tokens — but NOT the
   filesystem.** All profiles run as `astroboy` with the same `$HOME`, so "specialists never
   read the mailbox" is an instruction/config property, not an enforced one (see §2 for the
   exact line and the one real isolation lever: a separate OS user, which is a decision, not a
   step).

The full inventory is `mailbox/files/0417/skill-inventory.tsv` (all 122 rows), external
candidates in `mailbox/files/0417/external-candidates.tsv`, profile commands in
`mailbox/files/0417/profile-evidence.txt`.

---

## 1. Skill inventory (installed, mapped, unused, gaps)

### 1.1 What is installed where (measured 2026-12-14)

| Profile | Skills | Notes |
|---|---|---|
| `default` (`~/.hermes/skills`) | **122** | bundled catalog + earlier third-party installs (`skills/addyosmani-agent-skills`, `defuddle`, `humanizer`, `caveman`, `setup-matt-pocock-skills`, `tdd`, `code-review`, `research`, `docker-management`) + the local `handoff-mailbox` |
| `cronrunner` | 13 | `.no-bundled-skills` marker; hand-picked worker set (handoff-mailbox 2.6.1, hermes-agent 3.3.0, github, kicad-mcp-server, freecad-mcp-headless, systematic-debugging, requesting-code-review, esp32/esphome skills, upwork-lead-sweep, async-inbox-task-loop, nordtronics-backend) — the existing example of a narrow loadout |
| `tim` | 71 | cloned-style general set |
| `jobsearch` | 60 | general set + `job-search/job-apply` |

Skills directory size on the default profile: 1.5 MB of SKILL.md text (122 files), so the
inventory is cheap; the token cost is only what gets loaded.

### 1.2 Usage (default profile, `~/.hermes/state.db` `tool_calls`)

- **208 `skill_view` calls**, **47 distinct installed skills viewed**, **75 never viewed**.
- Top consumers: `handoff-mailbox` 47, `research` 12, `herdr` 12, `hermes-agent` 10,
  `github` 8, `hermes-cron-management` 8, `home-assistant-state-diagnostics` 7,
  `secret-handoff` 6, `see-user-screen-kde-wayland` 6.
- 6 names were viewed that are **no longer installed** (renamed/removed since):
  `async-inbox-task-loop` (now only in cronrunner), `ha-integration-and-dashboards`,
  `desktop-screen-capture`, `analyze-hermes-token-usage`, `esphome-rendering-quirks`,
  `esp32-battery-sensing`.
- Caveat (honest scope): this counts only `skill_view` tool calls in the default profile's
  store. Skills loaded by `/slash` command, `--skills`, or a cron job's `skills:` field do not
  appear; the cronrunner DB was not parsed for this table. Treat "never viewed" as "no evidence
  of use in interactive sessions", not proof of zero use.

Never-viewed by category (unused / total): `creative` 10/10, `productivity` 15/20, `research`
4/4, `media` 3/3, `apple` 4/4, `home-automation` 3/3, `email` 2/2, `software-development` 12/24,
`skills` 7/10, `(top-level)` 5/17, `autonomous-ai-agents` 3/7, `devops` 2/4, `embedded` 1/4,
`monitoring` 1/2, plus singletons `social-media`, `homeassistant`, `web`.

### 1.3 Mapping to the four archetypes

Archetype key: **SO** security officer · **PR** peer reviewer · **CD** coder · **GR** graphics.
A skill appears under every archetype that could load it; "shared core" skills are listed once.

**Shared core (every seat, if the seat touches a repo or the web):**

| Skill | Role | Seen |
|---|---|---|
| `software-development/github` | gh CLI: PRs, issues, reviews, repos, auth — the only sanctioned way to touch GitHub | 8 |
| `software-development/hermes-agent` | how Hermes itself is configured — a specialist needs it to know its own tools | 10 |
| `software-development/systematic-debugging` | 4-phase root cause before fixing | 0 |
| `software-development/requesting-code-review` | pre-commit review gate (security scan, quality gates) | 0 |
| `skills/code-review` | "Automated code review using AI-assisted analysis" — thin, overlaps `requesting-code-review` | 0 |
| `software-development/model-verification` | verify a model name against the live API before pinning it | 1 |
| `software-development/hermes-agent-skill-authoring` | house rules for writing a SKILL.md (only if the seat may author skills — probably no) | 0 |
| `web/blocked-page-recovery` | fetch failures 403/429/paywall | 0 |

**SO — Security officer (locked-lane reviews: backend API, MQTT, captive portal, network-parsing firmware).**

| Skill | Fit | Seen |
|---|---|---|
| `software-development/requesting-code-review` | generic pre-commit scan — closest thing installed to a security pass | 0 |
| `skills/code-review` | generic AI review — weak on security | 0 |
| `software-development/secret-handoff` | handling secrets without pasting them in chat — directly relevant to checklist item 1 | 6 |
| `software-development/github` | read diffs, PR comments, post verdict | 8 |
| `software-development/model-verification` | verify a model answer's claim where checkable | 1 |
| `software-development/nordtronics-backend` (cronrunner only) | backend tree conventions | — |
| `skills/handoff-mailbox` | **NO** — specialists must not read the mailbox | 47 |

Gap: **the locked-lane 7-item checklist has no skill.** Also no skill for "review a third-party
skill before install" (the amendment explicitly asks for that security read) — that is a second
local skill to write, or the same skill with two sections.

**PR — Peer reviewer (GitHub-bound diffs/PRs; reviewer, never the proof).**

| Skill | Fit | Seen |
|---|---|---|
| `software-development/github` | the mechanics of reading a PR and posting a review | 8 |
| `software-development/requesting-code-review` | the pre-commit review procedure | 0 |
| `skills/code-review` | generic review checklist | 0 |
| `software-development/systematic-debugging` | when a finding needs reproducing before it is reported | 0 |
| `software-development/test-driven-development` / `skills/tdd` | judging whether a test actually discriminates | 0 |
| `software-development/spike`, `simplify-code` | scope/clean-up checks | 0 |
| `creative/humanizer` | review-comment tone (marginal) | 0 |

Gap: **no "review verdict format" skill** (numbered findings with severity and file:line, a
verdict line, posting command) — the 0293-0392 experience (Copilot pane) shows a reviewer
without that structure returns a one-word verdict. Also nothing that encodes the lanes
(open vs locked) or "reviewer is never proof".

**CD — Coder (Newton-shaped software work on a model whose quota we control).**

| Skill | Fit | Seen |
|---|---|---|
| `software-development/test-driven-development` + `skills/tdd` | RED-GREEN-REFACTOR | 0 |
| `software-development/systematic-debugging` | root cause first | 0 |
| `software-development/spike` | throwaway experiment before building | 0 |
| `software-development/codebase-inspection` | LOC/language survey of an unfamiliar tree | 0 |
| `software-development/node-inspect-debugger`, `python-debugpy` | runtime debuggers | 0 |
| `software-development/simplify-code` | cleanup pass | 0 |
| `software-development/esp32-*`, `heltec-lora-board-bringup`, `esp32-platformio-firmware`, `esphome-*`, `nordtronics-backend` (cronrunner) | only if the coder writes firmware/backend for this house | varies |
| `software-development/github` | branch/commit/PR | 8 |
| `autonomous-ai-agents/opencode`, `claude-code`, `codex` | delegation CLIs (mostly for Hermes's own use, not a sub-seat's) | 0/0/2 |
| `skills/addyosmani-agent-skills` | UI engineering/accessibility/testing collection — installed, never loaded | 0 |
| `skills/setup-matt-pocock-skills` | collection setup skill only | 1 |

Gap: nothing for a codebase-scale task plan, worktrees or "verification before completion"
(the superpowers skills cover these externally, §3).

**GR — Graphics (art pipeline: compression, sprite/tile grounding, proof screenshots at readable resolution).**

| Skill | Fit | Seen |
|---|---|---|
| `photo-display` | convert & deploy photos for the n16r8 64-colour frame (frame-specific but the only image-pipeline skill installed) | 2 |
| `embedded/sd-card-diagnostics`, `firmware/living-frame-discard-flow`, `devops/living-frame-portrait` | living-frame art/photo pipeline specifics | 2/2/1 |
| `creative/*` (10 skills: architecture-diagram, ascii-video, baoyu-infographic, claude-design, design-md, humanizer, manim-video, p5js, popular-web-designs, songwriting) | generation/design aids; **none used once** | 0 |
| `software-development/dogfood` | exploratory QA of web apps — relevant to the screenshot-proof half | 0 |
| `desktop/see-user-screen-kde-wayland` | seeing the user's screen (for capturing the real condition) | 6 |
| `autonomous-ai-agents/computer-use`, `cua-driver` | driving the desktop for captures | 2/2 |
| `skills/defuddle` | not graphics | 0 |

Gap: **no skill for the specific job the 0393/0403 work needed** — sprite grounding at a
readable resolution, fog-gated screenshots, pixel-diff evidence (the method lives in the
creative work of those tasks and in mailbox replies, not in a skill). This is the second
candidate for a written local skill, and the reason graphics is not the first seat.

### 1.4 Flagged: duplicates and hygiene (existing, not created by this task)

- **Duplicated names**: `humanizer` in `creative/humanizer` (2.5.1) and `skills/humanizer`
  (unversioned); `test-skill` in `(top)` and `monitoring/`.
- **Near-duplicates**: `tdd` vs `test-driven-development`; `code-review` vs
  `requesting-code-review`; `grill-me` is an alias of `grilling`; `home-automation/
  home-assistant-event-triage`, `home-automation/homeassistant-event-channel` and
  `homeassistant/ha-event-triage` are three event-triage skills; `esp32-cam-espnow` vs
  `esp32-cam-espnow-panel`.
- **Empty descriptions** (4): `n8n-ai-model-integration`, `stremio-lan-access`,
  `living-frame-portrait`, `living-frame-discard-flow`; 10 more exceed the 60-char rule.
- **Platform-mismatched**: all 4 `apple/*` skills are macOS-only and this host is Linux.
- **Nothing unused should be deleted on the strength of this table** — a narrow specialist
  profile simply never installs them.

### 1.5 Crew-vault-encoded procedures

`~/crew-vault/` is a knowledge vault, not a skill store: `INDEX.md`, `bench/` (propane sensor,
wifi lessons, living frame, frame storage/link, NAS-CW01), `decisions/` (5 pages), `crew/roles.md`,
`crew/toolchain.md`, `log/`. It is loaded through `note-taking/obsidian` (seen 1) and by reading
files, not via `skill_view`. **Consequence for specialists:** vault pages are not skills and
won't be discovered as such. A specialist that needs a vault rule must either be given the text
in its prompt or have it lifted into its own skill. Candidate lift: `crew/roles.md` (who does
what, reviewer-never-proof, locked vs open lane) is the natural first section of the security
officer's local skill.

---

## 2. Profile mechanics — stated from evidence

Sources: `~/.hermes/hermes-agent/hermes_cli/profile_cmd.py` (`_profile_create`),
`profile_provision.py` docstring, `hermes profile --help`, `hermes profile list/show`
(transcript in `mailbox/files/0417/profile-evidence.txt`).

### 2.1 What a profile is

A profile is a directory: the default profile is `~/.hermes/` itself; a named profile is
`~/.hermes/profiles/<name>/` with **the same layout** (`$HERMES_HOME` is set to that directory
when profiles are addressed with `hermes -p <name>` / the `~/.local/bin/<name>` wrapper).
A named profile contains its own:

| Isolated per profile | Shared / inherited |
|---|---|
| `config.yaml` (model, provider, fallbacks, toolsets, approvals, mcp_servers) | the **filesystem** — same Unix user, same `$HOME`, same checkouts; no sandbox between profiles |
| `.env` (API keys, copied from the launch profile by default; bot tokens/allowlists stripped) | **logins**: unless `--isolated-auth`, a profile has no `auth.json` and reads the default root's (OAuth fallback) |
| `skills/` (own directory; cronrunner proves a 13-skill set is viable) | the repo (`~/nordtronics`) and any absolute path, including `mailbox/` |
| `memories/MEMORY.md`, `USER.md` | `~/.hermes/kanban.db` — the multi-profile board (kanban dispatch/assignee targets profiles) |
| `sessions/`, `state.db` (own session store) | `~/.local/bin` wrappers dir (one wrapper per profile) |
| `cron/` (own jobs, own scheduler), `plugins/`, `mcp-tokens/`, `scripts/`, `SOUL.md`, `profile.yaml` (description used by the kanban orchestrator) | provider API keys' *values* when mirrored at create — which is why `--no-credentials` exists |

`hermes profile list` today: `default` (openrouter/free), ◆`cronrunner` (openrouter/free on
nvidia, 13 skills, `.no-bundled-skills`), `jobsearch` (deepseek-flash, 60 skills), `tim`
(nvidia/nemotron-3.5-lightning, 71 skills) — four profiles can coexist, each with its own
gateway status.

### 2.2 What creating a profile actually does (`hermes profile create <name>`)

From `profile_provision.py`: the one creation path is `provision_profile(ProfileCreateRequest)`,
with `create_profile` doing the directory work and `create_through_gateway` used when a gateway
serves the terminal. Steps, in order:

1. `hermes profile create <name> [--description ...]` creates `~/.hermes/profiles/<name>/`
   (staging dir `profiles/.<name>.staging-<pid>`, atomic rename; one lock per name).
2. **Skills**: a fresh profile gets the **bundled catalog seeded** unless `--no-skills`
   (writes the `.no-bundled-skills` marker, same file cronrunner has) — for a specialist the
   marker is what keeps the loadout narrow across future `hermes update`s. `--clone` /
   `--clone-from <src>` copies the source's curated skills instead.
3. **Credentials**: by default the launch profile's provider/tool keys and model are mirrored
   into the new `.env`; logins are **shared** by not copying `auth.json`. Opt-outs:
   `--isolated-auth` (copy auth once, drop single-use OAuth grants) and `--no-credentials`.
4. **Alias / wrapper**: `~/.local/bin/<name>` (+ `hermes -p <name>`); `--no-alias` skips it.
5. **Model pin** (optional at create; otherwise set after) and **MCP servers** may be passed via
   the request; then `hermes -p <name> model` / `hermes -p <name> config set ...` for the rest.
6. **Next steps printed**: `<name> setup`, `<name> chat`.

What it does **not** do: no cron job, no SOUL.md content beyond what you write, no skills
installed beyond the bundled seed, no gateway unit (gateways are per-profile and independent),
and no OS-level confinement.

### 2.3 Recommended creation recipe for a specialist (commands; not run in this task)

```bash
# 1. profile, empty of bundled skills, no bot channels (none cloned), isolated auth kept shared
hermes profile create security-officer \
  --description "Locked-lane security reviewer; no mailbox access; staged verdicts only" \
  --no-skills

# 2. pin the seat's model/provider (see §4 for the seat choice)
hermes -p security-officer config set model.default deepseek-flash   # + provider: deepseek
hermes -p security-officer model    # or the interactive picker

# 3. install the narrow skill set (hub identifiers, or copy local skill dirs)
hermes -p security-officer skills install software-development/github ... # example

# 4. write SOUL.md (role, lanes, 7-item checklist, verdict format, "never the proof", no mailbox)
#    and a local skill:
#    ~/.hermes/profiles/security-officer/skills/software-development/security-locked-lane/SKILL.md

# 5. sanity check in a FRESH session
hermes -p security-officer chat -q "<a seeded locked-lane diff fixture>"

# 6. route work (Hermes is the router; the specialist never polls the mailbox)
hermes kanban create "<task>" --board default --assignee security-officer --body-file <brief>
#   or a one-shot:  hermes -p security-officer chat -q "<brief+diff paths>"
```

### 2.4 Limits a design must respect

- **No filesystem isolation.** A specialist profile can `cat ~/nordtronics/mailbox/...` unless
  the tool layer stops it. So "specialists should NOT read the mailbox" is met by (a) not
  installing `handoff-mailbox` / `async-inbox-task-loop`, (b) no cron jobs, (c) SOUL.md + brief
  saying the mailbox is out of bounds and the brief carries everything the seat needs, and
  (d) giving it only the workspace paths it was handed. **Hard enforcement needs a separate OS
  user or a container / workdir restriction — that is a decision for Stephen, not something
  this profile creation gives you for free.**
- **Shared `$HOME` and repo.** Two seats can edit the same checkout; `hermes -w` (worktree
  mode) is the mitigation when a seat edits code; reviewers should read branches/PRs only.
- **One gateway per profile is independent**, and duplicating a bot token across profiles is
  refused when the source's gateway is multiplexed (`--clone-channels` guard).
- **Kanban is shared** (`~/.hermes/kanban.db`): a specialist receives work only as a kanban
  assignee or a direct `hermes -p` invocation, never through the mailbox.
- **Profile deletion is async** (`profiles_remove.py`, `unfinished_deletes()` in list output),
  so don't create/delete seats rapidly.
- **Token spend**: every seat is another profile with its own model — the routing facts from
  0416 apply (the $10 OpenRouter deposit was being spent by cronrunner's paid fallback; fix
  that before any seat inherits fallbacks). Use `--no-credentials` only when intended.

---

## 3. External / community skills (research only — install nothing)

Method: `hermes skills search --json` across sources (`official`, `github`, `skills-sh`,
`clawhub`, `anthropic`, …); `hermes skills inspect <id>` previews without installing; GitHub
API for stars/forks/license/last push/tree; then a raw fetch of each candidate SKILL.md and a
regex scan for risky instruction patterns (`curl|sh`, `rm -rf`, `.ssh/`, `id_rsa`, `base64 -d`,
`eval(`, `chmod +x`, `/etc/passwd`, `*_API_KEY`, `token=`). Full table:
`mailbox/files/0417/external-candidates.tsv`.

**What "security read" can and cannot say here.** SKILL.md is prompt text; the pattern scan is
a smoke test for blatant instructions (all candidates below except notes returned **zero**
risky hits). Real risk sits in (a) repo-level **scripts and hooks** that the skill invokes, and
(b) the skill's *requests* (sending your code to an external API). `hermes skills install` runs
the Skills Hub security scan and records a trust label (`official` / `trusted` / `community`);
anything labelled community or from clawhub is unvetted by definition. Every below candidate
that ships code is flagged in the table.

### 3.1 Security officer

| Candidate | What it is / signals | Read |
|---|---|---|
| `openai/skills` curated **`security-best-practices`** (github source, hub trust=trusted) | Language/framework best-practice review (python/js/ts/go), explicit-trigger only; repo 29.7k★, 2.2k forks, last push 2026-10-28, **no licence declared** | SKILL.md 8.6 kB / 86 lines, 0 risky patterns, 0 URLs. Good language-level companion; does NOT cover our 7-item checklist or MCP/bridge endpoints |
| `openai/skills` curated **`security-threat-model`** | Repository-grounded threat modelling (trust boundaries, assets, attacker capabilities) | 5.5 kB / 81 lines, clean. Good for design-stage, not per-diff |
| `skills-sh/getsentry/skills/security-review` (hub trust=community) | Attacker-focused diff review with confidence levels and a do-not-flag list; 255+ lines of review rules | Prompt-only in preview, no scripts. Strong candidate for the reviewer half; community trust label until installed/audited |
| `skills-sh/github/awesome-copilot/security-review` (community) | Codebase scan: scope → dependency audit → language patterns → self-verify → severity → patches, "nothing is auto-applied" | Prompt-only in preview. Procedure-heavy but no checklist mapping to ours |
| `anthropics/claude-code-security-review` (GitHub repo, MIT) | AI PR-diff review as a **GitHub Action**; 7.3k★, last push 2026-02-11 | **Medium risk to run:** ships 16 Python modules incl. `claude_api_client.py`, `github_action_audit.py` (network + Claude API key). Also ~10 months stale and Action-shaped, not a skill file |
| clawhub `security-review`, `pr-audit`, `skill-security-review`, `skill-security-reviewer`, `openclaw-skill-vetter`, `360guard` | Community clawhub entries (diff review; skill-vetting) | Unvetted clawhub = treat as untrusted. The **vetting** skills are worth copying as a pattern (credential theft / exfil / persistence checks) for our own "review a skill before install" step |
| Hermes official `official/security/*` (1password, oss-forensics, sherlock, unbroker, web-pentest) | Official: credential mgmt, supply-chain forensics, OSINT, pentest | Official trust, but **none is a locked-lane code reviewer** |

**Verdict:** no public skill encodes our checklist. Write it (see §5); optionally add
`security-best-practices` (language depth) and getsentry `security-review` (diff discipline)
once someone has read their full text.

### 3.2 Peer reviewer

| Candidate | What it is / signals | Read |
|---|---|---|
| **`obra/superpowers`** `requesting-code-review` + `receiving-code-review` (MIT, 338k★, 30k forks, last push 2026-12-12) | Pre-request review and post-feedback handling; part of a 15-skill methodology | **Installs as a Hermes plugin** (`hermes plugins install obra/superpowers`): `.hermes-plugin/__init__.py` + `hooks/session-start` + `hooks/run-hook.cmd`, 79 scripts (54 sh, 11 js) in repo. The SKILL.md files are clean markdown (0 risky), but the plugin is code that runs on session start and bootstraps itself. Needs a real source read before install; the two markdown skills could be copied standalone instead |
| `openai/skills` `gh-address-comments` / `gh-fix-ci` | Address PR review comments; inspect failing CI | Clean in hub; helper scripts are small Python (fetch_comments, inspect_pr_checks) |
| `skills-sh/github/awesome-copilot/security-review` | also serves reviewer | see §3.1 |
| clawhub `review-pr`, `pr-audit`, `review-pr` variants | Community PR review skills | Unvetted |
| local `software-development/github` + `requesting-code-review` | already installed, both unused (`requesting-code-review` 0 views) | The existing reviewer lane runs on Copilot/OpenCode today; these two + a verdict-format skill cover the seat |

**Verdict:** superpowers is the only high-quality, active, MIT option, and its plugin/hooks
shape is exactly the "security read before install" case. For a reviewer seat the two markdown
skills alone are the better first move.

### 3.3 Coder

| Candidate | What it is / signals | Read |
|---|---|---|
| `obra/superpowers` skills `test-driven-development`, `systematic-debugging`, `writing-plans`, `executing-plans`, `using-git-worktrees`, `verification-before-completion`, `subagent-driven-development`, `dispatching-parallel-agents` | The methodology pieces this house already paraphrases in mailbox notes | Same repo caveat (plugin + hooks). MIT, very active |
| `anthropics/skills` (`skill-creator`, `webapp-testing`, `web-artifacts-builder`, `frontend-design`, `webapp-testing`) | Official Anthropic example skills; 208k★, last push 2026-12-04 | **Licence undeclared** in repo metadata (only `THIRD_PARTY_NOTICES.md`) — flag before copying. 469 files / 80 scripts; prompt files clean, scripts local Python libs (docx/pptx/xlsx) |
| `addyosmani/agent-skills` (MIT, 125k★, last push 2026-12-03) | Already installed as `skills/addyosmani-agent-skills`; never loaded (0) | Already on disk; a coder seat would simply include it |
| Hermes official `official/software-development/{subagent-driven-development,grill-me,pr-lens,node-inspect-debugger,python-debugpy,rest-graphql-debug,codebase-inspection,simplify-code,spike}` | Official catalog entries that overlap several local skills (some already bundled locally) | Official trust; no install risk |
| `openai/skills` `playwright`, `playwright-interactive`, `cli-creator`, `define-goal` | browser automation, CLI scaffolding, goal framing | Clean prompt scans; scripts under the repo |

**Verdict:** local skills cover most of the coder seat; superpowers (markdown skills extracted,
not the plugin) is the gap-filler for planning/worktrees/verification. No licence problem.

### 3.4 Graphics

| Candidate | What it is / signals | Read |
|---|---|---|
| Hermes official `official/creative/pixel-art`, `ip-as-logo`, `baoyu-infographic`, `baoyu-comic`, `mono-color`, `dream-loop`, `comfyui`, `meme-generation`, `official/mlops/models/segment-anything-model` | Pixel art with era palettes, 32px-readable mascot marks, infographics, diffusion workflows, segmentation | Official trust; imagegen via openai `.system` needs `OPENAI_API_KEY` |
| `openai/skills` curated `hatch-pet`, `screenshot` | Spritesheet create/repair/visual-QA/package; desktop screenshot | Prompt scans clean (screenshot 7.7 kB, 0 risky); hatch-pet ships spritesheet scripts in the same repo (61 scripts total) |
| `anthropics/skills` `frontend-design`, `algorithmic-art`, `canvas-design`, `theme-factory`, `brand-guidelines` | Design-taste and generative art | Clean prompt scan (frontend-design 9.4 kB, 0 risky, 0 URLs); **undeclared licence** blocks copying until clarified |
| `unity-technologies/skills` `manage-sprite-atlas`, `sprite-editor`, `sprite-segment-3x3grid` (skills.sh) | Unity sprite atlas + slicing | **Poor fit:** 26 shell dependency installers + 59 C# files, license NOASSERTION, Unity-editor-bound; pocket-conquest is web |
| `spritecook/skills` (`spritecook-generate-sprites`, `-generate-tilesets`, `-polish-sprites`, `-animate-assets`, `-upload-assets`) | Pixel sprite/tileset generation workflow (SpriteCook service); polish script compares alpha masks | MIT, 69★ / 6 forks, last push 2026-11-27, 19 files, only 2 Python scripts (with tests). Low code risk, but young repo and a vendor service in the loop — check its terms before use |
| clawhub `game-assets-2d`, `sprite-tools`, `design-review`, `design-panel`, `sprite-animator` | 2D game art consistency, PIL sprite slicing, UI design quality gate | Unvetted clawhub |

**Verdict:** the graphics seat's real need (sprite grounding, fog-gated capture evidence,
pixel-diff proof) is not served by any public skill; the closest fit is a local skill written
from the 0393/0403 methods plus official pixel-art. Unity/spritecook are not worth installing
now.

---

## 4. Proposed loadout per archetype

Seat models reflect the 0416 router audit (2026-12-14): DeepSeek direct (`deepseek-flash`,
balance $2.03, available) is the only healthy always-on lane; free lanes in use are
`openrouter/free` (random `:free` alias; stalls into fallbacks), OpenCode Zen free list (healthy,
idle since Dec 12 — the only working reviewer lane today), NVIDIA catalog (nemotron family);
Newton's Gemini pool is 0% until **2026-12-14T19:18:42Z**; Nova/Copilot is quota-exhausted
until **Jan 2, 2027** and logged out; Qwen has no free lane; Kaggle batch is under evaluation in
0415/0416. **The $10 OpenRouter deposit is not a seat**: 0416 found $0.1611 spent via
cronrunner's paid fallback (inbox task 0421, filed 2026-12-14 10:22 MST, asks for a hard block
but is not done yet) — a specialist must not inherit a paid fallback either way.

| Archetype | Model seat (free first; paid flagged) | Skills (installed / to write) | Tools (toolsets) | Job in one paragraph | Proof it must stage |
|---|---|---|---|---|---|
| **Security officer** | **DeepSeek `deepseek-flash`** (paid, pennies/task; flag: not free). Free fallback candidate: OpenCode Zen free list (`deepseek-v4.1-flash-free`, `nemotron-3.5-lightning-free`) — healthy but not always-on | · `software-development/github` (installed) · `requesting-code-review` (installed, unused) · `secret-handoff` · `model-verification` · **write**: `security-locked-lane` (7-item checklist from `mailbox/README.md:400-407`, locked-vs-open lane, verdict format, "never the proof") · **write**: `skill-vetting` (third-party skill read) · optional hub: openai `security-best-practices` | `file`, `terminal`, `web`, `skills`, `memory`, `todo`; **no** `cronjob`, no messaging; keep `approvals.mode: smart`; `github` via `terminal` (gh-env token) | Reviews locked-lane diffs (backend API, MQTT, captive portal, network-parsing firmware) against the 7-item checklist, item by item pass/fail, with file:line findings, severity, and a single `Verdict: SHIP/FIX` line; never edits the thing it reviews, never stages proof, never reads the mailbox | A staged review file: checklist table with pass/fail + exceptions, numbered findings, verdict line, and the coverage list (what it read); explicitly labelled reviewer-not-proof |
| **Peer reviewer** | **OpenCode Zen free** for now (healthy, idle) or `openrouter/free`; DeepSeek `deepseek-flash` when free lanes stall (flag: paid). Copilot/Nova returns Jan 2 | · `github`, `requesting-code-review`, `skills/code-review`, `systematic-debugging`, `test-driven-development`/`tdd` · **write**: `review-verdict-format` (numbered findings + severity + posting command + verdict line) · optional: superpowers' `requesting-code-review` markdown, getsentry `security-review` | `file`, `terminal`, `web`, `skills`, `memory`, `todo`; no cron, no mailbox | Reviews GitHub-bound PRs/diffs for correctness, tests, security basics and project conventions; posts review as PR comment with numbered findings and a verdict line; never the proof | PR comment text + verdict, the diff SHA it reviewed, and the list of files it read |
| **Coder** | **DeepSeek `deepseek-flash`** (paid, pennies) — the model whose quota is controlled; free alternatives only for drafting (`openrouter/free`, OpenCode Zen). Kaggle batch for CPU/GPU batch jobs only after 0415 proves it | · `test-driven-development`/`tdd`, `systematic-debugging`, `spike`, `codebase-inspection`, `node-inspect-debugger`, `python-debugpy`, `simplify-code`, `github`, `hermes-agent`, `addyosmani-agent-skills`, plus house firmware/backend skills as needed · **write**: `plan-and-worktree` (writing-plans + using-git-worktrees + verification-before-completion, drawn from superpowers' published skills if approved) | `file`, `terminal`, `code_execution`, `web`, `skills`, `memory`, `todo`, `delegation`; `hermes -w` worktree per task; no cron, no mailbox | Implements a scoped software task on a branch: plan, write tests first, smallest change, run the tests, push the branch, open a PR with a summary and evidence (test output, not assertions) | Branch + SHA + CI run (or the enumerated reason no workflow applies) + test output tails + PR link |
| **Graphics** | **DeepSeek `deepseek-flash`** (paid, pennies) for reasoning; image generation via existing `image_gen` provider (`openai-codex/gpt-image-2-medium` in config — check its cost) or free local tooling; Kaggle for compression batches after 0415 | · `photo-display`, `dogfood`, `see-user-screen-kde-wayland`/`cua-driver` (or Playwright via terminal), `humanizer` (copy), `official/creative/pixel-art` optional · **write**: `art-evidence-panel` (sprite grounding at readable resolution, fog/state gating, before/after pixel diff, montage) | `file`, `terminal`, `code_execution`, `vision`, `skills`, `memory`, `todo`, `image_gen` (only if funded); no cron, no mailbox | Produces and verifies game art: generates/compresses assets, grounds sprites against tiles, captures proof screenshots at the exact readable resolution and condition, measures diffs (pixel counts, bounds), states honestly what the human must judge | PNGs committed under `mailbox/files/NNNN/` (never a scratch path), the exact condition of each capture, measured boxes, the command to reproduce |

Cross-seat rules (from `mailbox/README.md` and the skill): **reviewer is never the proof**;
Juno verifies independently; Stephen merges; every seat's output goes Hermes → staged proof →
Juno, and no seat reads the mailbox.

---

## 5. Recommendation — first seat and its build steps

**Build the Security officer first.**

Why it wins on "biggest current gap per unit effort":
- **Gap is live and known:** the locked-lane review lane has been the blocker on 0392/0394/0401
  since Dec 11 (Copilot quota out to Jan 2 and logged out; Newton's pool 0% until today 19:18Z
  and weekly thereafter; OpenCode is the only reviewer lane). Every locked-lane task in
  `active/` is waiting on a checklist reviewer, not on code.
- **Smallest build:** one profile, one written skill (the checklist already exists verbatim in
  `mailbox/README.md` lines 400-407 and lanes at 398-400), one SOUL.md, two hub installs at
  most. No external code to vet for v0 if we skip superpowers and clawhub.
- **Cheapest to be wrong about:** a reviewer's failure mode is a weak review, caught by Juno's
  independent verify; contrast with a coder seat (wrong code costs a branch + CI) or graphics
  (aesthetic calls need Stephen).
- **Cost:** DeepSeek direct, a few cents per review with the balance at $2.03; flagged as paid,
  per the task's "any paid seat must be flagged with cost".

Runner-up if Stephen prefers to unblock generic PR review before Nova returns Jan 2: the Peer
reviewer seat (same profile recipe, OpenCode Zen free first). The graphics seat is last: its
missing skill needs the 0393/0403 method written first, which is research, not an install.

### Concrete build steps for the security-officer seat (to be executed only after Stephen picks)

1. `hermes profile create security-officer --description "Locked-lane security reviewer (7-item checklist); no mailbox; verdict-only output" --no-skills`
   — verifies: directory at `~/.hermes/profiles/security-officer/`, `.no-bundled-skills` present,
   wrapper `~/.local/bin/security-officer` (no collision with existing 4 profiles).
2. Pin seat model: `hermes -p security-officer config set model.default deepseek-flash` (+
   `provider: deepseek`), and **no paid OpenRouter fallback** (0416's defect; the 0421 request):
   either no fallback or a `:free`-only one. Verify with `hermes -p security-officer config get model`.
3. Install the two needed skills into that profile only (`hermes -p security-officer skills
   install software-development/github` or copy `~/.hermes/skills/software-development/github`),
   plus `requesting-code-review` and `secret-handoff`. Verify `hermes -p security-officer skills
   list` → 4 skills.
4. Restrict toolsets in that profile's config to `file, terminal, web, skills, memory, todo`
   (start from a copy of the cron `platform_toolsets` shape, minus cronjob/delegation unless
   wanted); confirm no `cronjob` tool and an empty `cron/` dir.
5. Write `SOUL.md` + `skills/software-development/security-locked-lane/SKILL.md` carrying: the
   7-item checklist verbatim; locked vs open lane; "reviewer, never the proof"; verdict format
   (7-row pass/fail table, numbered findings with severity and `file:line`, one `Verdict:` line);
   "no mailbox"; "review the diff you were handed, declare anything you could not check".
6. Negative/positive test in a fresh session: hand it (a) a fixture with a hardcoded secret and
   a missing bounds check — must fail items 1 and 2 with pointers; (b) a clean fixture — must
   pass 7/7. Record both transcript tails.
7. Wire routing: Hermes calls `hermes -p security-officer chat -q "<brief + paths>"` (or
   `hermes kanban create ... --assignee security-officer`), collects the staged review, and
   attaches it to the mailbox reply unchanged. Verify with one real delivery (e.g. a dry read of
   the merged 0392 PR diff) and quote the result in the next mailbox reply.
8. Only then, optional: evaluate `openai/skills` `security-best-practices` (install into that
   profile after reading its 86 lines), and getsentry `security-review`.

Nothing above has been executed. The next move is Stephen picking a seat.

---

## Declarations

- **Read-only task.** No profile created, no config changed, no skill installed, no branch
  pushed. The only state changes are this staging move and the evidence bundle under
  `mailbox/files/0417/`.
- **Iteration/flags**: claimed at iteration 2 by `cronrunner/c0be50a686c6`.
- **Search requests**: 5 web_search calls (awesome-skills listings, anthropics/skills,
  superpowers, security review skills) + 2 web_extract (docs skills page, llms.txt) + Skills
  Hub searches (local API, not external web) — `search_requests: 5` counts the web_search calls
  only.
- **Cost**: harness does not expose per-call usage in this cron run, so token/cost fields are
  `unknown` per the cost-format rule (same as 0416).
- **Correction/limit of the usage metric**: counts cover the default profile's `state.db`
  tool_calls only; slash-command loads and cron `skills:` fields are not counted; the old
  usage names no longer installed are listed so the 75 "never viewed" figure is not read as
  more than it is.

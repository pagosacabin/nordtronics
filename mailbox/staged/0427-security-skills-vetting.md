---
task_id: "0427"
status: staged
iteration: 2
expect-reply-within: 24h
proof:
  branch: none
  sha: none
  run: none
  run_reason: >-
    Read-only vetting — no repository code changed, no skill installed, no profile created, no
    config edited (task rule: "Install NOTHING"). Deliverable is this staged reply plus the
    evidence bundle under mailbox/files/0427/. Enumerated .github/workflows/ (android-build.yml,
    android-companion-v0.yml, backend.yml, detection-sim.yml, platformio.yml, website-check.yml):
    no workflow validates a mailbox reply or a vetting report; website-check.yml triggers on push
    to main with no path filter, so the staging push will start it and it lints the website HTML
    only — unrelated to this work (same situation as every prior staged reply on main).
  files: []
  evidence:
    - mailbox/files/0427/vetting-report.md
    - mailbox/files/0427/repo-metadata.tsv
    - mailbox/files/0427/clone-heads.tsv
    - mailbox/files/0427/scan-counts.tsv
    - mailbox/files/0427/scan-summary.txt
    - mailbox/files/0427/validator-mbot11.log
    - mailbox/files/0427/validator-brunofbloq.log
    - mailbox/files/0427/frontmatter-scan.json
    - mailbox/files/0427/commands.txt
  clones:
    - azizaeffendi/hermes-security-skills @ fc61f3ef7d8bd853d4a8d114cb7a58f0c280d0e8
    - mbot11/hermes-agent-security-skills @ d1953b14fb808d4400414a3cbe941f0c7bda82dd
    - Strategic-Automation/violin @ 8439f1e92cfb9c8fba375fb651c0aeb346f09539
    - handnewb/hermes-cybersec-lab @ b004908ad0b1255c82848431632bb02eb8bf75de
    - okyssta/skills @ 34dd0fbef3e0e2992a01fc640ea3ec8557d76ac3
    - zhaoxuya520/reverse-skill @ b972ad0e90f26d8f044828f004da22a4a585da12
    - brunofbloq/embedded-agent-skills @ d8b07ef487b3438a9c1ca4ddf9718f792c026519
    - NousResearch/hermes-agent optional-skills/security/oss-forensics (local checkout, read only)
  saved_at: "2026-12-15T19:13:12Z"
cost:
  model: deepseek-flash
  provider: deepseek
  api_calls: 87
  input_tokens: 143115
  input_cache_hit_tokens: 11035136
  input_cache_miss_tokens: 143115
  output_tokens: 46954
  total_tokens: 11225205
  search_requests: 0
  rate_window: off-peak
  rates_used: "$0.15/M input miss, $0.003/M input hit, $0.60/M output — DeepSeek off-peak; usage snapshot 2026-12-15T19:19Z (harness estimated_cost_usd 0.08275, same arithmetic)"
  cost_usd: 0.0827
notes: |-
  0427 SECURITY-SKILLS VETTING (2026-12-15 11:30-12:15 MST, cronrunner/c0be50a686c6, iteration 2).

  ZERO INSTALLS, as the task requires: no `hermes skills install`, no `hermes profile install`,
  no pip/apt. Each repo was cloned --depth 1 into scratch, read, grepped, and its own validator
  run where one exists; nothing was copied into any Hermes profile.

  The previous pickup (10:51 MST tick) died at the provider before touching the task, and
  worker-B was working 0428 concurrently in the shared worktree, so the evidence commit and the
  mailbox transition were done from a separate git worktree on main
  (/home/astroboy/wt/0427-stage) — the shared /home/astroboy/nordtronics checkout was never
  switched or reset (it sits on worker-B's hermes/0428 branch). No iteration bump (already 2).

  Validators run: mbot11 `validate_skills.py` -> PASS: validated 12 Hermes-native skills (rc 0);
  brunofbloq `scripts/validate_skills.py` -> PASS: 3 skills and 16 upstream monitors (rc 0).
  Not run: violin's pytest suite (would pip-install its 9 dependencies — against "install
  nothing"); no validator shipped by the other five.

  Independent check beyond the validators: frontmatter scan of every SKILL.md across all 7 repos
  (frontmatter-scan.json) — 0 broken frontmatter, 0 duplicate names, 878/886 okyssta and 79/89
  reverse-skill descriptions exceed Hermes' 60-char description cap (compatibility nit).

  Findings that differ from the repos' own claims, declared:
  - azizaeffendi/hermes-security-skills: SKILL.md points at 11 reference files; only 2 exist
    (api-security.md, cicd-security.md) — 9 dead references, checked with test -f.
  - handnewb/hermes-cybersec-lab: SKILL.md claims 2,077 skills / 397 embedded; the repo actually
    carries 270 plain .md files under skills/ (no SKILL.md format — not installable as Hermes
    skills), plus one root SKILL.md.
  - brunofbloq/embedded-agent-skills has NO LICENSE file (README:218 says a licence must be
    chosen before public release) — legal gap, flagged in the ranked list.
  - okyssta/skills has no root LICENSE; the Apache-2.0 grant is in 816 per-skill LICENSE files.

  Nothing here is a blocker and nothing needs a decision before reading — the install list DOES
  need Stephen's approval (per the task), so nothing was installed.
claimed_by: "cronrunner/c0be50a686c6"
claimed_at: "2026-12-15T17:51:01+00:00"
lease_until: "2026-12-15T19:21:01+00:00"
---

# 0427 — Security-skills vetting: ranked list, seat proposal, risks

**Summary.** Vetted all eight sources read-only. Two are clean installs today (mbot11's 12
defensive methodology skills — validator PASS; and the official Hermes `oss-forensics` optional
skill, already local). One is a clean install-later pending a licence (brunofbloq's 3 embedded
skills). Two are install-later subsets for own-perimeter work (reverse-skill's firmware/hardware/
radio/ot subset; Violin as a dedicated supervised profile). Three are skip/skip-bulk
(azizaeffendi broken refs, handnewb unscoped root installer, okyssta's 817-skill vault).
Full report: `mailbox/files/0427/vetting-report.md`.

## Ranked list

| # | Repo | Rank | Why |
|---|---|---|---|
| 1 | mbot11/hermes-agent-security-skills | **install** (all 12) | Pure defensive methodology; repo validator PASS; no scripts/network/keys; MIT; covers iot-embedded (MQTT/CoAP), web-api, auth-token, source-code, reporting. |
| 2 | NousResearch/hermes-agent `optional-skills/security/oss-forensics` | **install** (already local) | Official Hermes optional skill (MIT); read-only supply-chain forensics; stdlib-only `evidence-store.py`; secret-redaction rule built in. |
| 3 | brunofbloq/embedded-agent-skills | **install-later** | 3 embedded skills (architect/developer/qa) with esp32/stm32/Renode/HIL refs; validator PASS; **no LICENSE file** — licence/author permission needed first. |
| 4 | zhaoxuya520/reverse-skill | **install-later** (subset) | MIT, scope-gated (RULES.md + per-case `scope.md` auth/network_profile). Take router + `firmware-pentest`, `hardware-security`, `radio-sdr`, `protocol-reverse`, `wifi-wireless`, `ot-ics`. Strip `agent-obedience-engineering.md` (prompt-pressure doc). |
| 5 | Strategic-Automation/violin | **install-later** (own profile) | 48 playbooks + required `violin_guard` plugin (6 hooks, 16 tools: scope/phase/PTT gates, signed evidence receipts), MIT, active, no credentials needed. Heavy: own profile, 9 pip deps, Kali/Parrot. Review hooks first. |
| 6 | azizaeffendi/hermes-security-skills | **skip** | 11-domain prompt skill but 9 of 11 reference files are missing (dead ends); low stack fit (Next.js/Supabase/Stripe/RN); 1 commit, stale. |
| 7 | okyssta/skills | **skip bulk** (cherry-pick) | 886 skills / 817 cyber, 1,121 py files; every cyber skill ships a subprocess-driven `agent.py`; 72 need API keys; 878 descriptions over Hermes' 60-char cap; no root LICENSE. Pull individual skills after reading their scripts. |
| 8 | handnewb/hermes-cybersec-lab | **skip** | Only 270 plain .md files (not Hermes skills) vs claimed 397; `install.sh` is a root apt/pip/gem blast for ~130 offensive tools with no scope gate/guard/evidence. |

Per-skill notes: see `mailbox/files/0427/vetting-report.md` §2 (what each runs, what it touches,
validator output, pertinence, flags).

## Proposed Security officer seat composition

1. **Core checklist skill (self-written, the seat's rule)** — `security-officer-checklist`:
   the locked-lane 7-item pass/fail gate (no hardcoded secrets · bounds-checked inputs · auth on
   every state-changing endpoint · TLS off-box · least privilege · fail-closed errors · pinned
   deps) + the asset inventory (nordtronics.io API/nginx, MQTT + ACL, captive portal, ESP32/LoRa
   firmware, VPS services) + the evidence rule for findings + the written-scope gate (Stephen's
   own hosts only; stop on ambiguity). No external repo provides this.
2. **Approved external skills (Stephen's approval needed — zero installs so far)** — mbot11
   all 12; local `oss-forensics`; brunofbloq 3 (after licence); reverse-skill subset (6 domains +
   router); optionally the official `web-pentest` skill for web-perimeter work.
3. **Install-later, separate supervised profile** — Violin for scope-gated, receipt-signed
   own-perimeter engagements, on a Kali/Parrot host, after reading `violin_guard` hooks.
4. **Skip** — handnewb, azizaeffendi, okyssta bulk.

## Risks

- **No licence** on brunofbloq (all rights reserved) and no root LICENSE on okyssta (per-skill
  Apache-2.0 only).
- **Offensive breadth + prompt pressure**: reverse-skill ships `agent-obedience-engineering.md`
  (techniques to keep an agent executing); Violin's guard is an in-process plugin with 6 hooks —
  both need a read and isolation from production credentials.
- **okyssta bulk** = 1,121 executable scripts; **handnewb** installer = root apt-get/pip blast.
- **Secrets**: no live credential in any repo; every cred-like hit inspected was a placeholder.
- **Not installed, not executed**: nothing from any repo was run; only api.github.com metadata
  reads and shallow clones of the 7 public repos.
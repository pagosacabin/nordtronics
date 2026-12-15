# 0427 — Security-skills vetting report (read-only; nothing installed)

Task 0427 · 2026-12-15 11:30–12:00 MST · worker cronrunner/c0be50a686c6 · iteration 2
Scope: read-only vetting of the eight sources Stephen's Dec 15 research named. No skill
installed, no profile created, no config edited, no script from any repo executed.

Method: for each repo, full file tree via GitHub API, shallow clone into scratch, read
SKILL.md files + companion scripts, grep for shell/network/credential patterns, run the
repo's own validator where one exists, then an independent frontmatter scan. Evidence in
`mailbox/files/0427/` (`repo-metadata.tsv`, `clone-heads.tsv`, `scan-counts.tsv`,
`scan-summary.txt`, `validator-*.log`, `frontmatter-scan.json`, `commands.txt`).

---

## 1. Ranked list (install / install-later / skip)

| # | Repo | Rank | Why |
|---|---|---|---|
| 1 | **mbot11/hermes-agent-security-skills** | **install** (all 12) | Pure defensive methodology; 12 SKILL.md; repo's own validator PASS; no scripts, no network, no keys; MIT; covers iot-embedded (MQTT/CoAP), web-api, auth-token, source-code, reporting — exactly the locked-lane scope. Tiny trust surface. |
| 2 | **NousResearch/hermes-agent → optional-skills/security/oss-forensics** | **install** (already local) | Official Hermes optional skill (Teknium, MIT), already in the local checkout. Read-only GitHub supply-chain forensics (GH API / Wayback / optional BigQuery via gcloud); `evidence-store.py` is stdlib-only; secrets-redaction rule built into the skill. |
| 3 | **brunofbloq/embedded-agent-skills** | **install-later** (pending licence) | 3 skills (embedded-architect / developer / qa) + 16 reference docs incl. `esp32.md`, `stm32.md`, `renode-workflow.md`, HIL/task-QA contracts; validator PASS; only local scripts. **No LICENSE file anywhere** (README says "choose a suitable license before public release") → legally all-rights-reserved today; get Stephen's call or the author's permission before copying it in. |
| 4 | **zhaoxuya520/reverse-skill** | **install-later** (subset only) | 89 skills / 42 domains, MIT, big active repo (46k stars). Explicit consent + scope gate in `RULES.md` (per-case `scope.md` with `auth.status` + `network_profile`), evidence/finding chain. **Pertinent subset:** `firmware-pentest`, `hardware-security`, `radio-sdr`, `protocol-reverse`, `wifi-wireless`, `ot-ics` (+ router). Full pack is offensive by design; also carries `skills/llm-security/references/agent-obedience-engineering.md` (persuasion tactics aimed at making an agent stop stalling) — review/strip before install. |
| 5 | **Strategic-Automation/violin** | **install-later** (own-perimeter engine) | Best fit for "pentest our own perimeter": 48 playbooks, supervised profile, **required `violin_guard` plugin** (6 hooks, 16 `violin_*` tools: scope/phase/command gates, signed evidence receipts, bounded bursts), MIT, active (pushed 2026-12-14), `env_requires: []` (no creds), no phone-home. Heavy install: own Hermes profile, 9 pip deps (bashlex, cryptography, pydantic, psutil, netaddr, yarl, pyyaml, markdown-it-py, filelock), Kali/Parrot tooling, Hermes ≥ 0.21.5. Needs a real review of the guard hooks + a dedicated profile before it goes near anything. |
| 6 | **azizaeffendi/hermes-security-skills** | **skip** (or install-later if fixed) | 1 prompt-only skill (11 domains) but **9 of its 11 reference files are missing** from the repo (`secrets-and-env`, `database-security`, `authentication`, `rate-limiting`, `payments`, `mobile`, `ai-integration`, `deployment`, `data-access` → absent; only `api-security.md`, `cicd-security.md` exist). Stack fit is low anyway (Next.js / Supabase / Firebase / Stripe / React Native). MIT, 1 star, single commit (2026-06-04). |
| 7 | **okyssta/skills** | **skip bulk** (cherry-pick later) | 886 SKILL.md (817 cybersecurity, adapted from mukul975/Anthropic-Cybersecurity-Skills; Apache-2.0 per-skill LICENSE files — 816 of them — but **no root LICENSE**). 1,121 python files; every one of the 817 cyber skills ships `scripts/agent.py` (809) / `process.py` (282) that spawn real tools via subprocess. 878/886 descriptions exceed Hermes' 60-char cap; 72 skills need API keys (VT, urlscan, MS Graph, MISP, …). Do not bulk-install; pull individual skills after reading their script. |
| 8 | **handnewb/hermes-cybersec-lab** | **skip** | Its "397 embedded skills" are actually **270 plain .md files** in `skills/` (no SKILL.md format; not installable as Hermes skills) plus one root SKILL.md. Its `scripts/install.sh` is an apt-get **root** installer for ~130 offensive tools (metasploit, sqlmap, responder, crackmapexec, hydra, john, bettercap, amass, nuclei, …), with no scope gate, no guard, no evidence receipts, and `clone-all.sh` clones 8 other collections. Claims 2,077 skills / 397 embedded vs 270 present. MIT, 33 stars, last push 2026-08-11. |

---

## 2. Per-repo findings

### 2.1 mbot11/hermes-agent-security-skills — INSTALL (all 12)
- Metadata: MIT + LICENSE; 0 stars; created 2026-08-03, pushed 2026-08-04; default `main`; clone HEAD `d1953b14…` ("security: prevent credential values from reaching CI logs (#1)").
- Contents: 12 skills under `skills/red-teaming/`, each a ~1.5 KB methodology SKILL.md, plus `validate_skills.py` (125 lines), `generate_skills.py`, `tests/test_validate_skills.py`, `.github/workflows/validate.yml`.
- Skills: `security-{ai-agent, web-api, auth-token, cloud-configuration, mobile-app, iot-embedded, wireless, active-directory, source-code, fuzzing, osint, assessment-reporting}-review`.
- What it runs / touches: nothing. No scripts, no commands executed by the skills themselves; they are review checklists that cite nothing persistent. `validate_skills.py` is fail-closed: required frontmatter keys, a mandatory safety sentence, forbidden phrases (credential harvest, exfiltration, persistence, approval bypass, evade detection) and secret-pattern regexes.
- Validator: `python3 validate_skills.py` → `PASS: validated 12 Hermes-native skills` (rc 0). Also `.github/workflows/validate.yml` runs the same in CI.
- Stack fit: high. `security-iot-embedded-review` explicitly covers MQTT/CoAP authorization, firmware provenance, secure boot, debug interfaces — our ESP32 fleet. `web-api-auth`, `auth-token`, `source-code` cover nordtronics.io API + bridge. It intentionally forbids offensive actions in-skill.
- Flags: none. Only caveat: methodology-only, no tooling — pair with a checklist/scripting seat skill.

### 2.2 NousResearch/hermes-agent → optional-skills/security/oss-forensics — INSTALL (already local)
- Metadata: in the local checkout `~/.hermes/hermes-agent/optional-skills/security/oss-forensics` (Hermes repo MIT; author Teknium/Hermes Agent; SKILL.md 20.5 KB, updated 2026-11-19).
- Contents: 1 SKILL.md (7-phase multi-agent investigation framework adapted from RAPTOR forensics), 4 references (evidence types, GitHub Archive guide, recovery techniques, investigation templates), 2 report templates, `scripts/evidence-store.py` (12 KB, stdlib json/hashlib only).
- What it runs / touches: `git clone` of target repos, `curl` to `api.github.com` and `web.archive.org`, `git fsck`/`reflog` recovery, evidence-store add/list/verify/query. Optional BigQuery/GH Archive phase requires `gcloud auth application-default login` and is skipped if unavailable (SKILL.md line 238). Hard rules against running investigated code, against fabricating evidence, and against writing live secrets into reports.
- Validator: none shipped (nothing to install; evidence-store.py `--help` runs clean).
- Stack fit: directly relevant to supply-chain checks on our own repos and dependencies (npm/PyPI/ESP32 firmware vendor repos).
- Adjacent optional skills in the same tree (not named by the task, noted for the seat): `web-pentest` (MIT, "authorized web pentest: recon, proof-based exploits, report"), `1password`, `sherlock`, `unbroker` — and `godmode` (LLM jailbreak prompts: **do not enable**).

### 2.3 brunofbloq/embedded-agent-skills — INSTALL-LATER (licence)
- Metadata: no licence detected by GitHub and **no LICENSE file in the tree**; README:218 says "The repository includes original instructional material but no forced third-party license; choose a suitable license before public release." 9 stars; created 2026-10-18; pushed 2026-12-15; clone HEAD `d8b07ef4…`.
- Contents: 3 skills — `embedded-architect`, `embedded-developer`, `embedded-qa` — with 12 references (`esp32.md`, `stm32.md`, `embedded-linux.md`, `concurrency-and-realtime.md`, `hil-testing.md`, `host-testing.md`, `renode-workflow.md`, `simulation-coverage.md`, `task-qa-contracts.md`, …), `embedded-qa/scripts/{summarize_robot.py, verify_handoff.py}`, `scripts/{check_upstream.py, package_all.py, validate_skills.py}`, weekly upstream-review workflow.
- What it runs / touches: validator + packaging + handoff verifier are local python; `check_upstream.py` calls `api.github.com` only (maintenance workflow, optional `GH_TOKEN`, never logged). Skills are pure guidance; the developer skill explicitly forbids flashing/mass-erase/eFuse/boot writes without written authorisation.
- Validator: `python3 scripts/validate_skills.py` → `PASS: 3 skills and 16 upstream monitors` (rc 0).
- Stack fit: very high (ESP32/PlatformIO, Renode/HIL QA, ESP-IDF invariants) — the only gap is legal permission.

### 2.4 zhaoxuya520/reverse-skill — INSTALL-LATER (subset)
- Metadata: MIT; 46,417 stars, 7,002 forks; created 2026-05-13; pushed 2026-11-14; clone HEAD `b972ad0e…`; Chinese docs (README_zh) with English README.
- Contents: 89 SKILL.md in 42 skill dirs; 77 scripts; `RULES.md` (behaviour-chain source of truth, consent/activation gate), `skills/config/routing.json` (245 entries), `skills/scripts/master-route.sh|ps1`, case-init `scope.md` (must reach `auth.status: granted` + legal `network_profile` before a target ACT), field-journal, tool-index, `kali/scripts/bootstrap-reverse.sh` (installs tools via apt/pip/go/maven behind an approval gate), `docker/`, `CTF-Sandbox-Orchestrator/`.
- Pertinent skills: `firmware-pentest` (OWASP FSTM 9 stages; binwalk v3, unblob, EMBA, Firmadyne, AFL++ — for our own ESP32/LoRa firmware), `hardware-security`, `radio-sdr`, `protocol-reverse`, `wifi-wireless`, `ot-ics`, `supply-chain-security`, `code-audit`.
- What it runs / touches: skills instruct real tooling; bootstrap downloads binaries (destination checked by script) but gated on approval; no credentials; no phone-home endpoints (domains in code: github, api.github, maven, brew, pnfsoftware, xquik).
- Flags: (a) offensive breadth — install only the router + named subset; (b) `skills/llm-security/references/agent-obedience-engineering.md` is a persuasion toolkit for making agents execute (Critical-First ordering, state machines to stop stalling) — a prompt-pressure technique; decide whether to keep it; (c) the repo ships its own `docs/PACKAGE-SECURITY-AUDIT.md` claiming no pipe-to-shell/obfuscated downloads — consistent with what this scan found.

### 2.5 Strategic-Automation/violin — INSTALL-LATER (own-perimeter pentest profile)
- Metadata: MIT; 176 stars / 29 forks; created 2026-07-06; pushed 2026-12-14; clone HEAD `8439f1e9…`; distribution name `violin` 4.2.0, `hermes_requires >= 0.21.5`, `env_requires: []` (no credentials needed), `requires-python >=3.11,<3.12` (dev metadata; plugin deps are ranges).
- Contents: 48 playbooks, 22 references, 13 templates, 8 routed skills (pentest, web-app, api-testing, identity-auth, business-logic, llm-security, misconfig, network-services), `plugins/violin_guard/` 4.2.0 (284 py files repo-wide) declaring 9 python deps and 16 tools (`violin_exec`, `violin_exec_burst`, `violin_target`, `violin_submit_finding`, `violin_review_batch`, `violin_status`, …), 6 hooks (`pre_tool_call`, `post_tool_call`, `transform_tool_result`, `pre_llm_call`, `on_session_reset`, `on_session_finalize`), own `config.yaml` (memory disabled, many bundled skills disabled).
- What it runs / touches: install via `hermes profile install` (own profile); the guard hooks terminal/browser/code-execution calls (terminal policy, browser scope, state-file write guard, code-execution audit) and requires scope/phase/PTT/hypothesis checks before a target command; signed evidence receipts (cryptography); proof-based Docker benchmark; only runtime download observed is `git clone` of SecLists (in `engine/runtime_backend.py`).
- Validator: repo has a pytest suite for the guard, but running it would install dependencies — not run (nothing installed).
- Flags: in-process plugin with hooks is the biggest trust surface of any candidate — read `plugins/violin_guard/hooks.py` + gates before enabling; needs a dedicated Hermes profile and Kali-ish tooling; Python 3.11 expectation vs the host's Hermes python 3.14.9 — verify dependency admission on install.
- Verdict: the natural engine for "penetration-test our own perimeter" (scope gates + signed receipts are exactly the doctrine Stephen stated), but install only into a separate profile, after the guard review.

### 2.6 azizaeffendi/hermes-security-skills — SKIP (broken references)
- Metadata: MIT; 1 star; single commit 2026-06-04; clone HEAD `fc61f3ef…`.
- Contents: 1 SKILL.md (10.9 KB, 11 audit domains, prompt-only, 0 scripts) + README/CHANGELOG/SECURITY/CONTRIBUTING + **only 2 of 11 reference files** (`api-security.md`, `cicd-security.md`).
- Reference integrity: `secrets-and-env`, `database-security`, `authentication`, `rate-limiting`, `payments`, `mobile`, `ai-integration`, `deployment`, `data-access` → **MISSING** (checked by test -f; see commands.txt step 6). 9 of 11 domains therefore dead-end at "Load: references/…".
- Stack fit: low (Next.js/Supabase/Firebase/Stripe/React Native); its audit process only tangentially matches our Python-stdlib bridge, nginx family and ESP32 firmware.
- Flags: broken refs; stale (no commits after day one).

### 2.7 okyssta/skills — SKIP BULK (cherry-pick later)
- Metadata: GitHub licence field `none`, **no root LICENSE**, but 816 per-skill `LICENSE` files (Apache-2.0); 5 stars; created 2026-07-21; pushed 2026-10-19; clone HEAD `34dd0fbe…`.
- Contents: 886 SKILL.md — 817 `cybersecurity/` (subdomains: cloud-security 66, threat-hunting 58, threat-intelligence 52, network 43, web-app 42, forensics 41, malware 39, IAM 37, soc-ops 35, red-teaming 33, container 33, ot-ics 28, api 28, incident-response 26, …), plus 33 software-development and small other dirs; 1,121 py files (817 `scripts/` dirs, 809 `agent.py`, 282 `process.py`). Provenance: adapted from `mukul975/Anthropic-Cybersecurity-Skills`.
- What it runs / touches: `agent.py`/`process.py` orchestrators that invoke real tools via subprocess (273 files use subprocess, 8 `shell=True`); outbound API calls to VT, urlscan, MS Graph, NVD, CISA, abuseipdb, crt.sh, etc.; 72 skills mention API keys (supplied by the operator via env, e.g. `urlscan`). No hardcoded live secret found (all cred-like hits were placeholders, verified by hand). `eval`/`exec` hits are regex detection rules, not calls.
- Validator: none shipped; independent frontmatter scan clean (0 broken).
- Flags: 878/886 descriptions exceed the 60-char Hermes cap; docs still tell an operator to run `curl … | sh` installers for tools; 4,748 files / 50 MB is far too much to dump into a profile. Cherry-pick a handful (e.g. `auditing-mcp-servers-for-tool-poisoning`, a couple of api-security/iot skills) and read their scripts first.

### 2.8 handnewb/hermes-cybersec-lab — SKIP
- Metadata: MIT; 33 stars; created 2026-08-07; pushed 2026-08-11; clone HEAD `b004908a…`.
- Contents: 1 root SKILL.md (`cybersecurity-lab`), 270 markdown skill files under `skills/` (10 category dirs: ai-llm-security, api-security, cloud-security-advanced, cve-2015-2017, cve-2018-2020, … — plain .md, **no SKILL.md frontmatter**), `references/` catalogues, 2 scripts: `install.sh` (177 lines) and `clone-all.sh` (133 lines).
- What it runs / touches: `install.sh` runs `apt-get update/install` as **root** for build tools + nmap/masscan/tcpdump/tshark/dnsrecon/hydra/john + metasploit-framework/sqlmap/responder/exploitdb, pip-installs impacket/crackmapexec/certipy/bloodhound/pacu/xsstrike/commix/pefile/oletools/volatility3/scoutsuite/prowler/nuclei/spiderfoot/…, gem-installs evil-winrm, clones SecLists + rockyou; `clone-all.sh` clones 8 other GitHub collections. No scope gate, no supervisor, no evidence receipts.
- Validator: none.
- Flags: root apt/pip/gem blast; unscoped offence; skill-count inflation (SKILL.md says 2,077 total / 397 embedded, README says 397; actual .md files = 270); reference material only — `references/tools-ecosystem.md` is useful as a reading list, nothing to install.

---

## 3. Proposed Security officer seat composition

Stephen's doctrine: the locked-lane 7-item checklist (0417) is the seat's core rule; external
skills only supply methodology/tooling under it; any offence is supervised, against Stephen's
own systems only, with scope gates and evidence receipts.

1. **Core checklist skill (self-written — the only new authoring this seat needs).**
   `security-officer-checklist` (SKILL.md, prompt-only, ~100 lines):
   - the locked-lane 7 items as a pass/fail gate (no hardcoded secrets · inputs bounds-checked ·
     auth on every state-changing endpoint · TLS off-box · least privilege · fail-closed errors ·
     pinned deps) + the per-deployment asset list (nordtronics.io nginx/API vhost, MQTT broker +
     ACL, captive portal, ESP32/LoRa firmware, VPS deploy user/systemd units);
   - the evidence rule for any finding: command, output, timestamp, scope authorisation;
   - the hard gate for any active test: targets must be in a written scope file naming
     Stephen's own hosts only; nothing outside the scope; stop on any ambiguity.
   This is what the seat (and Juno's verification) measures against — no external repo supplies it.

2. **Approved external skills — install list for Stephen's approval (zero installs so far):**
   - **mbot11/hermes-agent-security-skills** — all 12 (defensive methodology; MIT; validator PASS).
   - **NousResearch `oss-forensics`** — enable from the local optional-skills (official; MIT).
   - **brunofbloq/embedded-agent-skills** — 3 skills, once the licence is settled (or the author's
     permission is recorded).
   - **reverse-skill subset** — router + `firmware-pentest`, `hardware-security`, `radio-sdr`,
     `protocol-reverse`, `wifi-wireless`, `ot-ics` (MIT; scope-gated; strip the obedience doc).
   - Optional adjacent official skill: `web-pentest` (MIT) if web-perimeter work is wanted.

3. **Install-later, separate supervised profile:**
   - **violin** as its own Hermes profile (`hermes profile install`) once its `violin_guard`
     hooks are reviewed; it is the piece that gives scope/phase/command gates and signed
     evidence receipts for own-perimeter engagements, on a Kali/Parrot host.

4. **Skip:** handnewb/hermes-cybersec-lab; azizaeffendi/hermes-security-skills (broken refs);
   okyssta bulk (cherry-pick individual skills only, after reading scripts).

5. **Risks to state to Stephen**
   - `brunofbloq` has no licence (all rights reserved by default).
   - `reverse-skill` and `violin` are offensive-capable by design; both contain scope gates, but
     `reverse-skill` also ships an "agent-obedience-engineering" doc aimed at overriding agent
     hesitation, and violin's guard is an in-process plugin with 6 hooks — both need a read before
     install, and neither should run in a profile that holds production credentials.
   - `okyssta` has no root LICENSE (per-skill Apache-2.0 only; 816 files), 878 descriptions over
     Hermes' cap, and 1,121 executable scripts — not a bulk install.
   - `handnewb`'s installer is a root apt-get/pip blast with no guard.
   - Secret hygiene: no live credential in any repo; every cred-like hit is a placeholder.

## 4. Cost line
Recorded in the staged reply's `cost:` block (session_model_usage for this session).

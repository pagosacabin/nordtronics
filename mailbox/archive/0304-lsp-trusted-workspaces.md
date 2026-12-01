---
task_id: "0304"
title: "LSP diagnostics: trusted workspaces for the crew repos"
status: verified
iteration: 2
expect-reply-within: 6h
proof:
  kind: host-only
  branch: none
  sha: none
  run: https://github.com/pagosacabin/nordtronics/actions/runs/46675268761
  run_note: >-
    Host-only change: no branch, no deliverable artifact. The only workflow that fires on a main
    push is Website Check; it ran green at the evidence commit ce7baabcd1207a79a1db4b5a8c5abe2f8c920f5e
    (gh run view 46675268761 --json headSha,conclusion -> success, headSha matches). Six workflows
    exist; the other five are path/branch-gated (android-build: branch android-toolchain-setup;
    android-companion-v0: hermes/00xx branches + android paths; backend.yml, platformio.yml,
    detection-sim.yml: path filters) and none matches a mailbox/ change.
  files:
    - mailbox/files/0304/lsp-inventory.cronrunner.json
    - mailbox/files/0304/lsp-inventory.default.json
    - mailbox/files/0304/lsp-status.cronrunner.txt
    - mailbox/files/0304/lsp-status.default.txt
    - mailbox/files/0304/installs.log
    - mailbox/files/0304/config-changes.log
    - mailbox/files/0304/config-diff.default.diff
    - mailbox/files/0304/config-diff.cronrunner.diff
    - mailbox/files/0304/edit-time-evidence.txt
    - mailbox/files/0304/lsp-diagnostic-proof.log
    - mailbox/files/0304/lsp-diagnostic-proof-clean.log
    - mailbox/files/0304/lsp-shellcheck-proof.log
    - mailbox/files/0304/lsp-clangd-proof.log
    - mailbox/files/0304/lsp-trust-mechanism.log
    - mailbox/files/0304/lsp-sweep-proof.log
    - mailbox/files/0304/clean-tree.log
    - mailbox/files/0304/worker-health.log
    - mailbox/files/0304/lsp_probe.py
    - mailbox/files/0304/mechanism_probe.py
    - mailbox/files/0304/lsp_sweep.py
  applied_to:
    - "/home/astroboy/.hermes/config.yaml — added lsp.trusted_workspaces: [/home/astroboy/nordtronics, /home/astroboy/cabin-play]"
    - "/home/astroboy/.hermes/profiles/cronrunner/config.yaml — same key, same two paths"
    - "/home/astroboy/.local/bin/shellcheck — 0.11.0 static build (koalaman/shellcheck release tarball)"
    - "/home/astroboy/.local/opt/clangd-23.1.0 + /home/astroboy/.local/bin/clangd symlink — clangd 23.1.0 (clangd/clangd release zip, sha256 verified)"
    - "/home/astroboy/.hermes/profiles/cronrunner/scripts/lsp_sweep.py — new post-hoc sweep helper (Newton gap)"
  backups:
    - "/home/astroboy/.hermes/profiles/cronrunner/cache/scratch/0304/config.yaml.default.bak-0304"
    - "/home/astroboy/.hermes/profiles/cronrunner/cache/scratch/0304/config.yaml.cronrunner.bak-0304"
  evidence:
    - "edit-time: patch tool result carried lsp_diagnostics in-band — ERROR [8:26] \"undefined_thing_0304\" is not defined [reportUndefinedVariable] (Pyright) and ERROR [8:49] \"another_missing_0304\" ... ; the reverting patch returned no lsp_diagnostics key"
    - "out-of-band: lsp_probe.py on the same file -> diagnostics: 1 at [8:26]; after the revert -> diagnostics: 0"
    - "trust matrix from the same process (cwd outside any git worktree, operator_workspace_roots == []): trusted now = True, trusted no-config = False"
    - "mechanism: gopls denied=True untrusted / denied=False trusted; pyright interpreter is unchanged for nordtronics (no .venv) but switches to the project venv for a repo that has one"
    - "shellcheck backend: bash-language-server now reports [2:22] Double quote to prevent globbing and word splitting. [SC2086]"
    - "clangd: [1:21] Use of undeclared identifier 'missing_cpp_name_0304' [undeclared_var_use] (clang)"
    - "comment preservation: default 46 -> 46 lines, cronrunner 36 -> 36; both files load under an independent YAML parser"
    - "clean tree: no probe file remains; the only untracked entries are pre-existing (.scratch0199/, hardware/solar-gate-*, take_screenshots.py, firmware/.../bench-override.ini)"
cost:
  model: deepseek-flash
  api_calls: 78
  input_tokens: 70376
  input_cache_hit_tokens: 7551872
  input_cache_miss_tokens: 70376
  output_tokens: 29244
  total_tokens: 7651492
  search_requests: 0
  rate_window: off-peak
  rates_used: "$0.15/M input miss, $0.003/M input hit, $0.60/M output"
  cost_usd: 0.050758
  note: >-
    read from state.db session local-29c97cf49cc4ff88bc0190562e7be4e3c6a5e2bd34d61d6a513a01c8b5392fad
    (session_model_usage) at 08:07 MST, before the staging commit; the harness's own
    estimated_cost_usd for the same row is 0.0507584 and my arithmetic (0.070376*0.15 +
    7.551872*0.003 + 0.029244*0.60) reproduces it. api_calls/tokens cover every API call this
    task made including tool turns; the staging commit adds one more turn not counted here.
notes: |-
  STAGED — all five success criteria met. Host-only task: two config edits, two binaries into
  ~/.local, one helper script; no repository file of the deliverable changed.

  SERVERS (28 in the registry, identical in both profiles; full JSON in
  mailbox/files/0304/lsp-inventory.*.json):
   - already installed: pyright, typescript-language-server, bash-language-server,
     yaml-language-server.
   - installed now: clangd 23.1.0 (was "manual-only", no binary) and shellcheck 0.11.0 (was
     missing, which made bash-language-server emit nothing — `hermes lsp status` flagged it as
     "installed but shellcheck is missing — diagnostics will be empty").
   - could not install: none. Everything was installed without root into ~/.local from the
     projects' own release artifacts (no dnf: `sudo -n true` -> "a password is required", and
     shellcheck / clang-tools-extra are not installed system-wide). clangd's zip sha256 was
     checked against the digest GitHub publishes for that asset
     (e53b1a96…fdfd) before extracting; shellcheck's tarball sha256 is quoted in installs.log.
   - not attempted (irrelevant to this crew, listed for completeness): vue, svelte, astro, gopls,
     rust-analyzer, lua, laravel, intelephense, php, ocaml, dockerfile, terraform, dart, haskell,
     julia, clojure, nix, zls, gleam, elixir, prisma, kotlin, jdtls, powershell.

  CONFIG (criterion 2): `hermes config set lsp.trusted_workspaces '[...]'` in BOTH profiles —
  default (~/.hermes/config.yaml) and cronrunner — because the mailbox worker runs in the
  cronrunner profile and the default profile is the one Stephen drives. Each file gained exactly
  four lines at the end (`lsp:` / `trusted_workspaces:` / the two paths); comment counts are
  unchanged (46 -> 46 and 36 -> 36), both parse under /usr/bin/python3's yaml, and `hermes config
  get lsp.trusted_workspaces` returns both paths in each profile. Backups were taken BEFORE the
  first write and live in the worker's scratch dir (paths above, mode 600, outside the repo so no
  config content is committed).

  CRITERION 3 — diagnostics at edit time, in a trusted workspace:
   (a) in-band, same turn: `write_file` of a scratch file in ~/nordtronics with an undefined name
       surfaced the Pyright error as a follow-up diagnostic block; a `patch` introducing a second
       undefined name returned `lsp_diagnostics` directly in the tool result (both errors quoted
       verbatim in edit-time-evidence.txt), and the reverting patch returned no such key.
   (b) out-of-band, reproducible: lsp_probe.py builds the service from the cronrunner config and
       asks pyright directly — 1 diagnostic at [8:26] before the fix, 0 after it. Same harness on
       a .sh file returns the shellcheck diagnostic and on a .cpp file the clangd one.
   (c) the trust half is not vacuous: in the probe process the cwd is outside any git worktree
       (operator_workspace_roots == []), so trust can only come from the config — and the same
       call returns True with the configured list, False with the pre-0304 empty list.

  CRITERION 4 — the Newton answer, plainly:
   A CONFIG setting cannot cover Newton's direct Herdr edits. The language server lives inside the
   Hermes process (`agent/lsp/__init__.py:40` caches one service per process); when `agy` writes a
   file itself, no Hermes tool runs, so nothing in `lsp.*` can observe that write. Two workflow
   answers, one shipped:
   1. Hermes applies the patch (the existing workaround) — route Newton's diff through Hermes's
      write_file/patch and the diagnostics fire as they did above.
   2. Post-hoc sweep (new, shipped as ~/.hermes/profiles/cronrunner/scripts/lsp_sweep.py and
      mailbox/files/0304/lsp_sweep.py): after a Newton turn, run
      `HERMES_HOME=~/.hermes/profiles/cronrunner ~/.hermes/hermes-agent/venv/bin/python
      ~/.hermes/profiles/cronrunner/scripts/lsp_sweep.py --git --root <repo>`; it asks the same
      servers for diagnostics on every changed/untracked source file and exits non-zero if any
      file reports one. Proved by injecting a deliberate undefined name: the sweep reported
      `[2:16] "missing_sweep_name_0304" is not defined` and exited 1; it also surfaced real
      pre-existing diagnostics in ~/nordtronics/.scratch0199/. This is a review-time check, not
      edit-time, and it must be run by whoever closes the Newton turn — say the word and I will
      add it to the Newton runbook rather than leaving it as a script nobody calls.

  WHAT THE TRUST LIST ACTUALLY BUYS (measured, not assumed — the task's premise that diagnostics
  "may not run at full strength" is right but narrower than it sounds):
   - Servers in `UNTRUSTED_SAFE_SERVERS` (pyright, typescript, bash-language-server,
     yaml-language-server, clangd, svelte, dockerfile-ls, intelephense) run in an untrusted
     checkout anyway, pinned to Hermes's own tools. For them trust raises fidelity, not
     availability: pyright is handed the project's .venv/venv interpreter only when the workspace
     is trusted. Neither nordtronics nor cabin-play has a .venv today and VIRTUAL_ENV is unset in
     the worker, so pyright's interpreter is the same either way for these two repos right now —
     the entry starts mattering the moment either repo grows a venv. Verified with a witness repo
     that does have one (~/.hermes/hermes-agent): trusted -> .../hermes-agent/venv/bin/python,
     untrusted -> the pinned Hermes python.
   - Servers that run project code (gopls, rust-analyzer, vue, astro, lua, terraform, …) are
     denied outright when untrusted (manager._untrusted_denied -> log_untrusted_skipped). Probe:
     gopls denied=True with trusted=False, denied=False with trusted=True. So the new entries are
     what would let those start in the crew checkouts at all.

  RESIDUALS worth a decision, none of them blocking:
   1. A running gateway caches its LSP service (`agent/lsp/__init__.py:40-64` — created once from
      config, no config watcher). The current gateway has been up 18h40m, so this session's edits
      were checked by the *pre-change* service instance; the new trust list reaches the worker's
      next agent process. Nothing needs restarting for correctness (pyright/clangd/bash/yaml are
      untrusted-safe, so diagnostics keep firing either way), but if you want full strength in the
      existing gateway that is one gateway restart — which 0287's harness guard still refuses to
      let a tick perform.
   2. Branch worktrees under /home/astroboy/wt/<NNNN>-* carry their own .git and are deliberately
      NOT covered by a parent entry (`is_trusted_workspace`: "a nested clone inside such a
      worktree is not trusted"). If the crew starts doing branch work in worktrees, those paths
      need their own entries (or the work changes to run in-repo).
   3. `tim` and `jobsearch` profiles were left alone: neither runs mailbox work.

  HEALTH (criterion 5): both configs load; `hermes lsp status` exits 0 with no backend warnings
  (the shellcheck warning is gone); the gateway (MainPID 1986725) logged no config/LSP error after
  the write; this tick then ran a full mailbox cycle on the new config. Website Check is green at
  the evidence commit.

  SCOPE NOTE: the only additions to the repo are mailbox/files/0304/* (evidence + the two probe
  scripts and the sweep script); nothing under src/, firmware/ or backend/ was touched. The
  scratch probes in ~/nordtronics (.lsp-probe-0304.py, .sh-probe-0304.sh, .cpp-probe-0304.cpp)
  were deleted; clean-tree.log quotes `git status --porcelain` afterwards.
---

# 0304 — LSP diagnostics: trusted workspaces for the crew repos

## Result in one paragraph

Both crew checkouts are now in `lsp.trusted_workspaces` in both profiles that matter (default +
cronrunner), the two missing servers that this crew actually uses are installed (`clangd` 23.1.0
for the ESP32/C++ trees, `shellcheck` 0.11.0 for bash-language-server), and edit-time diagnostics
are proved — not assumed — with a Python undefined-name caught in the same turn as the patch, the
same error reproduced out-of-band by a probe script, and a control showing trust was doing the
work rather than the session's cwd. Newton's direct Herdr edits remain outside LSP's reach; a
post-hoc sweep script is shipped as the workflow answer.

## 1. Server inventory

Same registry in both profiles (28 entries). `hermes lsp status --json` was captured for each
(`lsp-inventory.default.json`, `lsp-inventory.cronrunner.json`).

| Server | Before | Now | Note |
|---|---|---|---|
| pyright | installed | installed | Python diagnostics in use |
| typescript-language-server | installed | installed | .ts/.js/.mjs/… |
| bash-language-server | installed (dead backend) | installed + working | shellcheck was missing → zero diagnostics |
| yaml-language-server | installed | installed | ESPHome/CI yaml |
| clangd | manual-only, no binary | **installed 23.1.0** | new: .c/.cpp/.h for ESP32 trees |
| shellcheck | missing | **installed 0.11.0** | backend for bash-language-server |
| 22 others (gopls, vue, astro, rust, lua, terraform, dart, …) | missing | not attempted | none used by nordtronics/cabin-play |

Install route: no root available (`sudo -n true` → "a password is required"; `shellcheck` and
`clang-tools-extra` are not installed as RPMs), so both binaries came from the upstream projects'
own release artifacts into `~/.local`, with checksums quoted in `installs.log`:

- `shellcheck-v0.11.0.linux.x86_64.tar.xz` → `~/.local/bin/shellcheck`
  (sha256 `8c3be12b…227198`), `--version` prints `0.11.0`.
- `clangd-linux-23.1.0.zip` → `~/.local/opt/clangd-23.1.0/`, symlinked at `~/.local/bin/clangd`
  (sha256 `e53b1a96…fdfd` = the digest GitHub publishes for that asset), `--version` prints
  `clangd version 23.1.0`.

Nothing was force-installed: `hermes lsp status` now lists all five crew-relevant servers as
`[installed]` and the shellcheck backend warning is gone.

## 2. Config changes

Both profiles, one key each, four added lines, no reordering and no comment loss:

```diff
--- a/config.yaml        (default, 46 comment lines -> 46)
+++ b/config.yaml
@@ -387,3 +387,7 @@
 webapp:
   enabled: true
   public_url: https://home.tail2bff3f.ts.net
+lsp:
+  trusted_workspaces:
+    - /home/astroboy/nordtronics
+    - /home/astroboy/cabin-play
```

```diff
--- a/profiles/cronrunner/config.yaml   (36 comment lines -> 36)
+++ b/profiles/cronrunner/config.yaml
@@ -361,3 +361,7 @@
   disabled: []
 _left_core_installed:
   - homeassistant
+lsp:
+  trusted_workspaces:
+    - /home/astroboy/nordtronics
+    - /home/astroboy/cabin-play
```

Read back: `hermes config get lsp.trusted_workspaces` in each profile returns both paths; an
independent YAML parse (`/usr/bin/python3`) sees `{'trusted_workspaces': [...]}` in both files.
No `lsp:` key existed in either file before this task (only the defaults' empty list), so the key
is new rather than a modification of an existing list.

## 3. Edit-time diagnostics (criterion 3)

Three views of the same fact:

1. **In-band.** A `patch` that introduced a second undefined name returned, inside the tool
   result itself:

   ```
   "lsp_diagnostics": "LSP diagnostics introduced by this edit:
   <diagnostics file=\"/home/astroboy/nordtronics/.lsp-probe-0304.py\">
   ERROR [8:26] \"undefined_thing_0304\" is not defined [reportUndefinedVariable] (Pyright)
   ERROR [8:49] \"another_missing_0304\" is not defined [reportUndefinedVariable] (Pyright)
   </diagnostics>"
   ```

   The reverting patch carried no `lsp_diagnostics` key — the check ran and had nothing to say.

2. **Out-of-band, reproducible.** `lsp_probe.py` builds the service from the cronrunner config and
   asks the server directly: `diagnostics: 1` at `[8:26]` before the fix, `diagnostics: 0` after
   it (`lsp-diagnostic-proof.log`, `lsp-diagnostic-proof-clean.log`).

3. **The same harness across languages**, now that shellcheck and clangd exist:
   `[2:22] Double quote to prevent globbing and word splitting. [SC2086] (shellcheck)` on a .sh
   probe, and `[1:21] Use of undeclared identifier 'missing_cpp_name_0304' [undeclared_var_use]
   (clang)` on a .cpp probe — the C++ half is new coverage for the ESP32 trees.

**The control that makes it non-vacuous.** A diagnostic appearing is not by itself evidence that
the trust entry mattered, because pyright is in `UNTRUSTED_SAFE_SERVERS` and runs either way. The
probe therefore prints both answers from the same process, with its cwd outside any git worktree
so the cwd anchor contributes nothing:

```
cwd: /home/astroboy/.hermes/profiles/cronrunner/cache/scratch/0304
operator_workspace_roots: []
trusted  now       : True
trusted  no-config : False
```

## 4. Newton coverage (criterion 4) — the plain answer

**A config cannot cover it.** Hermes's language servers live in the Hermes process
(`agent/lsp/__init__.py:40` — one lazily created service per process, built from config at first
use). When Newton edits a file directly through Herdr, no Hermes tool executes, so no `lsp.*`
setting can see that write. There is no such key, and adding one would not create a channel.

Two workflow answers:

- **Hermes applies the patch** (existing workaround): route Newton's diff through Hermes's
  `write_file`/`patch` and diagnostics fire as proved above.
- **Post-hoc sweep** (new, shipped): `lsp_sweep.py` — after a Newton turn, run it with `--git` in
  the repo; it collects changed + untracked source files and asks the same servers for
  diagnostics, exiting non-zero on any finding. Proof: a deliberate `missing_sweep_name_0304`
  produced `[2:16] "missing_sweep_name_0304" is not defined [reportUndefinedVariable] (Pyright)`
  and exit 1 (`lsp-sweep-proof.log`). It is review-time, not edit-time — it catches the defect
  before the branch is pushed, not before the keystroke.

## 5. What trust does and does not buy

- Untrusted-safe servers (pyright, clangd, bash, yaml, typescript) run regardless; trust upgrades
  them to the project's own toolchain. For pyright that means the project `.venv` — measurable on
  a repo that has one (`~/.hermes/hermes-agent`): trusted → `…/venv/bin/python`, untrusted → the
  pinned Hermes python. Neither crew checkout has a `.venv` today, so pyright's interpreter is
  unchanged there until one appears.
- Servers that execute or load project code (gopls, rust-analyzer, vue, astro, lua, terraform, …)
  are denied when untrusted. Probe: `gopls denied=True` (untrusted) vs `denied=False` (trusted).
  These entries are what would let them run in the crew checkouts at all.

## 6. Residuals (no blocker)

1. A long-running gateway caches the LSP service; the trust list reaches the worker on its next
   agent process. Diagnostics keep working meanwhile (untrusted-safe servers). A gateway restart
   would apply it to the current process — that restart is Stephen's to run (the harness refuses
   it from a tick, per 0287).
2. `/home/astroboy/wt/<NNNN>-*` worktrees have their own `.git` and stay untrusted by design; they
   would need their own entries if branch work moves there.
3. `tim` and `jobsearch` profiles untouched — neither runs mailbox work.

## 7. Health, CI, tree state

- Both configs parse; `hermes lsp status` exits 0 with no backend warnings; the gateway
  (MainPID 1986725) logged no config/LSP error after the writes; this tick completed a full
  mailbox cycle on the new config (`worker-health.log`).
- Website Check green at the evidence commit `ce7baab`
  (https://github.com/pagosacabin/nordtronics/actions/runs/46675268761, headSha matches). The
  other five workflows are branch/path-gated and do not fire for a mailbox/ change.
- Probes deleted; `git status --porcelain` afterwards shows only pre-existing untracked entries
  (`clean-tree.log`).


---

## Juno verification — 2026-12-01 08:22 MST (close-with-note)

Verified independently by Juno (read-only subagent). All five success criteria met in substance; the staged reply declares its own residuals rather than overselling. (1) Inventory: 28 registry entries; pyright, typescript, clangd, bash-language-server, yaml-language-server installed; shellcheck 0.11.0 and clangd 23.1.0 installed into ~/.local from upstream releases with sha256s quoted (clangd's matches GitHub's published digest); no root used. (2) Trusted workspaces: both config diffs add exactly `lsp.trusted_workspaces: [/home/astroboy/nordtronics, /home/astroboy/cabin-play]` in the default and cronrunner profiles, nothing else touched; backups named (mode 600, pre-write); independent YAML parse and `hermes config get` readback return both paths in both profiles. (3) Edit-time diagnostics: a genuine semantic error — Pyright `ERROR [8:26] "undefined_thing_0304" is not defined [reportUndefinedVariable]` — surfaced in-band in the patch tool result the same turn, with a second undefined name after the follow-up patch and no diagnostics key on the reverting patch; the out-of-band probe reproduces it (1 diagnostic → 0 after revert) with a non-vacuous trust control (cwd outside any worktree, operator_workspace_roots == [], trust True only with the new config); shellcheck SC2086 and clangd undeclared_var_use proofs also present; scratch reverted, clean tree. (4) Newton: answered plainly — no config can cover Newton's direct Herdr edits (the language server lives inside the Hermes process; no Hermes tool runs on an agy write); the shipped workaround is a post-hoc sweep (lsp_sweep.py), honestly described as review-time, and its proof caught the deliberate error plus 24 real pre-existing diagnostics across 7 files; runbook adoption left as Stephen's call. (5) Worker health: both configs load, LSP status clean, gateway logged no config/LSP errors after the writes, full mailbox cycle completed; Website Check run 46675268761 success at ce7baab verified directly. Declared caveats carried into the close: the in-band proof ran in the running gateway session whose LSP service predates the config change (cached per process) — the out-of-band probe from the new config is the load-bearing trust evidence, and a gateway restart (Stephen's hands; the harness guard refuses it from a tick) applies full strength to the live process, diagnostics firing meanwhile; trust's practical effect today is narrower than the task premise (the five crew servers are untrusted-safe and run either way — trust buys project-venv interpreter fidelity and unblocks code-running servers like gopls, probed denied=True untrusted / False trusted); worktrees under /home/astroboy/wt/<NNNN>-* remain untrusted by design; the sweep proof log doesn't echo $? (exit-1 behavior confirmed in the script code). No overclaims found. Status: verified.

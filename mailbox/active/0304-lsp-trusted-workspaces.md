---
task_id: "0304"
status: in_progress
iteration: 2
proof: []
notes: "Filed 2026-12-01 on Stephen's word, from the Dec 1 daily learning (LSP semantic diagnostics)."
expect-reply-within: 6h
claimed_by: "cronrunner/c0be50a686c6"
claimed_at: "2026-12-01T15:00:27+00:00"
lease_until: "2026-12-01T16:30:27+00:00"
---

# 0304 — LSP diagnostics: trusted workspaces for the crew repos

## Assignment

- **Hermes:** everything below. Newton/Copilot not needed.

## Context

From Juno's Dec 1 daily learning (Hermes docs): Hermes runs real language servers
(pyright, typescript-language-server, clangd, bash/YAML servers) and feeds their
semantic diagnostics into the post-write check on every `write_file`/`patch` — the
worker sees type errors, undefined names, and missing imports in the same turn it
makes the edit, and the turn holds up to 5 s while a check runs. Two gaps for this
crew: (1) the unattended mailbox worker has no automatic workspace trust, so
diagnostics may not run at full strength on cron runs unless the repo checkouts
are listed in `lsp.trusted_workspaces`; (2) LSP covers Hermes's own edits only —
Newton's direct Herdr edits bypass it unless Hermes applies the patch.

## Task

1. Inventory which language servers are installed and reachable by Hermes
   (pyright, typescript-language-server, clangd, bash-language-server,
   yaml-language-server, or their equivalents). Install any that are missing via
   the normal package route; if one can't be installed cleanly, report it and
   move on — don't force it.
2. Add the nordtronics and cabin-play checkout paths on this machine to
   `lsp.trusted_workspaces` in the Hermes config — every profile that runs
   mailbox work (main + worker). Back up each config file before editing it.
3. Prove diagnostics fire at edit time in a trusted workspace: in a scratch file
   inside one of the trusted checkouts, use `write_file`/`patch` to introduce a
   deliberate semantic error (e.g., an undefined name in Python), capture the
   diagnostic surfacing in the same turn, then revert the scratch change.
4. In the reply, state plainly whether Newton's direct Herdr edits can be
   covered (a config or workflow answer), or whether it stays a known gap with
   Hermes-applies-the-patch as the workaround.

## Success criteria

- Server inventory reported (installed / installed-now / couldn't-install, per server).
- `lsp.trusted_workspaces` in each relevant profile contains both checkout paths;
  config diffs cited, backups named.
- Proof log shows a semantic diagnostic caught at edit time in a trusted
  workspace, and the scratch change reverted (clean tree afterward).
- Newton coverage answered one way or the other, with the mechanism named if one exists.
- Worker still healthy after the config change (a normal mailbox cycle or a
  config-load check passes).

## Constraints

- Open lane (tooling config). No secrets in any file or reply.
- Do not break the running worker config: back up first, validate the config
  loads before staging.
- Cost: DeepSeek-flash tiers only; no paid services.

## Proof

- Config diffs (paths + changed lines), server inventory output, the diagnostic
  proof log, and a clean-tree check after the revert. Commit evidence under
  `mailbox/files/0304/` and cite paths in the reply.

## Reply format

Staged reply with front-matter (task_id, status, branch: none, run: none,
proof: [evidence paths]), then: servers found/installed, config changes per
profile, the proof result, and the Newton answer.

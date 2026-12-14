# 0417 evidence bundle

- `skill-inventory.tsv` — all 122 skills installed in the default profile (~/.hermes/skills on
  2026-12-14), one row each: category, name, version, `used_views` (skill_view tool calls counted
  from ~/.hermes/state.db tool_calls), lines, description.
- `external-candidates.tsv` — external/community candidates researched per archetype with source,
  identifier, repo metrics from the GitHub API (stars/forks/license/last push), file/script counts,
  and the prompt-pattern scan result for SKILL.md.
- `profile-evidence.txt` — commands and outputs behind the profile-mechanics section (profile list,
  show, create --help, layout, isolation markers, toolset config, source docstring, kanban header).
- `commands.txt` — the exact commands run to produce the above.

Read-only task: no profile created, no config changed, no skill installed.

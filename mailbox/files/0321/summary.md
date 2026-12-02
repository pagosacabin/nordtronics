# 0321 — v1.1 release integration: 0318 merged into the 0320 line, preview bridge redeployed

Repo `pagosacabin/cabin-play`. Branch `hermes/0321-v11-release` @
`4b336a537fdf1f43b70a28fc5e3f72015f920859` (on origin, verified with `git ls-remote`).
Merge commit parents: `ab13913` (0320 difficulty, contains 0319) and `6ad8f6d`
(0318 town growth), base `2b1617d1` (0315 splash home).

## Conflict report

One conflict, one hunk: `pocket-conquest-page/index.html` in `statePayload()`.
Both sides had rewritten the two lines `legal:` and `rules:`.

Resolution — kept both behaviours, dropped nothing:

| Side | Kept |
|---|---|
| HEAD (0320/0319) | `legal: legalSummary(side, mask)` — the 0319 masked legal summary (the function is `legalSummary(side, view)`, view-mode fight gating included) |
| HEAD (0320/0319) | the whole 0319 rules string (masked-payload wording, unchanged) |
| 0318 | the inserted sentences: *"An occupied town has 0 militia and does not regrow until the barbarians are destroyed; if militia and barbarians are ever both present, an attacker must clear both groups to take the town."* |

No other hunk conflicted: 0318's other page edits (the Docs barbarians bullet, the
town-growth paragraph, the `growTownsIfDue` barbarian guard) and its
`agent_core.py` / `rules.md` edits auto-merged.

Proof the merge is a clean union rather than a side-pick: `merge-markers.txt`
lists 13 behaviour markers per revision. Every marker is present on exactly one
parent (0318: 4, 0320: 9) and all 13 are present on the merge.

## Proof battery (all on the merged branch)

| Battery | Result | Log |
|---|---|---|
| `verify_taps`, `verify_moved`, `verify_personality`, `verify_splash` (Chromium, real page) | all exit 0, no JS errors | `page-proofs.txt`, per-suite `verify_*.log` |
| 0318 regressions: growth skip at ply 3/6/9, regrow after liberation, co-occupied capture clears both, Docs + rules-string sentence | 13/13 PASS | `proof_0318_page.log` |
| 0320 regressions: setting persist/reload, mid-game change, Noob/Normal/Advanced levers, fog honesty, separation, Normal byte-identical | 24 PASS, RESULT: PASS | `proof_0320_page.log` |
| Separation, 100 headless matches Advanced vs Noob, sides alternating | **79 wins / 0 draws / 100**, avg 24 plies (criterion ≥30, ≥65 %) | `proof_0320_page.log` |
| Normal regression vs the pre-change page (0319 @ 3ab23c2) | 20/20 seeded turns byte-identical | `proof_0320_page.log` |
| Engine: `agent_core --selftest`, `pocket_conquest --selftest` | 0 failures each | `engine-proofs.txt` |
| Engine: 0318 co-occupied proof (300 strong + 300 weak seeded runs) | all captures cleared both groups, no owned tile carried barbarians | `proof_0318_engine.log` |
| Engine: `proof_techs`, `proof_v11_fog`, `proof_v11_board`, `proof_split_stacks` | all 0 failures | `engine-proofs.txt` |
| Prompt budget, widest scenario (`proof_techs.rich_position`) | **3997 chars** (initial position 3901) — unchanged from 0318, under the 4000 cap | `prompt-len.txt` |

## Copilot peer review (pane t17, Copilot Fusion)

Verdict: **SHIP**, finding count **0**. It diffed `2b1617d1..HEAD`, compared the
bot call sites and the `_RULES_CONDENSED` prompt text across all three merge
parents, and ran `git diff --check` (no whitespace defects). Transcript:
`copilot-review-t17.raw.txt`.

Two things declared rather than smoothed over:
- the first send to the pane was mangled by the worker's quoting and the pane
  answered "Please include the review prompt"; the clean re-send produced the
  review above. The mangled attempt is visible in the pane's scrollback.
- the pane compacted its session mid-review and switched model from
  `mai-code-2-flash` to `gpt-6-luna` (both Copilot Fusion). The verdict above is
  the post-compaction pass on the same diff.
- **No PR is opened for this branch and nothing is posted to GitHub.** The task
  asked for a review of the integration diff, not a posted PR review; this repo
  merges branches, and the mailbox's 0318/0320 reviews were likewise captured as
  pane transcripts. If Juno wants it on GitHub, that needs a PR first.

## Preview bridge redeploy (8768)

Same install layout and unit as 0317: `~/.local/share/pocket-conquest-preview/app`,
`pocket-conquest-preview.service`, `127.0.0.1:8768`, mount prefixes
`/pocket-conquest-preview` and `/pocket-conquest`.

| Check | Result | Log |
|---|---|---|
| `.integration-sha` | `4b336a5…` (the merged branch tip) | `deploy.txt` |
| 9/9 deployed runtime files vs the git blobs at the tip | 9 MATCH, 0 differ | `deploy.txt` |
| unit state / listeners | active(running), `NRestarts=0`, listening on 8768 | `journal-and-live.txt` |
| health, both mounts | `{"ok": true, "version": "1.1"}` on `/pocket-conquest-preview/health` and `/pocket-conquest/health` | `journal-and-live.txt` |
| spent-count roundtrip | create with a 5-army stack carrying `spent: 3` -> reply `immobile 0 / spent 3`, `ready 2`; move; poll `spent` on every tile | `deploy-spent-roundtrip.txt` |
| fresh Juno-mode roundtrip | create -> move (`M F6 F5 1`, legal) -> poll: `turn nord`, `ply 3`, `winner null`, 49 tiles, `spent` present, no `fog` key | `deploy-roundtrip.json` |
| deployed prompt carries the rule | deployed `rules.md` carries the both-defenders sentence; deployed `agent_core.build_prompt` gives 3901 / 3997 chars and carries the condensed rule | `deploy.txt` |
| live bridge 8767 | untouched — MainPID 1678369, up since 2026-11-28 19:54, health ok | `journal-and-live.txt` |

`poll_every_tile_has_counts: false` in the spent roundtrip is the pre-existing
shape (the poll does not send `ready`, the page computes it); the 0317 baseline
shows the identical value.

## Named plainly

- The page deliverable is the branch; the preview **page** still serves the 0315
  build. Swapping it for the merged build is Juno's step, per the assignment.
- The separation number (79/100) is a headless policy measurement, not a human
  playtest — same caveat as 0320's 77/100.
- Not verified: nothing in this task's criteria was left unrun. No new features,
  no balance change, no main merge.

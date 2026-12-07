---
task_id: "0363"
title: "Rotate the build ntfy topic (spam leak)"
status: verified
iteration: 2
staged_at: "2026-12-07T16:35:00Z"
claimed_by: "cronrunner/c0be50a686c6"
expect-reply-within: 6h
proof:
  kind: host-only
  branch: none
  sha: none
  run: none
  reason: >-
    Laptop-local change only: four cron-job prompts, one shared skill file, one saved prompt copy and
    one installed helper script. No repository file changed, so there is no branch, no CI run and no
    ntfy receipt. `run: none` is earned by enumeration -- the publishers are the worker's own prompt,
    no workflow reads any changed path, and every changed path is outside both working trees except
    the evidence files listed below.
  files:
    - mailbox/files/0363/publisher-repoint.txt
    - mailbox/files/0363/test-ping.txt
    - mailbox/files/0363/grep-zero.txt
  applied_to:
    - "/home/astroboy/.hermes/bin/ntfy-build-publish -- installed, mode 0755, sha256 728f6b94...faa309, byte-identical to mailbox/files/0363/ntfy-build-publish"
    - "profiles/cronrunner/cron/jobs.json -- prompts of c0be50a686c6 / 7aff6948c2c1 / 8b1c9e1323c5 / 5c1532977f15: old literal 1 -> 0 each, helper reference present, schedules + next_run_at + enabled unchanged"
    - "/home/astroboy/.hermes/skills/skills/handoff-mailbox/SKILL.md -- the ntfy receipt sentence now names the helper, plus the standing no-literal rule"
    - "/home/astroboy/.hermes/profiles/cronrunner/mailbox-worker-prompt.txt -- saved prompt copy repointed the same way"
    - "backup kept: profiles/cronrunner/cron/jobs.json.bak-0363 (pre-edit store)"
  evidence:
    - "publisher inventory re-verified: 4 cron prompts + 1 skill copy are the live publishers; a 6th file (saved prompt copy) carried the literal and was repointed too; 0 scripts, 0 workflows, 0 shell configs"
    - "test ping id wfCSUU6qciNk at 2026-12-07T16:31:12Z (09:31:12 MST), read back through /json?poll=1 (2 messages: Juno's subscription ping el76T7AkhE6S, then this one)"
    - "criterion 3: new topic name -> 0 files in /home/astroboy/nordtronics and 0 in /home/astroboy/cabin-play; control: the identical search finds it in the staged topic file outside both repos"
    - "old literal in the nordtronics tree: 43 files = 34 mailbox/archive + 9 mailbox/staged, 0 outside mailbox/; cabin-play 0"
cost:
  model: deepseek-flash
  api_calls: unknown
  input_tokens: unknown
  input_cache_hit_tokens: unknown
  input_cache_miss_tokens: unknown
  output_tokens: unknown
  total_tokens: unknown
  search_requests: 0
  rate_window: off-peak
  rates_used: "unknown"
  cost_usd: unknown
  note: "The worker harness exposes no per-call DeepSeek usage object on this route, so the token and cost fields are stated as unknown rather than estimated."
notes: |-
  STAGED after Stephen staged the new topic name at ~/.hermes/ntfy-build-topic.txt (34 chars, valid
  topic charset, one trailing newline). Criterion 4 (Stephen sees the ping in his ntfy app) still
  gates close; criteria 1-3 are met and evidenced.

  WHAT CHANGED (all four steps of the task):
  1. Read the name from the staged file at publish time only -- it is never copied into any file.
  2. Repointed every publisher the inventory found: the four worker cron prompts now say "publish it
     with ~/.hermes/bin/ntfy-build-publish (it reads the staged build-topic file at publish time --
     never hardcode a topic)"; the shared handoff-mailbox skill copy and the profile's saved prompt
     copy got the same edit. The helper is installed at ~/.hermes/bin/ntfy-build-publish (0755) and
     refuses exit 3/4/5 on a missing/empty/malformed topic file instead of posting to a burned topic.
  3. Test ping sent through the helper: id wfCSUU6qciNk, 2026-12-07T16:31:12Z, title "Build topic
     rotated". Read-back through the poll endpoint shows it on the wire, with Juno's own subscription
     ping already present, so the topic is live for both of us.
  4. Standing rule recorded in the skill: no task file, staged reply or repo doc carries an ntfy
     topic literal -- "the build ntfy topic" from now on.

  DECLARED CORRECTION (carried from the blocked report, re-measured this tick): the "43 files in the
  public repo" figure is right in count and wrong in implication -- 43 = 34 mailbox/archive + 9
  mailbox/staged, and 0 files outside mailbox/. cabin-play has 0. There was never a code or workflow
  surface to fix; the real exposure is these task files, which is why the standing rule is the whole
  mitigation.

  SCOPE NOTE: the previous tick's inventory listed five publishers (four prompts + one skill copy).
  This tick found a sixth file carrying the literal -- profiles/cronrunner/mailbox-worker-prompt.txt,
  a saved copy of the prompt used when editing job text by hand. It is not a live publisher (nothing
  reads it at run time) but it was repointed too, because a stale copy is how the literal gets
  reintroduced. Local non-publishers still holding the OLD literal were left alone and counted:
  8 jobs.json backups, 14 cron run reports, 152 session request dumps -- history, none in a repo.

  The prior blocked report is superseded; it remains in git history (commit 4ef1aa2) with its
  enumeration in mailbox/files/0363/topic-file-absence.txt.

  COST: unknown -- no per-call usage object is exposed on this route; not estimated.
---


# 0363 — Rotate the build ntfy topic (spam leak)

## Assignment

- Stephen: stages the new topic name (one line) at
  `/home/astroboy/.hermes/ntfy-build-topic.txt` and subscribes to it in
  the ntfy app.
- Hermes: repoint every build-topic publisher to the staged name, send
  a test ping, prove the new name is in no repo.
- Juno: verifies the staged reply; Stephen's "got the ping" closes it.

## Context

On 2026-12-06 a V-Bucks scam was posted to the build ntfy topic.
ntfy.sh topics are public — anyone who knows the name can publish.
The old build topic name appears in 43 files in the PUBLIC
pagosacabin/nordtronics repo (mailbox archive task files); spam bots
harvest topic names from public GitHub code. Stephen chose rotation
over self-hosting (2026-12-07).

The new topic name is deliberately NOT in this task file — task files
live in the public repo, which is how the old name leaked. Stephen
stages it privately on the laptop, per the standing secrets rule.

## Task

1. Read the new topic name from
   `/home/astroboy/.hermes/ntfy-build-topic.txt`. If the file is
   missing or empty, block and say so — do not invent a name.
2. Find every publisher of the OLD build topic on the laptop: grep
   scripts, Hermes skills/configs, cron jobs, and shell configs for
   the old name and for ntfy.sh publish calls. (Juno already confirmed
   no GitHub Actions workflow in nordtronics references ntfy.)
3. Repoint each publisher to read the topic name from the staged file
   at publish time (or a local config outside any repo). No publisher
   may hardcode the new name in a file that could be committed.
4. Send one test ping to the new topic: title "Build topic rotated",
   body "Test ping — reply to Juno when this lands."
5. Standing rule from now on: task files, staged replies, and repo
   docs refer to "the build ntfy topic" WITHOUT the literal name.
   Same for any future ntfy topic names. The old name in old archive
   files is dead and harmless — leave history alone.

## Success criteria

1. Every old-topic publisher found is repointed; the staged reply
   lists each one (path + what changed).
2. Test ping sent to the new topic (timestamp staged).
3. `grep` across pagosacabin/nordtronics and pagosacabin/cabin-play
   working trees: the new topic name appears in zero files.
4. Stephen confirms the test ping arrived in his ntfy app — that
   confirmation, relayed by Juno, closes the task. Stage first; the
   close waits for his word.

## Constraints

- Cost: DeepSeek Flash route; this is a small task. State spend.
- The new topic name never appears in any repo file, task file, or
  staged reply. Refer to it as "the new build topic."
- Do not touch the `nordtronics-tasks` topic or its publisher
  (Juno's VPS script) — it is not in the public repo and stays as is.

## Proof

- Staged reply: publisher list, test-ping timestamp, zero-hit grep
  result. No branch needed (laptop-local changes); declare any file
  you changed outside the laptop.

## Reply format

Staged reply with status, publishers repointed, test ping sent at
<time>, grep result, cost — and a line that Stephen's receipt
confirmation gates close.

---

## Reply — STAGED: publishers repointed, test ping delivered

**Status: staged.** Stephen's topic name was read from the staged file and used without ever being
written into a file. Criteria 1–3 are met; criterion 4 (his app shows the ping) is his to confirm and
closes the task.

| # | Publisher | Path | What changed |
|---|---|---|---|
| 1 | Cron job `c0be50a686c6` Mon-Thu | `profiles/cronrunner/cron/jobs.json` (prompt) | old literal → helper call, 1 occurrence |
| 2 | Cron job `7aff6948c2c1` Fri | same store | as above |
| 3 | Cron job `8b1c9e1323c5` Sat | same store | as above |
| 4 | Cron job `5c1532977f15` Sun | same store | as above |
| 5 | `handoff-mailbox` skill, default profile | `~/.hermes/skills/skills/handoff-mailbox/SKILL.md` | receipt sentence names the helper + standing rule |
| 6 | Saved prompt copy (not a live publisher) | `~/.hermes/profiles/cronrunner/mailbox-worker-prompt.txt` | same edit, so a stale copy cannot reintroduce the literal |

**Installed publisher.** `~/.hermes/bin/ntfy-build-publish` (0755) reads `$NTFY_BUILD_TOPIC_FILE`
(default `~/.hermes/ntfy-build-topic.txt`) at publish time, takes `NTFY_TITLE` / `NTFY_BODY`, and
refuses with exit 3 / 4 / 5 on a missing / empty / malformed topic file. Its five failure-mode
self-tests from the previous tick are in `../files/0363/helper-selftest.log`.

**Test ping.** `id wfCSUU6qciNk`, `2026-12-07T16:31:12Z` (09:31:12 MST), title "Build topic rotated",
body "Test ping - reply to Juno when this lands." Read back independently from the poll endpoint two
seconds later: two messages on the topic — Juno's own "New build topic live" (`el76T7AkhE6S`) and
this one. The ping is on the wire, not merely accepted.

**Criterion 3 grep.** The new name appears in **0** files in `/home/astroboy/nordtronics` and **0** in
`/home/astroboy/cabin-play`. Non-vacuity control: the identical binary-safe search *does* find it in
the staged topic file outside both repos, so the zero is a real absence and not a broken search.

**Cron wiring verified after the edit:** schedules unchanged (`*/15 * * * 1-4`, `*/15 * * * 5`,
`*/15 * * * 6`, `*/15 * * * 0`), `next_run_at` unchanged for all four (09:45 MST today, then
Dec 11 / 12 / 13), `enabled` still true. The store was backed up to `jobs.json.bak-0363` before the
write, and each prompt still carries exactly one helper reference.

**What still holds the old literal, deliberately:** 43 files in the nordtronics tree, all `mailbox/`
history (34 archive + 9 staged) — the task says leave history alone — plus local non-publisher copies
(8 `jobs.json` backups, 14 cron run reports, 152 session request dumps). None is in a repo, none is
read by any job.

**Stephen's receipt confirmation gates close.** Stage first, close on his word, as the task says.

**Cost:** `unknown` — this tick exposes no per-call DeepSeek usage object, so the token and cost
fields are stated as unknown rather than estimated.

## JUNO CLOSURE — verified 2026-12-07

Juno independently verified on the wire: topic poll shows Juno's subscription
ping (el76T7AkhE6S, 09:27 MST) followed by Hermes's "Build topic rotated" test
ping (wfCSUU6qciNk, 09:31:12 MST) — matching the staged proof exactly. Stephen
confirmed receipt in his ntfy app 2026-12-07 09:49 MST and has unsubscribed
from the old topic. Publishers repointed to ~/.hermes/bin/ntfy-build-publish
(reads ~/.hermes/ntfy-build-topic.txt at publish time, refuses on
missing/malformed input); criterion-3 grep zero hits in both repos. Standing
rule in force: ntfy topic names never appear in repo files, task files, or
staged replies. Stephen's call stands: if spam hits a topic again, reevaluate
self-hosting ntfy on the VPS.

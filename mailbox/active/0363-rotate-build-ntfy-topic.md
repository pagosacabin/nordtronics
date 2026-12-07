---
task_id: "0363"
status: in_progress
iteration: 2
proof: []
expect-reply-within: 6h
notes: |
  UNBLOCKED 2026-12-07 09:25 MST -- Stephen staged the new topic name at
  /home/astroboy/.hermes/ntfy-build-topic.txt (screenshot-verified by Juno: mkdir/echo ran
  clean in his laptop zsh). Hermes: proceed with step 3 (repoint the 4 cron prompts + the
  one skill copy to read the staged file), step 4 test ping, step 5 standing rule. Stephen's
  app subscription is his parallel step; the test ping confirms it. Original blocked report
  preserved below.

  STEP 1, THE BLOCK: `ls -l /home/astroboy/.hermes/ntfy-build-topic.txt` -> "No such file or
  directory". Enumerated rather than assumed, because a false "missing input" report is as bad
  as inventing a name: (a) `ls -la ~/.hermes/*.txt` -> only openrouter-api-key.txt and wifi.txt;
  (b) `find $HOME -maxdepth 4 -iname 'ntfy*' -o -iname '*build*topic*' -o -iname '*topic*.txt'`
  -> 3 hits, none a topic file (a plugin-catalog yaml, this task file, an old receipt json);
  (c) ~/.hermes files modified since 2026-12-05 -> no topic file among them; (d) the build-topic
  literal appears nowhere new under $HOME outside the publishers listed below. Verbatim commands
  and output: mailbox/files/0363/topic-file-absence.txt. I did not invent a name.

  STEP 2, DONE -- THE COMPLETE PUBLISHER INVENTORY (this is the part that does not need the
  name). Evidence: mailbox/files/0363/publisher-inventory.txt.
   - 4 cron job prompts are the ONLY live publishers, and they are the worker's own prompt:
     c0be50a686c6 (Mon-Thu), 7aff6948c2c1 (Fri), 8b1c9e1323c5 (Sat), 5c1532977f15 (Sun), each
     carrying the literal exactly once in its "ntfy receipt" step. No other profile's cron store
     carries it (~/.hermes/cron/jobs.json: 0 hits).
   - 1 local skill copy: ~/.hermes/skills/skills/handoff-mailbox/SKILL.md:132 (default-profile
     shared skills dir). The worker's OWN copy under profiles/cronrunner/skills/... is already
     name-free (0 hits), so the running profile's skill is not a publisher.
   - 0 scripts, 0 CI workflows, 0 shell configs: no ntfy reference in ~/bin, ~/.local/bin,
     any profile scripts dir, ~/.bashrc/.bash_profile/.profile/.zshrc, and no file outside
     mailbox/ in either working tree mentions it. So there is no build script on this host to
     repoint -- the receipt has always been published by hand from the prompt's instruction.

  DECLARED CORRECTION to the task's context. "The old build topic name appears in 43 files in
  the public repo" is right in the count and wrong in what it implies. Measured this tick:
  43 files total = 34 in mailbox/archive/ + 9 in mailbox/staged/, and 0 files outside mailbox/.
  Every hit is mailbox history, exactly as the task's step 5 says to leave alone; there is no
  code, doc or workflow hit to fix. The harvest surface is therefore the task files themselves,
  which is why the standing rule (no literal in any task file or reply) is the whole mitigation.

  WHAT IS READY BUT NOT APPLIED (deliberately, so no publisher is left half-wired):
   - A name-free publisher helper, mailbox/files/0363/ntfy-build-publish, reads the topic from
     $NTFY_BUILD_TOPIC_FILE (default ~/.hermes/ntfy-build-topic.txt) at publish time and refuses
     on missing (exit 3) / empty (exit 4) / malformed (exit 5) instead of silently posting to a
     dead public topic. Self-tested in 5 cases, all discriminating:
     mailbox/files/0363/helper-selftest.log. NOTHING WAS PUBLISHED -- every case ran with
     NTFY_DRY_RUN=1 and used a placeholder name, not either real topic.
   - The exact edit queued for each of the 4 prompts + SKILL.md:132: replace the literal with
     "publish the receipt with ~/.hermes/bin/ntfy-build-publish (never hardcode the topic)".
     I did not apply it: with the topic file absent, the helper would exit 3 on the next build
     task and that build's receipt would fail mid-task, which is a worse state than the current
     one until Stephen stages the name. Steps 3-5 are all ~10 minutes once it exists.

  CRITERION 3 IS VACUOUS UNTIL THE NAME EXISTS: "grep the two working trees for the new name,
  zero hits" cannot be run against a name nobody has stated, and a grep for an unknown string
  would pass trivially. Same for criterion 2's ping. So criteria 2 and 3 are unattainable this
  run for the same single reason, and criterion 4 (Stephen's receipt) is downstream of 2.

  COST: unknown -- this tick exposes no per-call DeepSeek usage object, so token and cost fields
  cannot be stated as usage rather than an estimate.
claimed_by: "cronrunner/c0be50a686c6"
claimed_at: "2026-12-07T15:18:10+00:00"
lease_until: "2026-12-07T16:48:10+00:00"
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

## Reply — BLOCKED at step 1: the topic file is not staged (no `proof:` block)

**Status: not staged, deliberately.** `/home/astroboy/.hermes/ntfy-build-topic.txt` does not
exist, and step 1 says to block and say so rather than invent a name. The absence is enumerated,
not assumed: `ls -l` on the path, `ls ~/.hermes/*.txt`, a `find $HOME -maxdepth 4` for
ntfy/build-topic/topic-named files, a modified-since listing for `~/.hermes`, and a sweep for the
old literal — all quoted in `../files/0363/topic-file-absence.txt`.

**What this run did finish: the publisher inventory, which needs no name.**

| # | Publisher | Location | Carries the literal |
|---|---|---|---|
| 1 | Cron job `c0be50a686c6` Mon-Thu worker | `profiles/cronrunner/cron/jobs.json` (prompt) | 1× |
| 2 | Cron job `7aff6948c2c1` Fri worker | same store | 1× |
| 3 | Cron job `8b1c9e1323c5` Sat worker | same store | 1× |
| 4 | Cron job `5c1532977f15` Sun worker | same store | 1× |
| 5 | `handoff-mailbox` skill, default profile | `~/.hermes/skills/skills/handoff-mailbox/SKILL.md:132` | 1× |

There is **no sixth**: zero build scripts, zero GitHub Actions workflows, zero shell configs, and
the worker profile's own skill copy is already name-free. The receipt has always been published
by hand from the prompt's instruction — that is why the whole inventory is four prompts and one
doc line.

**Declared correction to the context.** The "43 files in the public repo" figure counts right but
implies a code surface that does not exist: 43 = 34 `mailbox/archive/` + 9 `mailbox/staged/`,
with **0** files outside `mailbox/`. All of it is the history step 5 tells me to leave alone. The
real exposure is the task files themselves, which is exactly what the standing "never write the
literal in a task file or reply" rule covers — so this reply says "the build ntfy topic"
throughout.

**Ready, verified in form, not applied.** `../files/0363/ntfy-build-publish` reads the name from
`$NTFY_BUILD_TOPIC_FILE` at publish time and refuses on missing / empty / malformed input instead
of silently posting to a public topic whose name is now burned. Five self-test cases (one per
failure mode plus a dry-run success and a CRLF case) are in `../files/0363/helper-selftest.log`;
every case ran dry, so **nothing was published to any topic by this tick**. I did not install the
helper or edit the five publishers: until the topic file exists the helper would exit 3 and a
build task's receipt would fail mid-task, which is a worse state than today's. Steps 3–5 are about
ten minutes of work once the name lands.

**DECISION OWED:** Stephen stages the new topic name, one line, at
`/home/astroboy/.hermes/ntfy-build-topic.txt`, and subscribes to it in the ntfy app. Then: install
the helper, repoint the four prompts and `SKILL.md:132`, publish the test ping through it, and run
the criterion-3 grep for real (it is vacuous against a name nobody has stated — as is the ping).

**Cost:** `unknown` — this tick exposes no per-call DeepSeek usage object, so the token and cost
fields cannot be stated as usage rather than an estimate.

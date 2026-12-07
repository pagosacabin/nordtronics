---
task_id: "0363"
status: in_progress
iteration: 2
proof: []
expect-reply-within: 6h
notes: ""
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

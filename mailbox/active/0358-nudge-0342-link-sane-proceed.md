---
task_id: "0358"
status: in_progress
iteration: 2
proof: []
expect-reply-within: 6h
claimed_by: "cronrunner/c0be50a686c6"
claimed_at: "2026-12-05T11:52:00+00:00"
notes: "claim"
---

# 0358 — Nudge: 0342 console link sane, proceed to press checkpoint

auto-nudge-for: 0342

## Assignment

- Hermes: run 0342 steps 1–2 up to the staged press checkpoint.
- Juno: cue Stephen's press when he is up (Saturday shift 08:00–16:00 MST; do not expect a press before he is home and ready).
- Stephen: one press, only when Juno cues him.

## Context

0342 was blocked on the FT232R console link delivering an impossible
stream. The 2026-12-05 03:22 MST re-probe found the link sane again
(254 B/10s, whole lines, swap #6249, shuffled 2/2) — owed item (a),
the reseat/sane-capture precondition, is cleared. Remaining per 0342:
Juno's cue + Stephen's press for the clean criterion-1 sequence, then
the 0334 staging.

## Task

1. Re-verify the sane capture rate briefly (whole lines, rate under
   ~11.5 kB/s) and stage that reading.
2. Run 0342 step 1: read the report partition (`rep`), declare what
   evidence of Stephen's two Dec 2 presses survives; list the card
   (`list`) and reconcile the library against Stephen's intentional
   delete (the mooning shot stays deleted).
3. Stage the criterion-1 checkpoint: "awaiting Stephen's press" —
   bench build confirmed on the frame, exactly what the one press
   should do, and what you will read afterward. Stop there; Juno cues
   Stephen, and the press happens on his timing (after his Saturday
   shift at the earliest).
4. Update 0342's notes: link-sane evidence, rep/list findings, and the
   checkpoint state. The DECISION OWED becomes solely the cued press.

## Success criteria

1. Sane-rate reading staged with numbers.
2. `rep` + `list` findings staged; library reconciled against the
   intentional delete.
3. Press checkpoint staged and 0342 notes updated; no press requested
   from Stephen by Hermes directly — Juno cues.
4. Nothing flashed, no card writes beyond what 0342 already authorizes
   at this step (reads only until the cued sequence).

## Proof

- Capture-rate reading; rep/list output excerpts; checkpoint text.

## Reply format

Update 0342 in place and stage the checkpoint; this nudge closes when
the checkpoint is staged.

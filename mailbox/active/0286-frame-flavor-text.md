---
task_id: "0286"
status: in_progress
iteration: 2
proof: []
notes: "Filed 2026-11-28 on Stephen's word ('I already like your sass do it'). Flavor text for the frame's prompts — Stephen's call, and he was explicit that flavor text matters especially here. All ten lines he loved go in; the prompt rotates through them."
expect-reply-within: 24h
---

# 0286 — Living frame: flavor text on the keep/discard and delete prompts

## Context

The living frame's prompts are plain right now ("do you want to delete this
picture", "this picture is not good enough"). Stephen wants them to have
personality — fun and spicy flavor text, his words. He loved all ten lines
below and said to put them in.

The two prompts:
- **Keep/discard**, shown after a shoot: keep the just-shot photo or discard
  it.
- **Hold-to-delete**, shown while holding the button to delete the photo
  currently on screen.

## Task

1. Work on a new branch hermes/0286-flavor-text in pagosacabin/cabin-play.
   Commit to cabin-play (play project — never nordtronics). Push via SSH;
   gh.py cannot write to cabin-play.
2. Replace the prompt question text with rotating flavor lines. Use these
   exact strings — Stephen's picks, do not reword them:

   Keep/discard prompt (after a shoot):
   - "Keeper or kindling?"
   - "Wall-worthy, or bin it?"
   - "Frame it or forget it?"
   - "Keep it, or it never happened?"
   - "Worth the wall space?"

   Hold-to-delete prompt:
   - "Shred it? No take-backs."
   - "Nuke it from orbit?"
   - "This one's getting the boot. Sure?"
   - "This one's getting evicted."
   - "Last showing for this photo."

3. Rotation: each time a prompt appears, show a different line from its set,
   cycling through the full set (round-robin or random — state which you used).
   Every line in each set must get shown over time; no line is dead.
4. The action stays clear: the Keep/Discard choices keep their labels, and
   the hold-to-delete behavior (hold duration, what counts as a delete) does
   not change. Only the prompt question text changes. Nothing else about the
   prompts, the slideshow, or the camera flow changes.
5. Verify the lines fit the prompt area on the 640x480 portrait display —
   no truncation or overflow. If a line is too long to render cleanly, say
   so in the reply and propose the shortened wording; do not silently cut a
   line.
6. Build, flash, and exercise both prompts on the frame (shoot → keep/discard
   prompt; hold-to-delete on a displayed photo). This is a bench task.
7. Open lane (frame display): generic review. Copilot's monthly quota is
   exhausted until Nov 30 at 5 PM — use a substitute reviewer as 0280/0281
   did (Antigravity or NVIDIA nemotron; note which model answered), and
   record that a Copilot pass is owed when the quota resets Nov 30.

## Success criteria

- Both prompts show flavor lines, rotating through the full set of five each.
- Keep keeps, discard discards, hold-to-delete deletes — the behavior is
  unchanged, only the wording is new.
- All ten lines render fully on the frame's display with no truncation.
- Firmware builds clean, flashes, and runs on the frame (shipped build, same
  as 0280/0281).
- Code committed to cabin-play on the new branch.

## Constraints

- The DeepSeek key never leaves `~/.hermes/` and never appears in code, the
  task file, or the staged reply. (No model calls are expected for this task.)
- Newton pools are empty (Gemini 0%, Claude/GPT 0%, reset Dec 4) — Hermes
  does the bench work directly; declare the deviation in the reply, same as
  0280/0281/0282.
- Use the exact strings in this spec. Do not reword, soften, or corporate-
  polish them — Stephen chose the wording.
- Do not change the prompt behavior, the hold durations, or any other
  firmware behavior. Text only.
- Do not reboot the laptop — 0262/0264 own the reboot.

## Proof

- Branch/commit on cabin-play.
- Bench log: build + flash output, and the prompt exercise showing the flavor
  lines displayed (publish/swap log or serial log naming the string shown),
  plus keep/discard/delete each working once on the new build.
- Panel pixels cannot be verified from the laptop (no VGA capture) — the log
  is the proof of what displayed, as in 0282. State that honestly.
- Review verdict (substitute; Copilot pass owed Nov 30 recorded).

## Reply format

Short report: the two prompt string sets as implemented, the rotation
mechanism used, the bench log (build, flash, both prompts exercised), the
review verdict, and any line that did not fit (with the proposed shorter
wording, if any).

## Assignment

Hermes does the bench work directly (frame firmware stays with Hermes) and
stages the reply. Substitute reviewer reviews now; Copilot pass is owed when
quota resets Nov 30. Juno verifies independently.

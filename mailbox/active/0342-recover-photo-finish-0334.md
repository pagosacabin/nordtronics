---
task_id: "0342"
status: in_progress
iteration: 2
blocked: true
proof: []
notes: |
  BLOCKED — no proof block, nothing staged, and no criterion touched. DECISION OWED: a working
  console link plus Stephen's cued presses. This task needs Juno to cue Stephen at each
  checkpoint, so it cannot complete unattended in any case; what this run adds is that the
  console path itself is currently unusable, so even step 1 (a read-only `rep` / `list`) could
  not be done.

  THE CONSOLE LINK IS DELIVERING AN IMPOSSIBLE STREAM (evidence:
  ../files/0342/console-probe-2026-12-02.txt). The frame is still attached
  (/dev/serial/by-id/usb-FTDI_FT232R_USB_UART_A5069RR4-if00-port0 -> /dev/ttyUSB0), and at
  115200 the port produced 4,993,798 bytes in 25 s (~200 kB/s -- 17x what 115200 8N1 can carry)
  as two alternating line FRAGMENTS ('live : show 0 (shuffled 1/1)' x 89,168 and
  'uld have mixed 80)' x 89,167), i.e. every line arrives cut mid-string. pyserial at the same
  rate gave 3,756,032 bytes in 5 s (~751 kB/s) of NUL/high-bit bytes; at 921600 the line is
  garbage. This is the harness-fault signature already recorded in the handoff-mailbox skill
  (impossible byte rate + high-bit pattern = the capture path, not the board), and it is NEW
  since 17:20 MST: 0337 took a clean 22 s / 744 B capture from this same adapter two hours ago.
  So the adapter, its cable or the host USB path has degraded since; re-seat it and re-check
  (rate under ~11.5 kB/s, whole lines) before reading anything.

  WHAT THE 115200 WINDOW DID SHOW: the app was alive and swapping (swap #235, then #236;
  'photo requested at px 10240 ... mixed lines 0'), so the frame is not dead and not crash-looping.
  No ESP-ROM banner appeared in that window, so the stty+cat probes did not reset it. The
  pyserial probe DOES assert DTR/RTS and may have reset the frame -- declared. Nothing was
  flashed, no card was written, no command was sent.

  NOT DONE, and deliberately: no `rep` (the report partition was not read), no `list` (the card
  was not listed, so the library is NOT reconciled against Stephen's intentional delete), no
  checkpoint staged, no flash. Quoting anything from that capture as the frame's output would
  be quoting a broken instrument.

  NEXT RUN NEEDS, in order: (1) a re-seated adapter with a verified sane capture rate;
  (2) Juno's cue + Stephen's press for the clean criterion-1 sequence (bench build already on the
  frame, per 0339); (3) then the 0334 staging this task exists to produce. 0334 and 0337 stay
  parked exactly as they are; their DECISION OWED is unchanged and 
  0358 FINDINGS (2026-12-05 04:55 MST) -- appended by the 0358 tick; the DECISION OWED below is
  unchanged except that owed item (a) is now spent and the read step needs a bench reflash first.
   - THE IMPOSSIBLE-STREAM VERDICT IN THIS FILE IS WRONG, and the fix is a second read, not a
     re-seat: the first read after a period with no reader returns a duplicated replay (621,712
     B/s over 10 s, 163,445 copies of one line; reproduced deliberately after 200 s idle as 41,061
     B/s of a repeated tail fragment). The identical command run immediately after gives 254 B in
     10 s, whole lines, no boot banner. The by-id symlink has not changed since 2026-12-02 15:29
     MST; nothing was re-seated. Evidence: ../files/0358/rate-probes.txt.
   - OWED ITEM (a) IS CLEARED IN A STRONGER FORM THAN THE 03:22 NOTE CLAIMED: the link is not merely
     'sane now', its earlier failure mode is characterised and avoidable (read twice).
   - BUT THE READ STEPS CANNOT RUN: the frame is NOT on a CARDCTL build. `rep`, `help` and `list`
     produce no echo and no reply over a single non-resetting open. The only firmware artifact on
     the host is the shipped env built 2026-12-04 09:52 (0 'cardctl' strings), one minute before
     /dev/ttyUSB0's node timestamp (09:53). So step 1 (`rep`/`list`) needs n16r8-photo-bench
     reflashed, which 0358 forbade and which reboots the frame. Evidence:
     ../files/0358/cardctl-channel-probe.txt, frame-state.txt.
   - STEP 1's 'what survives of Stephen's Dec 2 presses' IS ANSWERED FROM SOURCE, and the answer is
     NOTHING: main.c:123/157/391-395 erases the whole 64 KiB report partition at the first write of
     every boot (write_report() is called unconditionally before panel_start), so the partition
     holds only the current boot's lines -- and the frame has booted at least three times since
     (0339's esp_restart on 2026-12-02 23:45 MST, this task's DTR/RTS pyserial probe on 2026-12-03,
     the 2026-12-04 09:52 rebuild+upload). Consequence for the plan: `rep` is only meaningful in the
     SAME boot that produced the evidence, and flashing the build that provides `rep` wipes the
     partition -- so the order must be flash -> press -> rep, never rep -> press.
   - Library by count only (no `list`): 2 frames ("shuffled 1/2" and "shuffled 2/2" in the app's own
     lines), no frame restored, so the intentional delete stands; names/sizes/next index are
     unread until CARDCTL is back.
   - For step 4: the frame is already on the shipped build, so that end state is the current state,
     not a future one.
expect-reply-within: 6h
claimed_by: "cronrunner/c0be50a686c6"
claimed_at: "2026-12-03T00:43:37+00:00"
lease_until: "2026-12-03T02:13:37+00:00"
---

# 0342 — Finish 0334's bench criteria (photo recovery dropped by Stephen)

## Assignment
- Hermes: read surviving report evidence; complete 0334 criteria 1 + 3 with cued presses; reflash shipped env; final store; stage 0334.
- Stephen: presses only when Juno cues him; he will retake the Bethany photo on the shipped build afterward.
- Juno: verify 0334, relay cues, confirm the frame is back on the shipped build.

## Context
0339's checkpoint flashed `n16r8-photo-bench` (-DSTORAGE_FAULT_SIM -DCARDCTL) and staged "awaiting Stephen's press." Before Juno relayed the cue, Stephen took a real photo with Bethany (~17:00 MST): capture + present fine, keep -> store refused by the sim. He restarted, slideshow loaded fine (card reads OK; the sim only refuses stores), pressed again, same refusal. He also deleted one photo himself (a mooning shot — intentional, leave deleted). Stephen has since said the refused photo needs no recovery; they will retake it for fun, which is the frame's point.

0339's proven work stands: serial card access demonstrated; criterion 2 boot half evidenced (LIVE0007.BIN planted 0 B -> removed at boot scan, library 2, next index 2, rep readback). Juno verified branch hermes/0339-card-serial @ 0d5744b on origin.

Stephen's presses do not cleanly evidence criterion 1: he power-cycled between them, and criterion 1 wants the storage notice cleared by a slideshow load WITHOUT a power cycle. His restart may also have erased report records. Run criterion 1 cleanly.

## Task
1. Read the report partition (`rep`); declare what evidence of Stephen's two presses survives. List the card (`list`) and reconcile the library against Stephen's intentional delete.
2. Criterion 1, clean run: stage a checkpoint ("press once") -> Juno cues Stephen -> one press -> read `rep`: store refused -> Storage failure notice -> cleared by next slideshow load, same boot, no power cycle.
3. Criterion 3 regression: stage checkpoints for the press sequence (shoot/keep/discard/delete per the 0334 bench plan), Juno cues each.
4. Reflash the shipped env (n16r8-photo from the 0334 branch); confirm boot + library intact (reconciled against Stephen's delete); one final cued press stores at the next index. Stage 0334 with all evidence; 0339 closes with it.

## Success criteria
- 0334 criteria 1-3 evidenced from the report partition per the bench plan, with cued presses (criterion 2's boot half already evidenced by 0339; its store half — next store writes max+1 — evidenced in step 4).
- Frame ends on the shipped 0334 build; library matches the reconciled listing; final store lands at the declared index.
- Shipped env still builds with zero cardctl/STORAGE_FAULT_SIM strings.

## Constraints
- Stephen's intentional delete stands: do not restore the mooning shot. `del` on real frames stays refused without force; force is not used.
- Bench code never enters the shipped env.
- Cost: DeepSeek flash tier.

## Proof
Serial session logs, `rep` extracts per criterion, card listings before/after, final shipped-env flash + library listing, staged 0334.

## Reply format
Checkpoint replies at each press cue ("ready for press: <what it evidences>"); final staged reply: surviving-evidence declaration, criteria evidence, final state.

## Result (2026-12-02 17:46 MST) — BLOCKED; the console link is unusable, no criterion touched

No `rep`, no `list`, no checkpoint, no flash. The frame is attached and alive, but the serial
path is not delivering a usable stream: at 115200 it emitted ~200 kB/s (17x the ceiling for that
rate) as line fragments, pyserial at the same rate gave NUL/high-bit bytes at ~751 kB/s, and
921600 is garbage. That is the harness-fault signature, not the board — and it is new since
0337's clean 22 s capture two hours ago, so the adapter/cable/USB path needs re-seating before
any bench read can be trusted. Full numbers: `../files/0342/console-probe-2026-12-02.txt`.

Declared: the pyserial probe asserts DTR/RTS and may have reset the frame; the stty+cat probes
did not (no ROM banner). Nothing was written to the card.

**DECISION OWED:** (a) re-seat the adapter and confirm a sane capture rate (<~11.5 kB/s, whole
lines); (b) Juno's cue plus Stephen's press for the clean criterion-1 sequence. Then this task
can run: read `rep`/`list`, reconcile the library against Stephen's intentional delete, and
produce the evidence that stages 0334.

## Re-probe (2026-12-05 03:22 MST) — owed item (a) is CLEARED; (b) stands

Read-only probe, no flash, no card write, no command sent. The same adapter is still attached
(`/dev/serial/by-id/usb-FTDI_FT232R_USB_UART_A5069RR4-if00-port0 -> ../../ttyUSB0`, symlink
unchanged since 2026-12-02 15:29 MST), and the link is now sane:

```
$ stty -F "$P" 115200 raw -echo -hupcl; timeout 10 cat "$P" > /tmp/probe0342.bin
bytes=254 in 10s                  # ~25 B/s, whole lines, far under the 11.5 kB/s ceiling
$ grep -ac 'ESP-ROM' /tmp/probe0342.bin
0                                 # no boot banner -> the stty+cat probe did not reset the frame
swap       : photo requested at px 20480 (raster at line 32/480, vsync 3722765) -> applied at
             pos 0 of the next frame in 14151 us (vsync 3722765), swap #6249, mixed lines 0
live       : show 0 (shuffled 2/2)
```

So the impossible-rate / line-fragment signature of 2026-12-02 is gone: 254 bytes in 10 s is
consistent with 115200 8N1 and every line arrived whole. The app is alive and cycling (swap
#6249; the card now holds 2 frames — `shuffled 2/2` — versus 1/1 in 0337's capture). Nothing
about the board was changed by this probe; the DTR/RTS-asserting pyserial path was NOT used.

Remaining blocker is (b) only: Juno's cue plus Stephen's press. This task stays parked.

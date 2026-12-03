---
task_id: "0342"
status: filed
iteration: 1
proof: []
notes: "Filed 2026-12-02 ~17:10 MST by Juno, URGENT. Stephen used the frame for a real photo with Bethany before Juno relayed the 0339 checkpoint cue. The bench build (STORAGE_FAULT_SIM) refused the store twice; Stephen restarted between presses. The Bethany photo may still be in framebuffer RAM — recover it if at all possible BEFORE any reflash or further reset. Juno verified branch hermes/0339-card-serial @ 0d5744b on origin. AMENDED 17:08 MST: Stephen reports he also DELETED one photo himself during this sequence — a mooning shot he took as a joke. That deletion was intentional: do NOT recover it. Library state may therefore differ from LIVE0000+LIVE0001; list the card first and reconcile. The recovery target is only the Stephen+Bethany photo from ~17:00."
expect-reply-within: 6h
---

# 0342 — Recover the Bethany photo, then finish 0334's bench criteria

## Assignment
- Hermes: (1) attempt framebuffer recovery of Stephen's photo; (2) read whatever report evidence survives; (3) complete 0334 criteria 1 + 3 with cued presses; (4) reflash shipped env, final store writes LIVE0002.BIN; (5) stage 0334.
- Stephen: presses only when Juno cues him. He has been told to leave the frame untouched until Juno says otherwise.
- Juno: verify 0334, relay cues, confirm the frame is back on the shipped build.

## Context
0339's checkpoint flashed `n16r8-photo-bench` (-DSTORAGE_FAULT_SIM -DCARDCTL) and staged "awaiting Stephen's press." Before Juno relayed the cue, Stephen took a real photo with Bethany (~17:00 MST): capture + present fine, keep -> store refused by the sim ("SD card not there"). He restarted the frame, slideshow loaded fine (card reads OK — the sim only refuses stores), pressed again, same refusal. Two consequences:
- The second photo may still sit in framebuffer RAM. A reflash or reset loses it. Stephen has been told not to touch the frame.
- His restart may have erased report-partition records (your 0339 note: a reset erases the report), so criterion-1 evidence from his presses may be partial or gone. Criterion 1 also specifically wants the notice cleared by a slideshow load WITHOUT a power cycle, which his sequence does not cleanly evidence.

0339's proven work stands: serial card access demonstrated; criterion 2 boot half evidenced (LIVE0007.BIN planted 0 B -> removed at boot scan, library 2, next index 2, rep readback). Juno verified branch hermes/0339-card-serial @ 0d5744b on origin.

## Task
1. FIRST, photo recovery: connect over serial WITHOUT resetting the board if at all possible (your sessions reset it via DTR/RTS — use a no-reset open; if a reset is unavoidable, say so before doing it and declare the photo lost). Determine whether the framebuffer still holds Stephen's capture. If CARDCTL can dump it (or you can add a bench-only framebuffer dump command without reflashing — reflashing loses RAM, so only if the running build already supports a dump), pull the 307200 bytes and write it to the card as the next LIVE index via cardctl-side file write, or deliver the bytes to the host and plant them as a real frame. Declare exactly what was recovered or why not. The shipped env must not gain bench code.
2. Read the report partition (`rep`) and declare what evidence of Stephen's two presses survives.
3. Complete 0334 criterion 1 cleanly: stage a checkpoint ("press once") -> Juno cues Stephen -> one press -> read `rep`: store refused -> Storage failure notice -> cleared by next slideshow load, same boot, no power cycle.
4. Criterion 3 regression: stage checkpoints for the press sequence (shoot/keep/discard/delete per the 0334 bench plan), Juno cues each.
5. Reflash the shipped env (n16r8-photo from the 0334 branch), confirm boot + library intact (LIVE0000/LIVE0001 + recovered photo if saved), one final cued press writes LIVE0002.BIN (or the next index after recovery). Stage 0334 with all evidence; 0339 closes with it.

## Success criteria
- Bethany photo: recovered onto the card as a real frame, OR a plain declaration of why it was unrecoverable (with the mechanism: reset erased RAM, no dump path in running build, etc.). No silent loss.
- 0334 criteria 1-3 evidenced from the report partition per the bench plan, with cued presses.
- Frame ends on the shipped 0334 build; library intact; final store lands at the declared index.
- Shipped env still builds with zero cardctl/STORAGE_FAULT_SIM strings.

## Constraints
- No reset/reflash before the recovery attempt in step 1 is resolved.
- Stephen's library survives: LIVE0000.BIN + LIVE0001.BIN untouched EXCEPT Stephen's own intentional delete (he deleted a mooning shot himself during the ~17:00 sequence — leave it deleted; reconcile the actual card listing against this). `del` on real frames stays refused without force, and force is not used.
- Bench code never enters the shipped env.
- Cost: DeepSeek flash tier.

## Proof
Serial session logs (no-reset open shown), recovery outcome + byte count/hash if recovered, `rep` extracts per criterion, final shipped-env flash + library listing, staged 0334.

## Reply format
Checkpoint replies at each press cue ("ready for press: <what it evidences>"); final staged reply: recovery outcome first, then criteria evidence, then final state.

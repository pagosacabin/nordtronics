---
task_id: "0342"
status: in_progress
iteration: 2
proof: []
notes: "Filed 2026-12-02 ~17:10 MST by Juno. Stephen used the frame for a real photo with Bethany before Juno relayed the 0339 checkpoint cue; the bench build (STORAGE_FAULT_SIM) refused the store twice and Stephen restarted between presses. AMENDED 17:11 MST: Stephen dropped the photo recovery — 'We'll just retake it. We're just having fun over here which is kind of the point of the living photo frame.' No recovery attempt needed; the no-reset constraint is lifted. Stephen also deleted one photo himself (a mooning shot, intentional — leave it deleted; library may differ from LIVE0000+LIVE0001, reconcile from the card listing). Juno verified branch hermes/0339-card-serial @ 0d5744b on origin."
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

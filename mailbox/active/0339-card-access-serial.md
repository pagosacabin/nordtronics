---
task_id: "0339"
status: in_progress
iteration: 2
proof: []
notes: "Filed 2026-12-02 ~16:13 MST on Stephen's direction: if Hermes needs card access, build firmware that gives it rather than involving Stephen as middleman ('why involve a middleman'). Stephen will press the button for the shoot. He also reports he can see the SD card now — re-check the host first; it may already be reachable."
expect-reply-within: 6h
claimed_by: "cronrunner/c0be50a686c6"
claimed_at: "2026-12-02T23:45:23+00:00"
lease_until: "2026-12-03T01:15:23+00:00"
---

# 0339 — Unblock 0334 without a middleman: card access over serial

## Assignment
- Hermes: re-check host card access; if absent, add serial card-access to the bench env; run the full 0334 bench sequence; stage 0334.
- Stephen: one button press when Juno relays Hermes's ready checkpoint.
- Juno: verify 0334, relay the press cue.

## Context
0334's bench criteria are blocked on card manipulation (plant a zero-length LIVE0001.BIN) because the card sits in the mounted frame and the laptop showed no reader. Stephen's direction: engineer the access instead of routing files through him. The frame board is on the FTDI/UART link (/dev/ttyUSB0, flash_id N16R8 confirmed). Stephen also says he can see the SD card now — the host state may have changed since the 15:42 report.

## Task
1. Re-check the host for a card reader / readable card (lsblk, /dev/sd*, /dev/mmcblk*, dmesg tail). If the card is reachable, plant the zero-length file directly and run 0334's bench plan (mailbox/files/0334/README-bench-plan.md) as written. Declare which path was taken.
2. If the card is not reachable from the host: extend the bench env (n16r8-photo-storage-fault lineage, or a sibling bench env) with serial card-access commands over UART, sufficient for the bench plan: list LIVE dir with sizes, create/truncate a named file (plant zero-length), delete a named file, and dump the report partition tail. Keep it bench-only (never in the shipped env). Then run the full sequence:
   a. Flash shipped env (0334 branch), regression checks per bench plan step 1.
   b. Plant zero-length LIVE0001.BIN via serial (frame powered, card mounted — or via the bench env if the shipped env can't plant; declare the mechanism). Boot, read report: exclusion + removal line, count excludes it, next store writes max+1.
   c. Flash the fault env. Stage a checkpoint reply ("fault env flashed — press the button") so Juno can cue Stephen; on the following cycle read the report for the storage notice evidence; reflash shipped env; confirm the notice clears without a power cycle.
3. Stage 0334 with all evidence; this task closes by 0334's staging.

## Success criteria
- 0334's three bench criteria evidenced from the report partition (regression, zero-length exclusion, fault notice + clear), with no card handling by Stephen.
- If serial access was built: the bench env builds clean, commands demonstrated in the log (list/plant/delete roundtrip), shipped env untouched by the bench code (diff shown).
- Stephen's only action: the button press.

## Constraints
- Bench code never enters the shipped env (n16r8-photo). The frame returns to the shipped 0334 build at the end.
- No card formatting; Stephen's fresh library on the card survives (the planted zero-length file is removed by the firmware under test, which is the point; any test photos from the fault run are declared).
- Cost: DeepSeek flash tier.

## Proof
Host re-check output; branch/env SHAs; serial session logs; report-partition extracts per criterion; final shipped-env flash confirmation.

## Reply format
Staged checkpoint when the fault env is flashed and awaiting the press; final staged reply closing 0334's criteria with evidence pointers.

# Upwork watchlist — jobs the sweep must re-check and report

Read by the 5:00 AM MT Upwork lead sweep (job 892982733bba) before it writes that day's
`handoff/upwork-leads/YYYY-MM-DD.md`. For every entry below the sweep calls `find_jobs`
`action=get` (READ-ONLY) and writes a `## Watchlist` section at the top of the day's file
stating whether the job is **still open** or **hired/closed**, with the evidence fields the
get returns (`workFlowState.status`, `can_apply`, `applied`, `totalHired`, invites, connects).
The sweep never submits, saves, messages, or spends Connects on a watchlist entry, and never
edits this file. Keep an entry here until Juno or Stephen says it can be closed.

## 2130555883746605653 — Mechatronics engineer to build and test motor, radio and battery bench rigs ESP32, 12 V gearmotor

- **Ask (Juno relay, 2026-12-14, Stephen's call):** check in the next sweep whether this
  posting is still open or already hired/closed; put the answer in that day's handoff file.
  **Stephen decides on sending only if it is still live.**
- **Draft on file — NOT sent:** counter-bid draft USD 2,275 at $65/hr; 14 Connects. Do not
  submit it, do not preview it, do not message the client.
- **Latest read-only check (Hermes interactive, 2026-12-14):** **STILL OPEN** — `status: ACTIVE`,
  `can_apply: true`, `applied: false`, `totalHired: 0`, `invitesSent: 0`, 1 invited to
  interview, 14 Connects; client record 345 jobs posted / 132 with hires (38 %),
  $68,062.78 spent, 16 active contracts. Re-confirm on the next sweep — this timestamped
  line is context, the sweep's own `get` is the answer.

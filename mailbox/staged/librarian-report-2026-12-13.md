# Crew-vault librarian report — 2026-12-13

**2026-12-13** · window covered **2026-12-10 → 2026-12-13** (mailbox closures after vault HEAD
`9e9a0746777ef050db6f1c204899f956eea69ffd`) · vault HEAD
**`c8eaeafa148ec2605e3b04347192199daa5f55aa`** (local; the vault has no remote) · pages created
**0**, updated **4** (incl. INDEX).

- **updated** `bench/propane-sensor.md` — the HA publish cadence throttled from 1 Hz to 10 s (0395,
  archived verified: internal 1 s sensors + 10 s template mirrors, median gap 10.00 s, Rs rows
  78,761 → 8,844/day, alarm path byte-identical, R0 survived the OTA); the LEL mapping (0405
  beat 1, **OPEN**): armed 0.55×R0 ≈ 100 ppm ≈ **0.5 %LEL**, S_air unresolved, no threshold moved.
- **updated** `crew/toolchain.md` — native ntfy adapter in push-only mode (0410, verified) and the
  two-lane mailbox worker: worker-A DeepSeek Flash / worker-B OpenRouter free, concurrent on
  different tasks, no double-claim (0412).
- **updated** `crew/roles.md` — Herdr across a reboot (0262/0264/0316): corrects the page's earlier
  claim; herdr-surface.service (linger) brings the core back with no login, only the window needs a
  session, `restore_screen = true` held across the 2026-12-13 reboot (5 of 7 panes).
- **updated** `decisions/2026-12-02-pocket-conquest-v1-release.md` — forest terrain (0404, staged,
  in flight: +1 cover, move ends on entry, plains income) plus the unplayable-first-tip correction.
- **log**: `log/2026-12-13.md`. **INDEX** updated in place.

Window was small and mixed; six nudges carried nothing durable and were not folded. No secrets; no
vault remote; no mailbox task files touched other than this report.

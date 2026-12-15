# Crew-vault librarian report — 2026-12-14

**2026-12-14** · window covered **2026-12-13 17:21 → 2026-12-14 11:25 MST** (mailbox closures after
vault HEAD `c8eaeafa148ec2605e3b04347192199daa5f55aa`) · vault HEAD
**`72170e8b9b098f13574abfd757018b6754ae771c`** (local; the vault has no remote) · pages created **0**
(no new bench/decisions/crew page) · pages updated **4** (incl. INDEX) · new **log** `log/2026-12-14.md`.

- **updated** `crew/toolchain.md` — the **$10 OpenRouter deposit** and the paid fallback spending it
  (0416 audit, read-only: $0.1611 spent; root cause = cronrunner's `fallback_providers[0]` paid SKU
  fired by a self-contradictory model block; **OPEN**, hard block filed as 0421); the seats as
  actually served Dec 12–14 (Newton 0 %/reset 2026-12-14T19:18Z, Nova quota-out to Jan 2 2027 **and**
  logged out, OpenCode the only reviewer lane, DeepSeek the only healthy always-on lane, no Qwen seat
  recommended); **Kaggle as the batch compute lane** (0415, verified: CLI 2.2.5, `KAGGLE_API_TOKEN`,
  GPU 30 h / TPU 20 h per week, script kernels are batch not sessions, ~2.1× slower per core than the
  laptop); the **v1.0.4 update** approval (0418, **OPEN**).
- **updated** `bench/propane-sensor.md` — Stephen's **2026-12-14 hold** on propane baseline work
  (0377 alarm logic + 0405 LEL calibration) until the crew/router are solidified; rig off Dec 13–14;
  next step when resumed is moving the breadboard to a protoboard.
- **updated** `crew/roles.md` — specialist seats and **profile isolation** (0417, design only,
  **OPEN**): profiles isolate config/skills/memory/sessions/cron/MCP tokens but **not** the
  filesystem; a security-officer seat recommended first, none exists; 122 default-profile skills, 75
  never loaded once.
- **updated** `decisions/2026-12-02-pocket-conquest-v1-release.md` — the Dec 14 decisions: the
  war-log fog leak is folded into 0401 / PR #13; the 200-map forest audit (0420) moves to Kaggle.
- **log**: `log/2026-12-14.md`. **INDEX** updated in place.

Window was one day wide; the only durable closures were three staged worker replies (0415/0416/0417).
OPEN carried out: 0418 (update run), 0419 (Inbox delivery rollout), 0420 (forest audit), 0421 (paid
fallback hard block), plus 0377/0405 on hold. No secrets; no vault remote; no mailbox task files
touched other than this report.

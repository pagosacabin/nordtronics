# 0317 preview-bridge redeploy — evidence index

All captures 2026-12-02 03:00-03:05 MST, on this host, against the live units.

| File | What it holds |
|---|---|
| `deploy.txt` | `.integration-sha`, branch tip from `git ls-remote`, sha256 of every deployed file vs the git blob at `2b1617d1`, unit state, listeners |
| `old-vs-new.txt` | the two discriminating probes, same request to the OLD install (backup of the 0309 engine, port 8799) and the NEW one (8768). `/health` says `1.1` on both, so the marker alone proves nothing. |
| `spent-roundtrip.json` | create with a 5-army stack carrying `spent: 3` -> reply `immobile 0 / spent 3`; the 2 fresh armies moved (B2 -> B1), Juno's reply, poll |
| `roundtrip.json` | fresh Juno-mode game: create -> move -> poll, `winner null`, 49 tiles, `spent` present on every tile, no `fog` key in the reply (fog is page-local) |
| `engine-proofs.txt` | `--selftest` plus `proof_split_stacks.py` / `proof_v11_board.py` / `proof_v11_fog.py` run against the DEPLOYED bytes |
| `journal-and-live.txt` | preview-unit journal tail around the restart; live bridge 8767 state (MainPID 1678369, up since 2026-11-28 19:54, untouched) |
| `proof_spent_counts.py`, `roundtrip.py`, `old_vs_new.py` | the probe sources, so every number above is reproducible |

Headline:

- deployed revision `2b1617d1e5d0314488ce28658002be2c5875c5c8` == branch tip on origin,
  9/9 runtime files byte-identical to the git blobs at that commit.
- spent counts now cross the wire both ways: old engine answered `immobile 3, spent absent`
  for a 5/3 stack, the new one answers `immobile 0, spent 3`; the new one refuses
  `immobile 3 + spent 3 > armies 5` with 400 where the old one accepted it with 200.
- fresh Juno-mode roundtrip clean: `turn nord`, `ply 3`, `winner null`, 49 tiles.

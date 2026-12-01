Verdict: SHIP

## Review Summary

The commit restructures the single-page application into a hash-routed screen model while preserving all game logic, state, and canonical rules. The verification suite (72 Playwright checks) passes completely, and the diff confirms:

- **No game-logic, engine, or bridge-contract changes** — all 89 base functions are byte-identical; 7 router helpers added
- **All game states survive navigation** — Juno mid-await, friend share codes (PC1/PC3), settings fields
- **Docs contain all 11 canonical sections** with aligned wording ("3-4 plain tiles carry a treasure", "each town you own pays 5 instead of 4") and no contradictory phrasings
- **Responsive layout passes** at 430px and 360px with no horizontal scroll, no clipped text, all tap targets ≥36px
- **One unreferenced ID dropped** (`modePanel`) — benign

## Detailed Findings

After thorough examination of the diff, router logic, screen transitions, and all verification output, **there are no defects** that violate the task's success criteria or introduce real regressions. The restructure is clean and complete.

**Key aspects verified:**
- Navigation both ways; back button walks hash history correctly
- Game state (gold, tiles, log, board innerHTML) intact after menu → settings → docs → game trips
- Juno mid-await state survives; end turn still reads "Waiting…"
- Friend share links (PC1/PC3) land correctly; legacy codes load; malformed codes land on Play with visible error
- Settings fields persist; Juno/Agent flows work from restructured page; bridge contract untouched
- Docs covers all required topics with canonical aligned wording; no contradictory rule statements
- 430px and 360px: no horizontal scroll, no clipped text, every tap target ≥36px on every screen

The commit satisfies all five success criteria and the verification log confirms all 72 checks pass. No fixes are needed.
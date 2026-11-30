# 0292a review disposition

Reviewer: NVIDIA `nvidia/nemotron-3.5-lightning-30b-a3b`, three passes (Copilot pane t17 was
`status: error`, monthly quota exceeded — the substitution 0282 used). Raw output:
`review-pass1.md`, `review-pass3.md`. Pass 2 produced only CSS observations with "no bug",
no verdict, and was discarded — recorded here rather than hidden.

Every pass-1 finding is answered below with the evidence that settles it. Where the finding
was wrong, the page was not changed; where it was right, the fix is in the branch.

| # | Severity claimed | Finding | Disposition |
|---|---|---|---|
| 1 | BLOCKER | `growTownsIfDue()` "never runs on the 7x7 board" because of `boardShape().cols !== 7` | **Refuted — the guard is inverted by the reviewer.** `if (boardShape().cols !== 7) return [];` returns only for a non-7x7 board, i.e. it *is* the v1.1 path. The growth test walks a fixed 7x7 board from ply 1 to ply 9 and reads militia after each due turn: ply 3 → `{C5:2, D1:2, E3:2, G5:3}`, ply 6 → `{C5:3, D1:3, E3:3, G5:4}`, ply 9 → all 4, with three "Town growth — every third turn" log lines. `verify-log.txt`, checks "growth is due at ply 3/6/9" and the three militia assertions. |
| 2 | MAJOR | `newState()` falls back to `fixedLayout()` on a malformed layout, "erasing towns/treasures" | **Not triggered, and pre-existing.** That guard is in the live v1.0 page unchanged; it fires only when a layout object has no capitals/towns at all. Both code paths the page can actually take — a PC1 legacy code and a PC3 code — round-trip through the load button in the test (30 tiles / 49 tiles, capitals preserved). No share code reaches it. |
| 3 | MAJOR | "`newState()` does not restore town militia from the layout" | **Self-contradicting** — the reviewer quotes the initialisation and calls it correct in the same paragraph. No change. |
| 4 | MINOR | treasure count is derived from tiles rather than the layout's stored shape | **Refuted.** `placeTreasures()` reads `layout.shape.cols`, which is the explicit stored shape the reviewer asks for. A loaded 6x5 game carries `shape {cols:6}` and gets 2–3 treasures. |
| 5 | MINOR | `renderBoard()` could throw if `shape` is undefined | **Refuted.** `boardShape()` never returns undefined (falls back to `V11_SHAPE`) and the test reports zero page errors across new game, fixed board, grown board and legacy load. |
| 6 | NIT | `<title>` does not name the version | **Applied** — `Pocket Conquest v1.1`. Commit `20546b2`. |
| 7 | NIT | no `PC2.` handler | **Refuted** — `decodeState()` accepts `PC1.`, `PC2.` and `PC3.`; only the error message mentions PC1/PC3. |
| 8 | NIT | `growTownsIfDue()`'s return value is unused | It is the test harness's read-out. No change. |
| 9 | NIT | "build 99" magic number | Pre-existing v1.0 code, clamped by `Math.floor(gold/ARMY_COST)`, out of this task's scope. |

Pass 3's single finding was real and is fixed:

| # | Finding | Fix |
|---|---|---|
| 10 | A neutral town showed its militia only as a generic army badge, so the number the growth rule moves was not identifiable on the tile | Towns now carry an explicit militia badge for every owner; the army badge is drawn only when it differs from the militia. Commit `162af6a`. |

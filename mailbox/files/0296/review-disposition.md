# 0296 review disposition

## Who reviewed

The task routes the peer review to Copilot via Herdr. Both named reviewers were
unavailable at run time, verified live rather than assumed:

- **Copilot** — pane `t17` (`copilot-main`) is `state: live, status: error`, and its
  scrollback ends at
  `✗ You have exceeded your monthly quota (Request ID: 00000-c928d8c3-4fce-4d5f-8036-13995e3ba537)`.
  Same refusal 0283 recorded.
- **Newton (`agy`)** — `agy -p '/usage'` reports `Gemini Models Weekly Limit Remaining 0%
  2026-12-04T15:02:05Z`, and `agy models` now offers only the Gemini 4 Hydrogen family
  (no Claude/GPT pool to fall back to on this host), so both pools are exhausted.

Substitute reviewer used, as the task's own wording allows ("declared (substitute
reviewer named if Copilot is unavailable)"): **NVIDIA Nemotron**, served through
`hermes -z` with toolsets disabled so it reviews the diff text only —
`nvidia/nemotron-3-ultra-550b-a55b:free` (pass 2) and
`nvidia/nemotron-3.5-lightning-30b-a3b` (passes 1 and 4).

## Passes

| pass | model | input | verdict | disposition |
|---|---|---|---|---|
| 1 | lightning-30b | diff v1 | FIX | Severity labels were self-contradictory (a "nothing is wrong" sentence tagged BLOCKER, an "intended fix" sentence tagged MAJOR) and no fixable defect was named. Not acted on; superseded. Kept verbatim as `review-pass1-lightning.txt`. |
| 2 | ultra-550b | diff v1 | SHIP | 9 findings, 4 of them actionable verify-against-file items. Acted on — see below. `review-pass2-ultra.txt`. |
| 3 | ultra-550b | diff v2 | — | The free tier stalled: no output after 12 minutes (the 600 s `timeout` did not reclaim it; killed by pid). No review produced. |
| 4 | lightning-30b | diff v2 (final) | SHIP | 5 findings: 4 NIT, 1 MINOR (see "Left open"). `review-pass4-lightning-final.txt`. |

## Acted on (pass 2 → diff v2)

1. **Dead `title` on owned markers** — `pointer-events: none` meant the tooltip could
   never show. Removed the attribute; the marker keeps its visible tick, its visible
   name, and an `aria-label` for assistive tech.
2. **"— short" could mislabel a non-gold block** — it is now emitted only when gold is
   the *only* obstacle (`goldBlocked && !afford`), i.e. only when
   `researchBlockedReason()` returned its empty sentinel.
3. **Sentinel coupling** — `researchBlockedReason` does return `""` on the unblocked
   path (read in the file, not guessed); the call now reads
   `researchBlockedReason(side) || ""` so a future `null` cannot silently skip the gold
   branch.
4. **Hardcoded "four"** — the all-researched prose now derives its count from
   `TECH_ORDER.length`.
5. **`.chip` / `.done` globals** — grepped the whole file: `.chip` survives as the
   unscoped class used by the stronghold/support chip **buttons** (only `.techbar .chip`
   was removed, and the tech bar emits no `.chip` any more); `.done` has no remaining
   reference anywhere in the file (`grep -n '\.done\b'` → no match).

## Left open, deliberately

- **Unescaped names in generated HTML (MINOR in pass 4).** Every interpolated value in
  this renderer is a static game constant (`TECHS[...].name`, `SIDE_NAME[...]`,
  `researchBlockedReason()` output); there is no user-controlled path into them, and the
  same concatenation pattern is used by every other renderer on the page (`renderBoard`,
  `renderSel`, the log). Escaping only the tech bar would make the page inconsistent, so
  it is recorded here as a page-wide, pre-existing, non-exploitable pattern rather than
  fixed in this visual-only task.
- **Owned techs are now rendered once, not twice.** Previously an owned tech appeared as
  a pill in the display row *and* as a disabled `✓` button in the research row — the
  duplicate button is exactly the confusion this task fixes, so it is gone. No test,
  script or other code queries `button.techbtn[data-tech=…]` for an owned tech:
  `grep -rn 'techbtn' --include=*.py --include=*.js --include=*.md` over the branch
  returns no hits outside `index.html`.

## Aesthetic judgement

A cron tick has no vision tool on this host, so nothing here claims the rows "look
good". What is measured (computed styles, geometry, real touch events, pixel renders) is
in `harness.log` and the PNGs; the aesthetic call is Stephen's at the preview gate.

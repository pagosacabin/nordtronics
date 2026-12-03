---
task_id: "0345"
status: in_progress
iteration: 2
proof: []
notes: "Filed 2026-12-03 ~03:50 MST by Juno. Stephen opened the preview at 03:45 and hit an empty Bridge address field — he had to ask Juno for the address and paste it. The vs Juno field pre-fills JUNO_BASE_DEFAULT (page line ~3710) but the online field has no default. Second issue found in the same read: JUNO_BASE_DEFAULT is the LIVE bridge even on the preview page, so preview vs Juno games are created on the live bridge/engine (no Siege) and pollute the live store. The join link already carries &bridge=, so the joining side needs nothing."
expect-reply-within: 6h
claimed_by: "cronrunner/c0be50a686c6"
claimed_at: "2026-12-03T11:00:24+00:00"
lease_until: "2026-12-03T12:30:24+00:00"
---

# 0345 — Pre-fill bridge addresses from the page path (no pasting, ever)

## Assignment
- Hermes: page-only change + proof, stage.
- Copilot: open-lane review (page UX; no bridge change).
- Juno: verify (headless: defaults resolve per path; stored override still wins; join link unchanged), push page to preview, report.

## Context
0340's online flow reads the bridge base from the #onlineUrl field, falling back to localStorage pc-online-base; with neither set, Start refuses with "Paste the bridge address first." Stephen hit exactly that on the preview (2026-12-03 03:45 screenshot). The vs Juno field already pre-fills JUNO_BASE_DEFAULT = https://home.tail2bff3f.ts.net/pocket-conquest — but that default is the LIVE bridge on both pages, so a preview vs Juno game runs on the live engine (pre-Siege) and writes into the live store. The preview bridge base is https://home.tail2bff3f.ts.net/pocket-conquest-preview. The page is served from /pocket-conquest-preview/ on preview and /pocket-conquest/ on live, so the path distinguishes them. Join links carry &bridge= already; the joining side is untouched by this task.

## Task
1. Derive the default bridge base from location.pathname: contains "pocket-conquest-preview" -> https://home.tail2bff3f.ts.net/pocket-conquest-preview; otherwise https://home.tail2bff3f.ts.net/pocket-conquest.
2. Pre-fill #onlineUrl with that default on load (same pattern as the junoUrl pre-fill), and make the vs Juno default the same derived value instead of the hardcoded live URL.
3. Precedence: a stored pc-online-base (or a value the user typed) still wins over the derived default; the derived default only fills an empty field / empty storage. onlineBase() falls back to the derived default when field and storage are both empty, so Start works even if the pre-fill somehow didn't run.
4. The join-link &bridge= param keeps carrying the session's actual base (unchanged).

## Success criteria
- Fresh profile (empty localStorage) on the preview path: #onlineUrl shows the preview base; Start online game creates without any typing (proof against the preview bridge or a local stand-in).
- Fresh profile on the live path: #onlineUrl and #junoUrl show the live base.
- Stored pc-online-base overrides the derived default (field shows the stored value; Start uses it).
- proof_0340_page still ALL PASS; PC3 code flow untouched (encodeState/decodeState byte-identical or declared).

## Constraints
- Branch from hermes/0344-spent-clamp (cd6c30e7). Page only; bridge untouched. Preview push is Juno's; live page updates at the 0.9 merge on Stephen's word.
- Cost: DeepSeek flash tier.

## Proof
Branch + tip SHA; headless checks for the three precedence cases (preview path, live path, stored override); proof_0340_page log; page md5 for Juno's push.

## Reply format
Staged reply: branch + tip; how the default resolves; the three case results; page md5.

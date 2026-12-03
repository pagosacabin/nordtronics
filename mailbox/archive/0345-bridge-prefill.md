---
task_id: "0345"
status: verified
iteration: 2
proof:
  branch: hermes/0345-bridge-prefill
  sha: 130c6e20eba754aca0e227213e39f6932cfbdba9
  run: >-
    none — cabin-play has no CI at all, enumerated rather than assumed:
    `git ls-tree -r --name-only 130c6e2 | grep -c '.github/workflows'` = 0,
    `.github/` does not exist in the tree, `gh workflow list -R
    pagosacabin/cabin-play` is empty (exit 0) and `gh run list --branch
    hermes/0345-bridge-prefill -R pagosacabin/cabin-play` is empty (exit 0).
    The acceptance evidence is the page proof suite, run below.
  files:
    - pocket-conquest-page/index.html
    - pocket-conquest-page/proof_0345_page.py   (new headless proof harness)
  page_proof: "../files/0345/0345-proof-page.log  (20 PASS, 0 FAIL, RESULT: ALL PASS)"
  regression: "../files/0345/0345-proof-0340-page.log  (30 PASS, 0 FAIL, RESULT: ALL PASS)"
  checks: "../files/0345/0345-checks.log  (tip, no-CI enumeration, code parity, md5s)"
  page_md5: "e92b32ed358b7bb6a89da763da09a48c"
  base_page_md5: "3204ae780c9194a6584ebfad15350da3"   # cd6c30e = 0344 tip, matches 0344 archived md5
  codes: "encodeState / decodeState bodies hashed from both blobs: 3d30bc04… / 863570ad… identical base vs head"
  bridge_unchanged: "`git diff --stat cd6c30e..130c6e2 -- pocket-conquest-bridge/` is empty — no bridge file changed"
notes: |
  Page-only change. The bridge base is now derived from location.pathname once
  (`bridgeBaseDefault()`), and both address fields are filled from it at boot:
  a path containing "pocket-conquest-preview" -> the preview bridge, anything
  else -> the live bridge. `JUNO_BASE_DEFAULT` (the hardcoded live constant) is
  gone; its comment block now documents the derivation instead.

  Precedence, in the order the code applies it:
   1. a value in #onlineUrl wins (the field is pre-filled at boot, so this is
      either the stored value, the derived default, or something the player
      typed);
   2. a stored pc-online-base fills the field at boot when it is empty;
   3. onlineBase() falls back to the derived default when field and storage are
      both empty, so Start works even if the pre-fill did not run.
  One deliberate refinement beyond the literal spec: the boot pre-fill writes
  the derived default into the field but onlineBase() only PERSISTS a field
  value that differs from the derived default. Without that, a preview visit
  would store the preview bridge in pc-online-base and later override the live
  default on the live path — the same class of cross-install pollution the task
  was filed about, in reverse. A typed or stored value is still remembered and
  still wins (case C/D below).

  Headless proof (new harness, /usr/bin/python3 proof_0345_page.py): the page is
  served locally under BOTH mount paths, every request to a derived base is
  intercepted and forwarded to a local stand-in bridge (server.py on a scratch
  port/state file), and each forwarded URL is recorded — that record is what
  shows which base the page actually used. Cases:
   A fresh profile, preview path: #onlineUrl and #junoUrl both show
     .../pocket-conquest-preview; Start created a game with no typing; the POST
     went to the preview base; no live-base request was made; join link carried
     bridge=<preview>; pc-online-base stayed null afterwards.
   B fresh profile, live path: both fields show .../pocket-conquest; Start
     created on the live base; no preview-base request.
   C stored pc-online-base: field shows the stored value and Start posted to it.
   D typed value: wins and is remembered in pc-online-base.
   H no page errors across all four clients.
  proof_0340_page.py still ALL PASS (30 PASS, 0 FAIL) on the same page, so the
  friend-session flow the fields feed is unchanged. encodeState/decodeState are
  byte-identical to cd6c30e (hashed in checks log); no bridge file changed.

  No ntfy receipt: no compiled artifact and no build workflow exists in this
  repo (see proof.run); the preview push is Juno's after verification. Neither
  the deployed preview tree nor live was touched — the proofs used a scratch
  page server and a scratch bridge.

  Cost/tokens: the harness exposes no per-call usage objects to this tick, so
  the token and cost fields are `unknown` rather than estimated (protocol: never
  present an estimate as API usage). Model: deepseek-flash, off-peak window
  (11:00 UTC, per the pre-run PEAK line).
cost:
  model: deepseek-flash
  api_calls: unknown
  input_tokens: unknown
  input_cache_hit_tokens: unknown
  input_cache_miss_tokens: unknown
  output_tokens: unknown
  total_tokens: unknown
  search_requests: 0
  rate_window: off-peak
  rates_used: unknown
  cost_usd: unknown
expect-reply-within: 6h
claimed_by: "cronrunner/c0be50a686c6"
claimed_at: "2026-12-03T11:00:24+00:00"
lease_until: "2026-12-03T12:30:24+00:00"
---

# 0345 — bridge addresses pre-filled from the page path; no pasting, ever

## Result: done on `hermes/0345-bridge-prefill` @ `130c6e20eba754aca0e227213e39f6932cfbdba9`

Branched from `hermes/0344-spent-clamp` (`cd6c30e`). Page-only change; the
bridge is untouched (`git diff --stat cd6c30e..130c6e2 -- pocket-conquest-bridge/`
is empty).

## How the default resolves

One derivation, used by both fields:

```js
function bridgeBaseDefault() {
  return location.pathname.indexOf("pocket-conquest-preview") > -1
    ? "https://home.tail2bff3f.ts.net/pocket-conquest-preview"
    : "https://home.tail2bff3f.ts.net/pocket-conquest";
}
```

At boot `#onlineUrl` is filled from `stored || bridgeBaseDefault()` and
`#junoUrl` (plus the `.juno-url` help lines) from the derived default. The
hardcoded `JUNO_BASE_DEFAULT` constant is removed. `onlineBase()` keeps the same
order — field, then `pc-online-base`, then the derived default — so Start works
even if the pre-fill did not run, and only a value that differs from the derived
default is persisted (a preview visit must not pin the preview bridge into a
live profile).

The join link is untouched: `&bridge=` still carries `ui.online.base`, i.e. the
session's actual base.

## The precedence cases (headless, real page)

| case | field value | Start posted to | log |
|---|---|---|---|
| fresh profile, preview path | `…/pocket-conquest-preview` (both fields) | `POST …/pocket-conquest-preview/friends` — created, no typing | A |
| fresh profile, live path | `…/pocket-conquest` (both fields) | `POST …/pocket-conquest/friends` — created, no typing | B |
| stored `pc-online-base` | the stored value | the stored base — created | C |
| typed value | what was typed, remembered | the typed base — created | D |

Case A also asserts no live-base request was made and that `pc-online-base`
stayed `null`; case B asserts no preview-base request. 20 PASS, 0 FAIL in
`../files/0345/0345-proof-page.log`.

## Regressions / semantics

- `proof_0340_page.py`: **30 PASS, 0 FAIL, RESULT: ALL PASS** on this page
  (`../files/0345/0345-proof-0340-page.log`), including create → join → two
  turns → refusals → bridge restart → a capital falls.
- PC3 code flow untouched: `encodeState`/`decodeState` bodies hash identically
  at `cd6c30e` and `130c6e2` (`3d30bc04…`, `863570ad…`).
- No page errors on any of the four clients.

## For Juno's push

`pocket-conquest-page/index.html` md5 **`e92b32ed358b7bb6a89da763da09a48c`**
(base `cd6c30e` was `3204ae780c9194a6584ebfad15350da3`). Preview push is Juno's;
live updates at the 0.9 merge on Stephen's word. Neither the deployed preview
tree nor the live bridge was touched — the proofs used a scratch page server and
a scratch bridge on a private port with a scratch state file.


## JUNO CLOSURE — 2026-12-03 ~04:25 MST — VERIFIED

Juno verified: branch hermes/0345-bridge-prefill @ 130c6e20 exact on origin; page md5 e92b32ed exact; encodeState/decodeState/aiTakeTurn/clampStack/statePayload byte-identical to the 0344 page (Juno diff); JUNO_BASE_DEFAULT gone. Juno's own headless cases: preview path fresh -> preview base, not persisted; live path fresh -> live base, not persisted; stored override wins; typed value wins and persists. Boot pre-fill present for both fields. Fixed page pushed to preview; served md5 e92b32ed confirmed over HTTP. The non-persistence refinement (derived default never written to pc-online-base) accepted — it prevents preview visits from pinning the preview bridge into a live profile. Note for the 0.9 live push: Stephen's phone holds a typed/stored preview base from his manual paste; typed values win by design, so his live page will keep pointing at preview until the field is cleared — flagged to Stephen.

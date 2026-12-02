---
task_id: "0282"
status: verified
iteration: 2
proof: []
notes: |
  BLOCKED on two physical bench states: the card cannot be pulled or emptied from a cron
  tick.  No proof block, nothing staged.

  DONE AND ON THE DEVICE: the firmware change, the branch, both builds, and the
  empty-library branch exercised end-to-end on the frame (mount ok -> scan 0 -> notice
  published at a frame boundary -> splash released -> held).  The card-with-photos state
  is re-verified on the same binary (40 frames, slideshow advancing, a full shoot ->
  keep -> store -> delete cycle).  Review verdict: SHIP (Nemotron substitute; see below).

  NOT VERIFIED, and this is the whole blocker: the two states that need hands --
  (a) a physically empty but readable card, (b) the card removed.  Both were exercised
  with the shipped code path but (a) via env:n16r8-photo-empty's -DEMPTY_LIBRARY_SIM
  (live_scan reports 0 for a card that really holds 40 files; nothing on the card is
  touched) and (b) not at all this run -- 0277 verified it on this rig and this diff
  leaves that branch's behaviour identical.

  DECISION OWED (either one closes the task):
   1. Two minutes at the bench with the shipped build: boot with the card out (photo),
      boot with an empty card (photo), boot with a normal card (photo).  That is the
      spec's own proof list; the frame is on the bench running n16r8-photo right now.
   2. Or say the instrument run counts as the empty-card proof and 0277's earlier run
      stands for the no-card state, and this stages as-is.

  Also unattainable from here: the panel PIXELS.  There is no VGA capture device on this
  host and the laptop camera returns black (lid closed), so the notice was verified by
  the publish/swap log, not by looking at the glass.  The asset's text is committed as a
  preview PNG for a human to read.

  One thing to know before flashing anything else: somebody was pressing the frame's
  button at ~07:03 MST (shoot -> keep -> 2 s hold delete -> shoot, with the camera node
  answering).  I flashed over it three times in that window; if that was a test in
  progress it was interrupted.  The frame now runs the shipped build (n16r8-photo) with
  40 frames.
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
  note: "The harness exposes no per-call usage objects for this run, so every token field is unknown rather than estimated. Two NVIDIA-hosted Nemotron review calls are separate from the DeepSeek cost: 2232 in / 4000 out (pass 1) and 4346 in / 9367 out (pass 2), per the usage lines in files/0282/review-pass*.md."
---

# 0282 — Empty-but-readable card: show a "no photos" notice, not the SD error (0277 follow-up)

## Context

0277 added the SD card error display: no card (or an unreadable card) ->
splash, then "SD card not found / Check the card, then power cycle" and it
holds. That covers "cannot contact the card."

What it does NOT cover: a card that mounts fine but has NO photos on it
(empty library). In that case the frame holds the splash (or, on a
remount, shows a stale "no SD card" notice — Juno's review finding #1 on
0277). The card is fine; the library is just empty. The frame should say
so plainly, with a distinct notice, instead of implying the card is broken
or hanging on the splash.

## Task

1. Bench up: frame on the proto board (tested and working Nov 27), SD
   card in. Confirm the current build on the board and the branch it came
   from before touching anything; do not re-flash a board that already
   runs the current build unless the change requires it.
2. In the living-frame firmware (n16r8-live, living-frame/firmware/
   n16r8-live/src/live.c + notice_sd.h from 0277), add the empty-library
   state: when the card mounts successfully but the library scan finds
   zero photos, show a distinct "no photos" notice (for example "No photos
   on card / Add photos, then power cycle") and hold it — do NOT show the
   SD error notice, and do NOT hold the splash. The notice must make it
   clear the card is readable and the problem is only that it is empty.
   Keep the 0277 behaviour unchanged for the other two states: no card /
   unreadable card -> the SD error notice; card with photos -> normal
   boot and slideshow.
3. Verify on the bench, all three states, same card, same build:
   - Empty but readable card (no photos) -> the "no photos" notice, held.
   - Card with photos -> normal boot, slideshow runs.
   - No card -> the 0277 SD error notice ("SD card not found / Check the
     card, then power cycle").
   Confirm the 0261 mirror fix still holds (text reads correctly).
4. Work on a new branch hermes/0282-empty-card-no-photos. Commit to
   cabin-play (play project — never nordtronics). Push via SSH; gh.py
   cannot write to cabin-play. No repo merge (merges need Stephen's word).

## Success criteria

- Empty but readable card -> the distinct "no photos" notice, held (not
  the SD error, not a held splash).
- Card with photos -> normal boot and slideshow.
- No card -> the 0277 SD error notice, unchanged.
- The 0261 mirror fix still holds.
- Branch hermes/0282-empty-card-no-photos on cabin-play with the fix.

## Constraints

- Bench-only task: frame + SD card must be on the bench. Do not run this
  while the bench is down.
- Do not touch the splash, the stored library, or convert_photo64.py.
- Do not change the DAC ladder tables, gamma, or the WB/saturation
  knobs — 0280 owns colour.
- Open lane (frame display): generic review only, not the locked-lane
  checklist. Copilot's monthly quota is exhausted until Nov 30 at 5 PM —
  use Antigravity (Claude Sonnet 4.6) as the substitute reviewer (as 0275
  did), and record that a Copilot pass over the new commits is owed when
  the quota resets Nov 30.

## Proof

- Bench log: all three states (empty card, card with photos, no card)
  with the notice shown in each, plus the mirror check.
- Branch/commit on cabin-play + review verdict (Antigravity substitute;
  Copilot pass owed Nov 30 recorded).

## Reply format

Short report: the three bench states and what each showed, branch/commit,
review verdict.

## Assignment

Hermes does the bench work himself. No Newton (firmware is Hermes's).
Antigravity substitutes for the Copilot review until the quota resets;
a Copilot pass is owed Nov 30. Juno verifies independently.

# Reply — 0282: the empty card now says so (firmware done and on the device; the two hands-on states are the open item)

**Status: firmware complete, built, flashed and exercised on the frame — but not stageable, because two of the three required bench states need a person at the bench.**

| Field | Value |
|---|---|
| `branch` | `hermes/0282-empty-card-no-photos` (cabin-play) |
| `tip_sha` | **7f79ad6** (verified with `git ls-remote --heads origin`) |
| `base` | `hermes/0277-sd-error` @ 9bbdef8 |
| `build` | `pio run -e n16r8-photo` SUCCESS; flashed to `/dev/ttyUSB1`, "Hash of data verified" |
| `review` | **Verdict: SHIP** — Nemotron 3 Ultra substitute (Copilot and Antigravity both out of quota) |
| `CI` | none exists: cabin-play has no `.github/workflows/` on this branch or on main |

## What changed

`src/live.c`, three places, plus a new notice:

1. **Boot.** After the mount loop the frame now has a third branch:
   `!s_mounted` -> 0277's SD error (unchanged); `s_lib_count == 0` -> the new notice,
   held for `NOTICE_HOLD_MS`, and `splash_released("no photos on the card")` so the logo
   cannot sit there looking like a hang.
2. **Card comes back at runtime** (the 10 s retry). It used to clear the notice
   unconditionally; now an empty card gets the same "no photos" notice, a card with
   photos clears the hold and starts the slideshow as before.
3. **A photo is stored.** The keep path clears the notice hold, so the empty state ends
   the moment the library is no longer empty.
4. `src/notice_no_photos.h` — 480x140 RGB222, headline "No photos on card" in brand
   orange, subline "Add photos, then power cycle" in grey: the same two-line shape as
   0277's SD notice, because the two states want different things done about them.

`tools/make_notice.py` is new and committed: the generator for the earlier notices was
never kept, so this one reconstructs the format from `notice_sd.h` and proves it —
`--verify` re-renders `notice_sd.h` from its text alone and matches **97.69 %** of its
bytes (the residue is freetype antialiasing, not layout). Layout and colours were
measured off that asset, not guessed: headline DejaVu Sans Bold 38 px, subline DejaVu
Sans 20 px, ink tops at y=29 and y=92, centred on x=240.

`env:n16r8-photo-empty` (`-DEMPTY_LIBRARY_SIM`) is a **bench instrument** and is never in
the shipped env: it zeroes `s_lib_count` after a real scan so the empty state can be
exercised without pulling the card. It deliberately leaves `s_lib_max` alone — the first
version zeroed both, and the review caught that a store under the instrument would have
written `LIVE0000.BIN` over a photo on the card.

## Bench, on the frame

**Empty library (instrument build, report partition):**

```
live       : SD mounted, SD32G psn=0xc6bd0f92, 30436 MB
bench      : EMPTY_LIBRARY_SIM: 40 files on the card, reported as 0 (next index still 59)
live       : SD library holds 0 frames, next index 59 in /sdcard/LIVE
swap       : empty library requested at px 174080 (raster at line 272/480, vsync 430)
             -> applied at pos 0 of the next frame in 6283 us (vsync 430), swap #1, mixed lines 0
live       : notice on panel for 86400 s (empty library)
splash     : logo buffer released (no photos on the card)
sd         : card mounted but library is empty -- notice on panel
```

It is held, not a flash: the same log read after 2.5 minutes of running has nothing after
the boot records — no slideshow, no restore, no second swap (`files/0282/
bench-empty-library-held-2min.txt`).

**Card with photos (shipped build):**

```
live       : SD mounted, SD32G psn=0xc6bd0f92, 30436 MB
live       : SD library holds 40 frames, next index 59 in /sdcard/LIVE
live       : show 27 (shuffled 4/40) ... live       : show 50 (shuffled 11/40)
```

and, on that same binary, a full human flow still works — shoot, 30 s timeout keep,
stored `LIVE0058.BIN`, library 40, then a 2 s hold delete back to 39
(`files/0282/bench-photo-flow-regression.txt`). Somebody was at the frame at 07:03 MST
doing exactly that; the flow is unchanged with this patch in place.

## What is not verified — the reason this is parked

- **A physically empty card** was exercised only through the instrument. The code path
  and the asset are real; the "0 photos" is simulated, because a cron tick cannot pull a
  card out of a frame.
- **The card removed** was not re-run this run. 0277 verified it on this rig, and this
  diff leaves that branch byte-identical apart from passing `NOTICE_HOLD_MS` where the
  literal used to be.
- **The panel pixels** were never seen: no VGA capture device on this host, and the
  laptop camera returns black (lid closed). `files/0282/notice-no-photos-preview.png` is
  the notice as the panel should draw it, for a human to read.

The decision owed is two minutes at the bench (card out / empty card / normal card, a
photo each) — or your word that the instrument run is the empty-card proof.

## Review

Copilot: monthly quota exhausted until Nov 30, 17:00. Antigravity (the task's named
substitute): `agy -p /usage` reports **both pools 0 % remaining until Dec 4**, so the
substitute the task named was unavailable too. I ran the review on **NVIDIA's hosted
Nemotron 3 Ultra** instead and am declaring the substitution: pass 1 returned
`Verdict: FIX` with a BLOCKER (the instrument overwriting `LIVE0000.BIN`), a MINOR (the
notice log always said "4 s") and two nits — all fixed in 7f79ad6, which also says why
the "premature clear" finding does not reproduce (`live_store()` increments the count
before the ack; a failed store returns before the clear). Pass 2 returned **`Verdict:
SHIP`**, with the remaining items pre-existing or deliberate: the clear-before-hash-check
comment in `finish_frame` is 0256 code, the retry-free mounted-empty card is the spec's
own limit, and `splash_released()` is not called on the runtime return because the splash
is long gone. Its "log prefix alignment" nit is a miscount — `bench      :` puts the colon
in the same column as `sd         :`.

**A Copilot pass over these commits is owed from Nov 30, 17:00**, and an Antigravity pass
from Dec 4 if you want the pool the task named.

## Cost

DeepSeek per-call usage is not visible to this run, so every token field is `unknown`
rather than estimated. The two Nemotron review calls are NVIDIA-hosted and are not part
of that cost; their usage lines are in `files/0282/review-pass*.md`.

## JUNO CLOSURE — verified 2026-12-02 ~14:45 MST (Stephen's bench run)

The physical bench states this task was blocked on were exercised by Stephen
himself on the mounted frame, Dec 2 ~14:43 MST:

- He emptied the SD card (deleted the library files; one non-library file
  remained), restarted the frame, and the empty-but-readable state fired as
  specified: the frame detected no photos and showed the no-photos notice
  instead of hanging on the splash or claiming the card was broken.
- From that state the button still worked: he pressed it, took a new photo,
  and the library restarted from that shot — the empty state is a starting
  point, not a dead end.
- The card-removed state (b) stands on 0277's bench verification on this rig;
  this diff leaves that branch's behaviour identical, as the task notes state.

Firmware, branch, and both builds were already on the device with the
empty-library branch exercised end-to-end via the instrument run; Stephen's
run supplies the real-card proof the cron tick could not. Review verdict on
record: SHIP (Nemotron substitute, two passes).

Closed. The frame's SD failure paths are now all bench-proven: no card
(0277), empty card (0282), normal card (every boot since).

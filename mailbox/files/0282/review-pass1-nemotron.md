# reviewer: nvidia/nemotron-3-ultra-550b-a55b (NVIDIA hosted API)
# usage: {"prompt_tokens": 4007, "completion_tokens": 7209, "total_tokens": 11216, "prompt_tokens_details": {"cached_tokens": 0}, "completion_tokens_details": {"reasoning_tokens": 6626}}

1. **BLOCKER** `live.c` (live_scan bench hook): `EMPTY_LIBRARY_SIM` resets `s_lib_max = 0` when the card actually has files (`n > 0`). A subsequent `live_store()` will write `LIVE0000.BIN`, overwriting the first photo on the card. The instrument's own comment claims "without touching the card's contents" — this violates that. Bench-only, but a loaded footgun.

2. **MAJOR** `live.c` (finish_frame): `s_notice_until = 0` clears the "no photos" notice, but the full `finish_frame()` body is not in the diff. If `live_store()` (which increments `s_lib_count`) has not yet run or can fail, the notice clears prematurely while `s_lib_count == 0`, leaving the panel in a stale state. Surrounding code (line 1283 uses `s_lib_max` set by `live_store()`) suggests the order is store-then-clear, but not verifiable here.

3. **MINOR** `live.c` (show_notice): Hardcoded log "notice on panel for 4 s" ignores the `ms` argument (86400000 ms = 24 h for "no photos"). Pre-existing, but misleading for this new notice.

4. **NIT** `live.c` (two sites): Magic constant `86400000` for "no photos" notice timeout. Should be a named `#define` (e.g., `NO_PHOTOS_HOLD_MS`).

5. **NIT** `live.c` (live_start card return): Empty-library branch omits `last_show` update. Harmless (slideshow blocked by `s_lib_count == 0`), but inconsistent with the non-empty branch.

6. **NIT** `platformio.ini`: Bench env comment says "Never flashed to Stephen's frame" — good, but the env exists in the repo and the instrument is broken (finding 1).

7. **Correctness** (no finding): Three states behave as specified:  
   - No card → SD error notice + 10 s retry (0277 preserved)  
   - Card + photos → splash → photo → slideshow (0277 preserved)  
   - Card + 0 photos → "no photos" notice held until photo arrives (new, correct)  
   `EMPTY_LIBRARY_SIM` guarded by `#ifdef`, only in `n16r8-photo-empty`, never in shipped `n16r8-photo`.

Verdict: FIX
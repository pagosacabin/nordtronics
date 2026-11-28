# reviewer: nvidia/nemotron-3-ultra-550b-a55b (NVIDIA hosted API)
# usage: {"prompt_tokens": 4346, "completion_tokens": 9367, "total_tokens": 13713, "prompt_tokens_details": {"cached_tokens": 0}, "completion_tokens_details": {"reasoning_tokens": 8661}}

1. **RESOLVED** — `EMPTY_LIBRARY_SIM` now only zeroes `s_lib_count`; `s_lib_max` is preserved as the real next free index (live_scan, lines 403–413).

2. **RESOLVED** — `finish_frame` clears the notice at entry, but every early-return path (hash mismatch, prompt not published, discarded) immediately posts a replacement notice; the success path stores a photo, making `s_lib_count > 0`. The panel always has something valid showing.

3. **RESOLVED** — `show_notice` now logs the actual hold time (`ms / 1000`, line 822).

4. **RESOLVED** — Magic `86400000` replaced by `NOTICE_HOLD_MS` constant (line 93).

5. **RESOLVED** — The empty-library branches don’t update `last_show`, but `s_lib_count == 0` short-circuits the slideshow gate; `last_show` is properly initialised when the first photo is stored (line 1291) or when a card with photos returns (line 1324).

6. **RESOLVED** — The bench environment `n16r8-photo-empty` is added and the instrument it enables is now correct.

---

**NEW FINDINGS**

1. **MINOR** — `finish_frame` comment (lines 1004–1007) claims “a **verified** frame supersedes any notice”, but `s_notice_until` is cleared at lines 1008–1009 **before** the hash check at line 1011. If verification fails, the notice was already cleared. Move the clear after the `memcmp` or reword the comment.

2. **MINOR** — No periodic re-scan of a **mounted** card. If the card is inserted empty at boot and photos are later added externally (without removal), the frame never re-scans; the “empty library” notice expires after 24 h and is not re-shown. (The requirement only mandates that *a stored photo* ends the empty state, so this is a usability gap, not a spec violation.)

3. **NIT** — `EMPTY_LIBRARY_SIM` log prefix uses six spaces (`"bench      : "`) while the rest of the file uses seven-character tags (`"sd         : "`, `"live       : "`).

4. **NIT** — Boot-time empty-library branch calls `splash_released()` (line 1168); card-return empty-library branch does not (line 1323). Logically correct (splash is long gone on return), but inconsistent.

5. **NIT** — `NOTICE_HOLD_MS` (24 h) expiry on a permanently mounted empty card leaves `s_notice_until` in the past with no automatic re-arm. Visually harmless (e-ink retains the image), but the variable becomes stale.

---

**Verdict: SHIP** — All original findings are resolved; the new items are minor nits or pre-existing architectural limits that don’t block the specified behaviour.
# 0334 — Copilot peer review (open lane, pane t17, branch hermes/0334-storage-notice)

Four passes.  Verdicts: FIX (3 findings) -> FIX (3 findings) -> FIX (1 MINOR) -> **SHIP**.
Each finding was fixed in a commit before the next pass; nothing was argued away.

## Pass 1 on ba7aa34 -> FIX
1. [MAJOR] live_scan()/order_build() did not set s_storage_fault when opendir() fails; at
   boot the library looks empty and the zero-count gate prevents slideshow retries while
   s_mounted prevents 0277's remount retries.
2. [MINOR] order_build() took every matching filename without a size check, so a non-frame
   left behind by a failed unlink could re-enter the shuffle, and an oversized file could be
   loaded as a truncated frame.
3. [MINOR] live_scan() treated any stat() failure as proof the file was invalid and tried to
   unlink it, risking deletion of an intact photo on a transient metadata error.

Fixed in 84e9083: a shared `live_file_is_frame()` helper (1 = frame, 0 = wrong size ->
unlink, -1 = stat failed -> never delete, treat as fault); opendir failure on a mounted card
sets the fault and the boot/remount paths prefer the storage notice over "no photos";
order_build applies the same size rule.

## Pass 2 on 84e9083 -> FIX
1. [MAJOR] order_build() failing to open the directory with a nonzero count set the fault but
   returned before s_order_dead, so the notice was never displayed.
2. [MINOR] a `-1` from live_file_is_frame() inside order_build() was skipped without setting
   the fault.
3. [MINOR] with zero usable photos the retry gate still required s_lib_count, so a mounted
   card's recovery was never detected automatically.

Fixed in 997e854: order_build sets s_order_dead on the failed open; a failed stat inside it
sets the fault; the main loop re-lists LIVE_DIR every 3 s while faulted with a zero count and
clears the notice when frames come back (0277's remount path cannot help a card that never
went away).

## Pass 3 on 997e854 -> FIX (one MINOR)
1. [MINOR] if every file was skipped after a failed stat in order_build(), it returned false
   without s_order_dead, so the notice path was not reached.

Fixed in 4ad83fc: order_build sets s_order_dead when the cycle ends empty on a fault.

## Pass 4 on 4ad83fc -> SHIP
"No findings -- the pass-3 issue is resolved, and this diff introduces no new issue.
Verdict: SHIP"

Raw pane scrollback: copilot-review-raw.txt (extraction is noisy; this file is the curated
digest and quotes the findings).

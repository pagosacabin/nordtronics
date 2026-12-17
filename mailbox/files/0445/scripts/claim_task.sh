#!/usr/bin/env bash
# claim_task.sh — race-safe mailbox task claimer for concurrent cronrunner workers.
#
# Picks the highest-priority (lowest task number, optional soft lane preference)
# unclaimed task in mailbox/inbox/, claims it via `git mv` -> mailbox/active/
# and commits atomically using pathspecs so concurrent claims do not collide.
#
# Handles:
#   - Race on the same inbox file: if `git mv` fails because another worker took
#     the file first, re-lists mailbox/inbox/ and claims the next task.
#   - git index.lock contention: bounded retries with exponential backoff + jitter.
#
# Output:
#   - stdout: claimed relative task path (e.g. mailbox/active/0412-split-mailbox-worker.md)
#   - stderr: diagnostics
#
# Exit codes:
#   0 = claimed a task
#   1 = queue empty (no unclaimed actionable tasks in mailbox/inbox/)
#   2 = broken repo, invalid arguments, or unrecoverable git/lock failure

set -uo pipefail

REPO="${MAILBOX_REPO:-}"
PREFER_LANE="${CLAIM_LANE:-}"
WORKER_ID="${CLAIM_WORKER_ID:-worker-B}"
DO_PUSH="${CLAIM_PUSH:-0}"
RESUME_MARKER="${CLAIM_RESUME_MARKER:-0}"
MAX_LOCK_RETRIES="${CLAIM_MAX_LOCK_RETRIES:-12}"
MAX_RACE_RETRIES="${CLAIM_MAX_RACE_RETRIES:-24}"

usage() {
  cat >&2 <<'EOF'
Usage: claim_task.sh [options]
  --repo PATH             Path to git repo containing mailbox/ (default: git top-level or /home/astroboy/nordtronics)
  --prefer game|infra     Soft lane preference (falls back to any unclaimed task)
  --worker ID             Worker identifier for commit message / claimed_by (default: worker-B)
  --resume-marker         Create mailbox/active/.resume-needed in the claim commit
  --push                  Push commit to origin after claiming
  --max-lock-retries N    Max retries on git index.lock contention (default: 12)
  --max-race-retries N    Max re-list attempts on concurrent claim race (default: 24)
EOF
}

while [ "$#" -gt 0 ]; do
  case "$1" in
    --repo)
      [ "$#" -ge 2 ] || { usage; exit 2; }
      REPO="$2"; shift 2 ;;
    --prefer)
      [ "$#" -ge 2 ] || { usage; exit 2; }
      PREFER_LANE="$2"; shift 2 ;;
    --worker)
      [ "$#" -ge 2 ] || { usage; exit 2; }
      WORKER_ID="$2"; shift 2 ;;
    --resume-marker)
      RESUME_MARKER=1; shift ;;
    --push)
      DO_PUSH=1; shift ;;
    --max-lock-retries)
      [ "$#" -ge 2 ] || { usage; exit 2; }
      MAX_LOCK_RETRIES="$2"; shift 2 ;;
    --max-race-retries)
      [ "$#" -ge 2 ] || { usage; exit 2; }
      MAX_RACE_RETRIES="$2"; shift 2 ;;
    -h|--help)
      usage; exit 0 ;;
    *)
      echo "[claim_task] unknown argument: $1" >&2
      usage; exit 2 ;;
  esac
done

if [ -z "$REPO" ]; then
  if top=$(git rev-parse --show-toplevel 2>/dev/null) && [ -d "$top/mailbox/inbox" ]; then
    REPO="$top"
  else
    REPO="/home/astroboy/nordtronics"
  fi
fi

if [ -n "$PREFER_LANE" ] && [ "$PREFER_LANE" != "game" ] && [ "$PREFER_LANE" != "infra" ]; then
  echo "[claim_task] invalid --prefer lane '$PREFER_LANE' (expected game or infra)" >&2
  exit 2
fi

if ! git -C "$REPO" rev-parse --git-dir >/dev/null 2>&1; then
  echo "[claim_task] broken repo: '$REPO' is not a git repository" >&2
  exit 2
fi

if [ ! -d "$REPO/mailbox/inbox" ]; then
  echo "[claim_task] broken repo: missing '$REPO/mailbox/inbox'" >&2
  exit 2
fi

mkdir -p "$REPO/mailbox/active" || {
  echo "[claim_task] failed to create '$REPO/mailbox/active'" >&2
  exit 2
}

ERR_TMP=$(mktemp)
trap 'rm -f "$ERR_TMP"' EXIT
LAST_GIT_ERR=""

log() {
  echo "[claim_task] $*" >&2
}

backoff_sleep() {
  local attempt="$1"
  local delay
  delay=$(awk -v a="$attempt" -v r="$RANDOM" 'BEGIN {
    p = (a > 5) ? 5 : a;
    base = 0.04 * (2 ^ (p - 1));
    if (base > 0.8) base = 0.8;
    jitter = (r % 50) / 1000.0;
    printf "%.3f", base + jitter;
  }')
  sleep "$delay"
}

# Runs `git -C "$REPO" ...` with bounded retries on index.lock contention.
# Return codes: 0 = ok, 1 = non-lock git failure, 2 = lock retry budget exhausted.
git_lock_safe() {
  local attempt=1
  local rc=0
  LAST_GIT_ERR=""
  while [ "$attempt" -le "$MAX_LOCK_RETRIES" ]; do
    git -C "$REPO" "$@" >/dev/null 2>"$ERR_TMP"
    rc=$?
    LAST_GIT_ERR=$(<"$ERR_TMP")
    if [ "$rc" -eq 0 ]; then
      return 0
    fi
    if printf '%s' "$LAST_GIT_ERR" | grep -qiE 'index\.lock|Unable to create .*\.lock|Another git process seems to be running'; then
      if [ "$attempt" -lt "$MAX_LOCK_RETRIES" ]; then
        log "git lock contention (attempt $attempt/$MAX_LOCK_RETRIES); backing off"
        backoff_sleep "$attempt"
        attempt=$((attempt + 1))
        continue
      fi
      log "git lock contention persisted after $MAX_LOCK_RETRIES attempts: $LAST_GIT_ERR"
      return 2
    fi
    return 1
  done
  return 2
}

fm_status() {
  awk 'NR==1 && $0!="---"{exit}
       NR>1 && $0=="---"{exit}
       NR>1 && /^status:/{
         v=$0
         sub(/^status:[ \t]*/, "", v)
         gsub(/[\047"]/, "", v)
         sub(/[ \t]+$/, "", v)
         print v
         exit
       }' "$1" 2>/dev/null
}

# Dependency gate (task 0445): a task whose `depends-on:` ids are not all in
# mailbox/staged/ or mailbox/archive/ must stay in inbox and never be claimed.
# Prints the dependency ids of the `depends-on:` front-matter field, one per line.
# Accepts `depends-on: [0440, 0444]`, `depends-on: ["0440", "0444"]` and a bare
# single id; an absent or empty field prints nothing.
fm_depends_on() {
  awk 'NR==1 && $0!="---"{exit}
       NR>1 && $0=="---"{exit}
       NR>1 && /^depends-on:/{
         v=$0
         sub(/^depends-on:[ \t]*/, "", v)
         gsub(/[][]/, "", v)
         gsub(/[\047"]/, "", v)
         gsub(/,/, " ", v)
         n=split(v, parts, /[ \t]+/)
         for (i=1; i<=n; i++) if (parts[i] != "") print parts[i]
         exit
       }' "$1" 2>/dev/null
}

# Returns 0 when every depends-on id has a file in mailbox/staged/ or
# mailbox/archive/; 1 when any dependency is still open (or unresolvable).
deps_satisfied() {
  local file="$1" dep
  local deps=()
  mapfile -t deps < <(fm_depends_on "$file")
  [ "${#deps[@]}" -gt 0 ] || return 0
  shopt -s nullglob
  for dep in "${deps[@]}"; do
    [ -n "$dep" ] || continue
    local closed=("$REPO/mailbox/staged/$dep"-*.md "$REPO/mailbox/archive/$dep"-*.md)
    if [ "${#closed[@]}" -eq 0 ]; then
      shopt -u nullglob
      return 1
    fi
  done
  shopt -u nullglob
  return 0
}

lane_rank_for() {
  local file="$1"
  local base
  base=$(basename "$file")
  if [ -z "$PREFER_LANE" ]; then
    echo "0"
    return
  fi
  local sample
  sample=$(printf '%s\n' "$base"; head -n 30 "$file" 2>/dev/null)
  if [ "$PREFER_LANE" = "game" ]; then
    if printf '%s' "$sample" | grep -qiE 'pocket-conquest|pc-02|game|fog|barbarian|capital|forest|letterbox|pvp|tiered-rulebook'; then
      echo "0"
    else
      echo "1"
    fi
  else
    if printf '%s' "$sample" | grep -qiE 'propane|ha|lel|ntfy|juicessh|cronrunner|herdr|vga|powerup|storage|mailbox'; then
      echo "0"
    else
      echo "1"
    fi
  fi
}

# Prints candidate basenames sorted by (lane_rank, numeric_task_id, filename).
list_candidates() {
  shopt -s nullglob
  local files=("$REPO"/mailbox/inbox/*.md)
  shopt -u nullglob
  [ "${#files[@]}" -gt 0 ] || return 0

  local f base st num lane
  for f in "${files[@]}"; do
    [ -f "$f" ] || continue
    base=$(basename "$f")
    # Skip if already present in mailbox/active/
    [ ! -e "$REPO/mailbox/active/$base" ] || continue
    # Skip held tasks
    if grep -q '^hold_until:' "$f" 2>/dev/null; then
      continue
    fi
    # Skip dependency-blocked tasks: unmet depends-on stays in inbox (task 0445)
    if ! deps_satisfied "$f"; then
      log "depends-on unmet; skipping $base (needs: $(fm_depends_on "$f" | tr '\n' ' '))"
      continue
    fi
    st=$(fm_status "$f")
    if [ -n "$st" ] && [ "$st" != "inbox" ] && [ "$st" != "pending" ] && [ "$st" != "filed" ]; then
      continue
    fi
    if [[ "$base" =~ ^([0-9]+)- ]]; then
      num=$((10#${BASH_REMATCH[1]}))
    else
      num=999999
    fi
    lane=$(lane_rank_for "$f")
    printf '%02d %09d %s\n' "$lane" "$num" "$base"
  done | LC_ALL=C sort | awk '{print $3}'
}

update_claimed_frontmatter() {
  local path="$1"
  local tmp_file
  tmp_file=$(mktemp)
  awk -v worker="$WORKER_ID" '
    BEGIN { in_fm=0; saw_status=0; saw_claimed=0 }
    NR==1 && $0=="---" { in_fm=1; print; next }
    in_fm==1 && $0=="---" {
      if (!saw_status) print "status: in_progress"
      if (!saw_claimed && worker != "") print "claimed_by: \"" worker "\""
      in_fm=0
      print
      next
    }
    in_fm==1 && /^status:/ {
      print "status: in_progress"
      saw_status=1
      next
    }
    in_fm==1 && /^iteration:/ {
      v=$0
      sub(/^iteration:[ \t]*/, "", v)
      if (v ~ /^[0-9]+$/) {
        print "iteration: " (v + 1)
      } else {
        print
      }
      next
    }
    in_fm==1 && /^claimed_by:/ {
      if (worker != "") {
        print "claimed_by: \"" worker "\""
      } else {
        print
      }
      saw_claimed=1
      next
    }
    { print }
  ' "$path" >"$tmp_file" && mv "$tmp_file" "$path"
}

race_attempt=1
while [ "$race_attempt" -le "$MAX_RACE_RETRIES" ]; do
  mapfile -t candidates < <(list_candidates)
  if [ "${#candidates[@]}" -eq 0 ]; then
    log "queue empty: no unclaimed tasks in mailbox/inbox/"
    exit 1
  fi

  base="${candidates[0]}"
  rel_src="mailbox/inbox/$base"
  rel_dst="mailbox/active/$base"

  if [ ! -f "$REPO/$rel_src" ] || [ -e "$REPO/$rel_dst" ]; then
    log "race: $rel_src unavailable before mv; re-listing (attempt $race_attempt/$MAX_RACE_RETRIES)"
    race_attempt=$((race_attempt + 1))
    continue
  fi

  git_lock_safe mv "$rel_src" "$rel_dst"
  mv_rc=$?
  if [ "$mv_rc" -eq 2 ]; then
    exit 2
  elif [ "$mv_rc" -ne 0 ]; then
    if [ ! -e "$REPO/$rel_src" ] || [ -e "$REPO/$rel_dst" ] || \
       printf '%s' "$LAST_GIT_ERR" | grep -qiE 'bad source|does not exist|not under version control|destination.*exists|already exists'; then
      log "race: $rel_src taken by another worker; re-listing (attempt $race_attempt/$MAX_RACE_RETRIES)"
      race_attempt=$((race_attempt + 1))
      continue
    fi
    log "git mv failed unexpectedly on $rel_src: $LAST_GIT_ERR"
    exit 2
  fi

  update_claimed_frontmatter "$REPO/$rel_dst"

  commit_paths=("$rel_src" "$rel_dst")
  if [ "$RESUME_MARKER" -eq 1 ]; then
    sentinel="mailbox/active/.resume-needed"
    : >"$REPO/$sentinel"
    git_lock_safe add "$rel_dst" "$sentinel"
    add_rc=$?
    commit_paths+=("$sentinel")
  else
    git_lock_safe add "$rel_dst"
    add_rc=$?
  fi
  if [ "$add_rc" -ne 0 ]; then
    log "git add failed after claiming $rel_dst: $LAST_GIT_ERR"
    exit 2
  fi

  commit_msg="Claim ${base%.md} -> mailbox/active/ (${WORKER_ID})"
  git_lock_safe commit -q -m "$commit_msg" -- "${commit_paths[@]}"
  commit_rc=$?
  if [ "$commit_rc" -eq 2 ]; then
    exit 2
  elif [ "$commit_rc" -ne 0 ]; then
    if [ ! -e "$REPO/$rel_dst" ]; then
      log "race: $rel_dst vanished before commit; re-listing"
      race_attempt=$((race_attempt + 1))
      continue
    fi
    log "git commit failed for $rel_dst: $LAST_GIT_ERR"
    exit 2
  fi

  if [ "$DO_PUSH" -eq 1 ]; then
    if ! git -C "$REPO" push origin HEAD >/dev/null 2>"$ERR_TMP"; then
      log "warning: push failed after local claim ($rel_dst): $(<"$ERR_TMP")"
      exit 2
    fi
  fi

  printf '%s\n' "$rel_dst"
  exit 0
done

log "exhausted $MAX_RACE_RETRIES race retries without claiming a task"
exit 1

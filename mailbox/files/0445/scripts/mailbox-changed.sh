#!/usr/bin/env bash
# mailbox-changed.sh — $0-cost wakeAgent gate + protocol/peak digest for the
# Juno <-> Hermes mailbox worker jobs (nordtronics task 0082, optimization 1).
#
# Contract (Hermes cron `script=`):
#   * stdout is injected into the agent prompt as the "Script Output" block.
#   * the LAST non-empty stdout line, when it is the JSON {"wakeAgent": false},
#     skips the agent run entirely for that tick — no LLM call, no delivery.
#
# "Mailbox unchanged" is measured against git, not file mtimes: Juno pushes new
# tasks to origin, so a local mtime stamp would never see new work arrive.
# Unchanged means ALL of:
#   * the repo exists and `git fetch origin main` succeeds
#   * local `main` == `origin/main`
#   * HEAD is on `main` (a tick that died mid-branch must be recovered)
#   * no tracked modifications inside mailbox/ (rule 17 debris blocks the pull)
#   * no unpushed local commits on main
#
# Any error (missing repo, failed fetch, stray branch) FAILS OPEN — the agent
# wakes — so a broken gate can never silently stall the queue.
#
# This script also runs the protocol-version checker, because a cron job carries
# exactly ONE `script` slot: the PROTOCOL:/PEAK: digest the worker prompt depends
# on (Step 0 / Step 0b) is emitted here alongside the gate verdict.
#
# Env overrides: MAILBOX_REPO, MAILBOX_PROTOCOL_CHECKER, MAILBOX_GATE_LOG.
set -uo pipefail

REPO="${MAILBOX_REPO:-/home/astroboy/nordtronics}"
CHECKER="${MAILBOX_PROTOCOL_CHECKER:-$HOME/.hermes/profiles/cronrunner/scripts/mailbox-protocol-check.py}"
GATE_LOG="${MAILBOX_GATE_LOG:-$HOME/.hermes/profiles/cronrunner/mailbox-gate.log}"
# Slow re-probe cadence for parked (decision-blocked) tasks — see the in_flight block.
SLOW_STAMP="${MAILBOX_SLOW_STAMP:-$HOME/.hermes/profiles/cronrunner/mailbox-slow-wake.stamp}"
SLOW_WAKE_SECS="${MAILBOX_SLOW_WAKE_SECS:-7200}"

# front-matter `status:` of a task file (quotes and trailing space stripped);
# empty when the file carries no front-matter at all (task 0071).
fm_status() {
  awk 'NR==1 && $0!="---"{exit}
       NR>1 && $0=="---"{exit}
       NR>1 && /^status:/{v=$0; sub(/^status:[ \t]*/,"",v); gsub(/[\047"]/,"",v); sub(/[ \t]+$/,"",v); print v; exit}' "$1" 2>/dev/null
}

# Dependency gate (task 0445): prints the depends-on ids of a task, one per line.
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

# 0 when every depends-on id has a file in mailbox/staged/ or mailbox/archive/.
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

# ---- protocol + peak digest (subsumes the former pre-run script) ------------
if [ -f "$CHECKER" ]; then
  PY=""
  for cand in "$HOME/.hermes/hermes-agent/venv/bin/python" "$(command -v python3)" /usr/bin/python3; do
    if [ -n "$cand" ] && command -v "$cand" >/dev/null 2>&1; then PY="$cand"; break; fi
  done
  if [ -n "$PY" ]; then
    # The checker always exits 0 (non-strict) and prints PEAK:/PROTOCOL: lines.
    "$PY" "$CHECKER" 2>/dev/null || echo "PROTOCOL: ERROR checker exited non-zero"
  else
    echo "PROTOCOL: ERROR no python interpreter found for $CHECKER"
  fi
else
  echo "PROTOCOL: ERROR checker missing at $CHECKER"
fi

# ---- git-state gate ---------------------------------------------------------
reasons=""

if ! git -C "$REPO" rev-parse --git-dir >/dev/null 2>&1; then
  reasons="$reasons repo-unavailable"
else
  if ! git -C "$REPO" fetch --quiet origin main 2>/dev/null; then
    reasons="$reasons fetch-failed"
  fi
  local_main=$(git -C "$REPO" rev-parse main 2>/dev/null || echo "")
  remote_main=$(git -C "$REPO" rev-parse origin/main 2>/dev/null || echo "")
  if [ -z "$local_main" ] || [ -z "$remote_main" ]; then
    reasons="$reasons ref-unavailable"
  elif [ "$local_main" != "$remote_main" ]; then
    reasons="$reasons main-not-at-origin/main"
  fi
  head_ref=$(git -C "$REPO" rev-parse --abbrev-ref HEAD 2>/dev/null || echo "?")
  if [ "$head_ref" != "main" ]; then
    reasons="$reasons head-on-$head_ref"
  fi
  if [ -n "$(git -C "$REPO" status --porcelain --untracked-files=no -- mailbox 2>/dev/null)" ]; then
    reasons="$reasons dirty-mailbox"
  fi
  ahead=$(git -C "$REPO" rev-list --count origin/main..main 2>/dev/null || echo 0)
  if [ "${ahead:-0}" != "0" ]; then
    reasons="$reasons $ahead-unpushed-commit(s)"
  fi
  # drain mode: a pickup leaves a durable resume marker so a half-done task is
  # wake-visible even though main == origin/main (task 0198).
  if [ -f "$REPO/mailbox/active/.resume-needed" ]; then
    reasons="$reasons resume-needed"
  fi
  # A task filed LOCALLY on this machine (Stephen/Juno writing the file here, not
  # pushed) moves no git ref, so every check above is blind to it and the tick is
  # skipped forever (seen: 0124, 2026-10-07). Wake on a non-empty mailbox/inbox/
  # so such a task is picked up with no 'Juno push' git-state faking (task 0126).
  # Only a file whose front-matter says `status: inbox` is work (mailbox/README.md
  # "Transitions"); a task may also arrive with NO front-matter at all (task 0071),
  # so an absent status still wakes. A withdrawn file parked in inbox/ must NOT
  # wake the worker every tick: 0176 carries `status: superseded` + "Do not pick
  # up", and mere file presence woke every tick from 2026-11-13 to 2026-11-17 for
  # no work at all ($0-cost gate defeated). Reason string kept as inbox-non-empty
  # for log continuity. `status: pending` counts as work too: Juno filed 0242 and
  # 0243 with it (task 0242), and a status the gate does not recognise is a task
  # that only a git push can ever wake for.  `status: filed` counts as work too:
  # Juno filed 0281/0282/0283 with it on 2026-11-27, and with that status
  # unrecognised the two remaining tasks were invisible to this gate the moment
  # the tick that took 0281 pushed (main == origin/main, clean mailbox).  A file
  # carrying `hold_until:` is not work yet (task 0281 rule 28), so it never wakes.
  actionable=$(for f in "$REPO"/mailbox/inbox/*.md; do
      [ -e "$f" ] || continue
      st=$(fm_status "$f")
      if [ -z "$st" ] || [ "$st" = "inbox" ] || [ "$st" = "pending" ] || [ "$st" = "filed" ]; then
        grep -q '^hold_until:' "$f" 2>/dev/null && continue
        # A dependency-blocked task is not claimable yet, so it must not wake the
        # worker every tick either (task 0445).
        if ! deps_satisfied "$f"; then continue; fi
        echo "$f"
      fi
    done 2>/dev/null | head -n1)
  if [ -n "$actionable" ]; then
    reasons="$reasons inbox-non-empty"
  fi
  # A pickup in active/ is work the worker itself started, and its own push puts
  # main back level with origin/main — so every check above is blind to it and a
  # tick that dies after pickup is never resumed (task 0242: 0241 sat in active/
  # from 07:30 to 18:10 MST through 20+ wake=false ticks). Wake on an
  # `status: in_progress` task in active/. A decision-blocked task also stays
  # `in_progress` there by protocol (README "Blocked"), so one that declares
  # `DECISION OWED` is parked and must NOT wake every tick forever — the quiet
  # case this gate exists to keep.
  in_flight=$(for f in "$REPO"/mailbox/active/*.md; do
      [ -e "$f" ] || continue
      [ "$(fm_status "$f")" = "in_progress" ] || continue
      # Case-insensitive: four parked tasks (0392/0393/0394/0401) declare it in
      # prose case ("decision owed"), and a case-sensitive match woke the worker
      # on all of them every tick (222 wake=true lines in the gate log by
      # 2026-12-12). The phrase is the mailbox's own blocked vocabulary either way.
      grep -qi 'decision owed' "$f" 2>/dev/null && continue
      echo "$f"
    done 2>/dev/null | head -n1)
  if [ -n "$in_flight" ]; then
    reasons="$reasons active-in-progress"
  fi
  # Parked-but-reprobeable work: once every parked task is skipped above, nothing
  # wakes this gate, so a task waiting on an exhausted reviewer quota can strand
  # for weeks (0394 waits on Copilot's 2027-01-02 reset). Wake on a slow cadence
  # instead of every 15 minutes: 12 paid runs a day for re-probing environment
  # blockers, not 96. Fail-open by design — an unwritable stamp wakes.
  if [ -z "$in_flight" ]; then
    parked=$(for f in "$REPO"/mailbox/active/*.md; do
        [ -e "$f" ] || continue
        [ "$(fm_status "$f")" = "in_progress" ] || continue
        echo "$f"; break
      done 2>/dev/null)
    if [ -n "$parked" ]; then
      now_s=$(date +%s)
      last_s=$(cat "$SLOW_STAMP" 2>/dev/null || echo 0)
      case "$last_s" in ''|*[!0-9]*) last_s=0 ;; esac
      if [ $((now_s - last_s)) -ge "$SLOW_WAKE_SECS" ]; then
        printf '%s\n' "$now_s" >"$SLOW_STAMP" 2>/dev/null
        reasons="$reasons parked-reprobe-due"
      fi
    fi
  fi
fi

reasons="${reasons# }"
stamp=$(date -u +%Y-%m-%dT%H:%M:%SZ)

if [ -z "$reasons" ]; then
  echo "GATE: unchanged (main == origin/main, HEAD on main, mailbox clean) [$stamp]"
  echo "{\"wakeAgent\": false}"
  printf '%s GATE wake=false unchanged\n' "$stamp" >>"$GATE_LOG" 2>/dev/null
else
  echo "GATE: mailbox changed -> $reasons [$stamp]"
  echo "{\"wakeAgent\": true, \"context\": {\"mailbox_changed\": true, \"reasons\": \"$reasons\"}}"
  printf '%s GATE wake=true %s\n' "$stamp" "$reasons" >>"$GATE_LOG" 2>/dev/null
fi

# Keep the gate log bounded (~1 line per tick).
if [ -f "$GATE_LOG" ] && [ "$(wc -l <"$GATE_LOG" 2>/dev/null || echo 0)" -gt 1000 ]; then
  tail -n 500 "$GATE_LOG" >"$GATE_LOG.tmp" 2>/dev/null && mv "$GATE_LOG.tmp" "$GATE_LOG" 2>/dev/null
fi

exit 0

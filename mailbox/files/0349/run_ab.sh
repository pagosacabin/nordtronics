#!/usr/bin/env bash
# A/B driver for task 0349. Usage: run_ab.sh <a|b>
set -u
RUN="$1"
BASE=/home/astroboy/.hermes/profiles/cronrunner/cache/scratch/moa-ab
DIR="$BASE/run-$RUN"
export PATH="$BASE/venv/bin:$PATH"
export HERMES_HOME=/home/astroboy/.hermes
PROMPT="$(cat "$BASE/prompt.txt")"
if [ "$RUN" = "a" ]; then MODEL="moa:deepseek-review"; else MODEL="deepseek-flash"; fi
cd "$DIR" || exit 1
start=$(date +%s)
timeout 900 hermes -z "$PROMPT" -m "$MODEL" --usage-file "$BASE/usage-run-$RUN.json" --yolo > "$BASE/log-run-$RUN.txt" 2>&1
rc=$?
end=$(date +%s)
{
  echo ""
  echo "=== DRIVER: rc=$rc wall_seconds=$((end-start)) model=$MODEL ==="
  echo "=== pytest after run ==="
  "$BASE/venv/bin/python" -m pytest -q 2>&1 | tail -5
  echo "=== files ==="
  ls -l "$DIR"
} >> "$BASE/log-run-$RUN.txt" 2>&1

#!/usr/bin/env bash
# 0445 depends-on gate probe — builds a throwaway clone and exercises:
#   A) claim_task.sh skips a depends-on-unmet inbox task and claims the next one
#   B) mailbox-transition.py --mode claim refuses the blocked task (exit 5)
#   C) mailbox-changed.sh does not wake for a depends-on-blocked inbox task
#   D) negative control: once the dependency lands in mailbox/staged/, the claim
#      is allowed
set -uo pipefail
WORK=$(mktemp -d)
trap 'rm -rf "$WORK"' EXIT
REPO=/home/astroboy/nordtronics
SCRIPTS="$HOME/.hermes/profiles/cronrunner/scripts"

git init -q --bare "$WORK/origin.git"
git clone -q "$WORK/origin.git" "$WORK/w"
cd "$WORK/w"
git config user.email probe@local; git config user.name probe
mkdir -p mailbox/inbox mailbox/active mailbox/staged mailbox/archive
printf "protocol_version: 1.6.0\n" > mailbox/README.md
cat > mailbox/inbox/9001-blocked.md <<'EOF'
---
task_id: "9001"
status: inbox
iteration: 0
depends-on: [9998, 9999]
---

# 9001 blocked task
EOF
cat > mailbox/inbox/9002-free.md <<'EOF'
---
task_id: "9002"
status: inbox
iteration: 0
depends-on: []
---

# 9002 free task
EOF
cat > mailbox/staged/9998-staged-dep.md <<'EOF'
---
task_id: "9998"
status: staged
iteration: 1
---

# 9998 already staged
EOF
git add -A && git commit -qm init && git branch -M main && git push -q origin main

echo "=== fixture: 9001 depends-on [9998, 9999]; 9998 staged, 9999 missing ==="
echo
echo "=== C) mailbox-changed.sh with ONLY the blocked task in inbox ==="
mv mailbox/inbox/9002-free.md "$WORK/9002-free.md"
git add -A && git commit -qm "only blocked task" && git push -q origin main
MAILBOX_REPO="$WORK/w" MAILBOX_GATE_LOG="$WORK/gate.log" bash "$SCRIPTS/mailbox-changed.sh" | tail -3
echo
echo "=== C2) control: add the unblocked task back -> must wake ==="
mv "$WORK/9002-free.md" mailbox/inbox/9002-free.md
git add -A && git commit -qm "unblocked task present" && git push -q origin main
MAILBOX_REPO="$WORK/w" MAILBOX_GATE_LOG="$WORK/gate.log" bash "$SCRIPTS/mailbox-changed.sh" | tail -3
echo
echo "=== A) claim_task.sh: must skip 9001 and claim 9002 ==="
MAILBOX_REPO="$WORK/w" bash "$REPO/tools/cronrunner/claim_task.sh" --repo "$WORK/w" --worker probe --resume-marker
echo "exit=$?  claimed=$(git -C "$WORK/w" log --oneline -1)"
echo "active/: $(ls "$WORK/w/mailbox/active" | tr '\n' ' ')"
echo "inbox/ left: $(ls "$WORK/w/mailbox/inbox" | tr '\n' ' ')"
echo
echo "=== B) mailbox-transition.py --mode claim 9001 (depends-on unmet) ==="
MAILBOX_REPO="$WORK/w" python3 "$SCRIPTS/mailbox-transition.py" --mode claim --task 9001 --worker probe
echo "exit=$?"
echo "9001 still in inbox: $(test -f "$WORK/w/mailbox/inbox/9001-blocked.md" && echo yes || echo no)"
echo
echo "=== D) control: 9999 lands in staged/ -> 9001 claim allowed ==="
cat > "$WORK/w/mailbox/staged/9999-second-dep.md" <<'EOF'
---
task_id: "9999"
status: staged
iteration: 1
---

# 9999 now staged
EOF
git -C "$WORK/w" add -A && git -C "$WORK/w" commit -qm "9999 staged" && git -C "$WORK/w" push -q origin main
MAILBOX_REPO="$WORK/w" python3 "$SCRIPTS/mailbox-transition.py" --mode claim --task 9001 --worker probe --dry-run
echo "exit=$?"

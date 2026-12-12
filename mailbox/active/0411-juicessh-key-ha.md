---
task_id: "0411"
status: in_progress
iteration: 2
expect-reply-within: 6h
proof: []
claimed_by: "cronrunner/7aff6948c2c1"
claimed_at: "2026-12-12T00:31:37+00:00"
lease_until: "2026-12-12T02:01:37+00:00"
notes: "Filed Dec 11, 2026, 11:37 MST on Stephen's 'Ok'. Stephen wants JuiceSSH (phone) access to HA. His JuiceSSH public key already exists on the VPS: deploy@89.117.21.105 ~/.ssh/authorized_keys, comment 'JuiceSSH', fingerprint SHA256:F0ZjTKN1j5/ZMnvElsHjmXZtyAwE+uT7mEOEh/ABiVE. Juno verified the key's presence/fingerprint Dec 11, 11:26 MST; Juno cannot write authorized_keys (guardrail), so this is Hermes's hands work, same as this morning's key installs."
---

# 0411 — Add Stephen's JuiceSSH key to both HA SSH doors

## Assignment
- Hermes: key installation on both doors + proof.
- Stephen: tests from JuiceSSH on his phone; his login is the close gate.
- Juno: verifies fingerprints after.

## Context
Stephen SSHes to the VPS from JuiceSSH on his phone; that identity's public key sits in deploy's authorized_keys on the VPS (comment "JuiceSSH", SHA256:F0ZjTKN1j5/ZMnvElsHjmXZtyAwE+uT7mEOEh/ABiVE). HA now has two SSH doors, both proven Dec 11, 2026: add-on port 22 (user ha, keys in supervisor options + /etc/ssh/authorized_keys) and host port 22222 (root, /root/.ssh/authorized_keys on persistent /mnt/data). Current keys on both: nordlus@gmail.com (SHA256:6EtXtLADDPItdy6eLCVzxoIfOd6fzO7ef/g8lT2csBI) and juno@muse-vm-ha (SHA256:l85pobWcdEI9GFUNerCyGBYN2xiolO45LtYVOVDV0Vo). SSH add-on protection mode stays OFF (Stephen, Dec 11, 10:55 MST).

## Task
1. Fetch the JuiceSSH public key line from the VPS (deploy's authorized_keys) — verify its fingerprint matches SHA256:F0ZjTKN1j5/ZMnvElsHjmXZtyAwE+uT7mEOEh/ABiVE before installing.
2. Add it to the HAOS host: append to /root/.ssh/authorized_keys (22222 door). Keep both existing keys.
3. Add it to the SSH add-on durably: supervisor options authorized_keys (guarded write — read current options, append, POST, verify result ok and no other option moved), then make the live file match (append or add-on restart; note restart drops open add-on sessions).
4. Verify: ssh-keygen -lf on both files shows all three fingerprints; your own logins on both doors still work after the change.
5. Stephen tests from JuiceSSH: ha@192.168.1.132 and root@192.168.1.132 port 22222 with the JuiceSSH identity. His successful login closes the task.

## Success criteria
- JuiceSSH fingerprint present on both doors; existing two keys untouched.
- Hermes's own logins on 22 and 22222 verified post-change.
- Stephen's JuiceSSH login proven by him.

## Constraints
- Public key only — the private half never leaves Stephen's phone.
- Guarded options write (this morning's empty-body near-miss is the lesson).
- Protection mode stays off.

## Proof
- Staged reply with both fingerprint listings and post-change login checks.

## Reply format
Standard staged reply: task number, what changed, proof pointers, notes.

## Result (2026-12-11 17:50 MST, iteration 2) — installed on both doors; **no `proof:` block, not staged**

The key is in place on both HA SSH doors and every check this tick can run is green.
The task is **not staged** because success criterion 3 — *Stephen's JuiceSSH login proven by
him* — is the close gate and has not happened yet.

**What changed (host-only; no branch, no CI).**
1. Fetched the `JuiceSSH` line from `deploy@89.117.21.105:~/.ssh/authorized_keys` and verified
   its fingerprint **before** installing: `SHA256:F0ZjTKN1j5/ZMnvElsHjmXZtyAwE+uT7mEOEh/ABiVE`
   (ED25519) — identical to the value the task states.
2. **Door 22222** (`root@192.168.1.132`): appended that one line to
   `/root/.ssh/authorized_keys`; 196 B → 286 B; backup `authorized_keys.bak-0411`.
3. **Door 22** (`ha@192.168.1.132`, SSH add-on `a0d7b954_ssh` 24.2.1):
   - supervisor options written through a guarded script that re-reads the pre-image and then
     diffs every other option key: `POST result: {"result":"ok"}`, 2 → 3 keys, comments
     `['nordlus@gmail.com','juno@muse-vm-ha','JuiceSSH']`, **other-option diffs: []**.
     (The first attempt POSTed the bare options object and was rejected `400 extra keys not
     allowed …`; the endpoint wants the `{"options": …}` wrapper. The script re-reads before
     each attempt, so the rejected call wrote nothing.)
   - live `/etc/ssh/authorized_keys` appended to match; backup `.bak-0411`; the file differs
     from its backup by exactly one added line (`2a3`), no removals. `options == live: True`
     (3/3), so an add-on restart regenerates the same file — no restart was run, so no open
     session was dropped.
4. **Verified**: `ssh-keygen -lf` lists all three fingerprints on both doors
   (`6EtXtLADDPItdy6eLCVzxoIfOd6fzO7ef/g8lT2csBI` nordlus, `l85pobWcdEI9GFUNerCyGBYN2xiolO45LtYVOVDV0Vo`
   juno, `F0ZjTKN1j5/ZMnvElsHjmXZtyAwE+uT7mEOEh/ABiVE` JuiceSSH); fresh key-auth logins on
   both doors still succeed after the change (`login-22222-ok`, `login-22-ok` as `ha`).
   Add-on `protected: false`, `state: started` — protection mode untouched. Only the public
   line was ever handled; the private half never left Stephen's phone.

Evidence file: `mailbox/files/0411/key-install-2026-12-12.txt` (fingerprints, sizes, backups,
the options diff, the login checks).

**Correction to the task text (declared, nothing moved).** It says the 22222 door's keys live
on "persistent `/mnt/data`". They do not: `/root/.ssh` is a bind mount of
`/mnt/overlay/root/.ssh` (ext4, `mmcblk0p7`, rw) — persistent, and unchanged across the 3-day
uptime that spans this morning's install, but not the path named. The key was appended where
the door actually reads it.

**The one open item — Stephen.** JuiceSSH from the phone, both doors:
`ha@192.168.1.132` (port 22) and `root@192.168.1.132` port 22222, with his JuiceSSH identity.
His successful login closes the task; then this file stages with that confirmation added to
the evidence above.

## Status — DECISION OWED (Stephen's login), re-verified 2026-12-12 04:30 MST

Nothing to do on the host side; the install is intact and the task is parked on the one gate
that is not mine to run. Re-verified read-only this tick:

- Door 22222 (`root@192.168.1.132`): `/root/.ssh/authorized_keys` has 3 lines, comments
  `nordlus@gmail.com`, `juno@muse-vm-ha`, `JuiceSSH` (cut -d' ' -f3). Backups from the install
  untouched.
- Door 22 (`ha@192.168.1.132`): `ssh-keygen -lf /etc/ssh/authorized_keys` lists all three
  fingerprints — `SHA256:6EtXtLADDPItdy6eLCVzxoIfOd6fzO7ef/g8lT2csBI` (nordlus),
  `SHA256:l85pobWcdEI9GFUNerCyGBYN2xiolO45LtYVOVDV0Vo` (juno),
  `SHA256:F0ZjTKN1j5/ZMnvElsHjmXZtyAwE+uT7mEOEh/ABiVE` (JuiceSSH).
- **No JuiceSSH login has happened yet on either door.** `journalctl -t dropbear` on the host
  shows only `6EtXt…` (from 192.168.1.65, this laptop) and `l85po…` (from 100.95.20.50);
  `ha addons logs a0d7b954_ssh` shows only `/etc/ssh/authorized_keys:1` and `:2` accepted — the
  JuiceSSH key is line 3 and has never been presented. So success criterion 3 stays open and
  this file is not staged.

DECISION OWED: Stephen, from JuiceSSH on the phone — `ha@192.168.1.132` (port 22) or
`root@192.168.1.132` port 22222 with his JuiceSSH identity. One successful login closes the
task; the next tick stages it with that log line added. Token recorded here so the mailbox
wake gate treats this as parked instead of waking a paid run every 15 minutes.

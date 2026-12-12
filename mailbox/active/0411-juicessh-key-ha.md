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

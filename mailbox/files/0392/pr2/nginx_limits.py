#!/usr/bin/env python3
"""0392 PR2: add per-IP connection/request limits to the preview bridge location.

Scoped editor: it refuses unless the anchor block is present exactly once, and
refuses if the change is already applied. Idempotent, no first-match editing.
"""
import re
import shutil
import sys

PATH = "/etc/nginx/sites-enabled/nordtronics.io"
BACKUP = "/etc/nginx/backups/nordtronics.io.bak-0392pr2"
LOC = "location /pocket-conquest-preview/bridge/ {"
ZONES = """
# 0392 PR2 (PC-06 proxy limits): bound one caller's request rate and concurrent
# connections at the proxy as well as in the bridge itself. $binary_remote_addr
# is the TCP peer: behind Cloudflare that is an edge address, so these limits
# bound a single edge's pile-up rather than one end user -- the bridge's own
# per-IP buckets (which read the proxy-appended X-Forwarded-For hop) stay the
# per-user limit. Declared, not hidden.
limit_conn_zone $binary_remote_addr zone=pcbridge_conn:10m;
limit_req_zone $binary_remote_addr zone=pcbridge_req:10m rate=20r/s;
"""

text = open(PATH, encoding="utf-8").read()

if text.count(LOC) != 1:
    sys.exit("refusing: %r appears %d times" % (LOC, text.count(LOC)))
if "limit_conn pcbridge_conn" in text:
    sys.exit("already applied")

start = text.index(LOC)
end = text.index("\n    }", start)
block = text[start:end]

if "client_max_body_size 64k;" not in block:
    sys.exit("refusing: the expected body-size line is not in the bridge block")
block = block.replace("client_max_body_size 64k;", "client_max_body_size 16k;")
block += ("\n        limit_conn pcbridge_conn 8;\n"
          "        limit_req zone=pcbridge_req burst=30 nodelay;\n"
          "        limit_conn_status 429;\n"
          "        limit_req_status 429;")

text = text[:start] + block + text[end:]

anchor = "limit_req_zone $binary_remote_addr zone=nordtronics:10m rate=10r/s;\n"
if text.count(anchor) != 1:
    sys.exit("refusing: the site's own limit_req_zone anchor is not unique")
text = text.replace(anchor, anchor + ZONES, 1)

shutil.copy2(PATH, BACKUP)
with open(PATH, "w", encoding="utf-8") as fh:
    fh.write(text)
print("edited %s (backup %s)" % (PATH, BACKUP))

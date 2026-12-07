"""Updates the CSP script hash in index.html after any edit of the inline script.

Usage:  python csp_hash.py          (rewrites index.html in place; run before every commit)
        python csp_hash.py --check  (exit 1 if the hash is stale; used to verify)
"""
import base64
import hashlib
import re
import sys

PATH = "index.html"
html = open(PATH, encoding="utf-8", newline="").read()
scripts = re.findall(r"<script>(.*?)</script>", html, re.S)
if len(scripts) != 1:
    sys.exit("expected exactly one inline <script>, found %d" % len(scripts))
# Browsers normalise CRLF/CR to LF before hashing, so hash the normalised text (works on any checkout).
text = scripts[0].replace("\r\n", "\n").replace("\r", "\n")
digest = base64.b64encode(hashlib.sha256(text.encode("utf-8")).digest()).decode()
new = re.sub(r"script-src 'sha256-[^']*'", "script-src 'sha256-%s'" % digest, html, count=1)
if "--check" in sys.argv:
    print("ok" if new == html else "STALE")
    sys.exit(0 if new == html else 1)
open(PATH, "w", encoding="utf-8", newline="").write(new)
print("script-src 'sha256-%s'" % digest)

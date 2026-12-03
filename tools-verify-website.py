#!/usr/bin/env python3
"""Check every local href/src/action/background and CSS url() in the repo
root website + play/ resolves to a real file. Prints a summary and per-file missing refs."""
import os, re, sys, urllib.parse
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
ATTR = re.compile(r"(?:href|src|action|background)\s*=\s*\"([^\"]*)\"|(?:href|src|action|background)\s*=\s*'([^']*)'", re.I)
URLCSS = re.compile(r"url\(\s*['\"]?([^)'\"]+)['\"]?\s*\)")

missing = defaultdict(list)
checked = 0

def check_ref(page_path, ref):
    global checked
    if not ref or ref.startswith(("#", "mailto:", "javascript:", "data:", "http://", "https://", "//")):
        return
    ref = ref.split("#")[0].split("?")[0]
    if not ref:
        return
    checked += 1
    target = os.path.normpath(os.path.join(os.path.dirname(page_path), urllib.parse.unquote(ref)))
    if not os.path.exists(target):
        missing[os.path.relpath(page_path, HERE)].append(ref)

for root, _d, files in os.walk(HERE):
    if ".git" in root.split(os.sep):
        continue
    if "site-assets" in root.split(os.sep) or "play" in root.split(os.sep) and "assets" in root.split(os.sep):
        continue
    for f in files:
        if f.endswith(".html"):
            p = os.path.join(root, f)
            txt = open(p, encoding="utf-8", errors="ignore").read()
            for m in ATTR.finditer(txt):
                check_ref(p, m.group(1) or m.group(2))
            for m in URLCSS.finditer(txt):
                check_ref(p, m.group(1))

for root, _d, files in os.walk(os.path.join(HERE, "site-assets")):
    for f in files:
        if f.endswith(".css"):
            p = os.path.join(root, f)
            txt = open(p, encoding="utf-8", errors="ignore").read()
            for m in URLCSS.finditer(txt):
                check_ref(p, m.group(1))

print(f"checked {checked} local refs")
total_missing = sum(len(v) for v in missing.values())
print(f"missing: {total_missing} refs across {len(missing)} files")
from collections import Counter
c = Counter()
for refs in missing.values():
    for r in refs:
        c[r] += 1
for ref, n in c.most_common(60):
    print(f"{n:4d}  {ref}")

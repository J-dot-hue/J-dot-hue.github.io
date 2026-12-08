"""Fail if any content page is missing a non-empty `clearance:` field.

Run: python tools/check_clearance.py
The publish workflow runs this before building, so nothing without a
clearance note can go live.
"""
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SECTIONS = ["publications", "talks", "projects", "data"]
missing = []
for section in SECTIONS:
    for path in (ROOT / section).rglob("*.qmd"):
        if path.name == "index.qmd" and path.parent.name == section:
            continue  # listing page
        text = path.read_text(encoding="utf-8")
        m = re.match(r"^---\n(.*?)\n---", text, re.S)
        front = m.group(1) if m else ""
        cm = re.search(r'^clearance:\s*"?([^"\n]*)"?', front, re.M)
        if not cm or not cm.group(1).strip():
            missing.append(str(path.relative_to(ROOT)))
if missing:
    print("Missing clearance note:\n  " + "\n  ".join(missing))
    sys.exit(1)
print("All content pages have a clearance note.")

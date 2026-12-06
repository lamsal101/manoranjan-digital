#!/usr/bin/env python3
"""Replace the placeholder site address with your real GitHub Pages address.

Usage:  python3 tools/set-site-url.py https://yourusername.github.io/your-repo
        (use https://yourusername.github.io if the repo is named yourusername.github.io)
"""
import sys, pathlib
OLD = "https://YOUR-USERNAME.github.io/REPO-NAME"
if len(sys.argv) != 2 or not sys.argv[1].startswith("https://"):
    sys.exit(__doc__)
new = sys.argv[1].rstrip("/")
root = pathlib.Path(__file__).resolve().parent.parent
count = 0
for f in root.rglob("*"):
    if f.is_file() and f.suffix in {".html", ".xml", ".txt", ".md"}:
        t = f.read_text(encoding="utf-8")
        if OLD in t:
            f.write_text(t.replace(OLD, new), encoding="utf-8"); count += 1
print(f"Updated {count} files to use {new}")

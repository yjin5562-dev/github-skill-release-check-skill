#!/usr/bin/env python3
import pathlib
import re
import sys

root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
required = ["SKILL.md", "README.md", "references", "examples", ".gitignore"]
secret_patterns = [
    r"sk-[A-Za-z0-9_-]{20,}",
    r"Bearer\s+[A-Za-z0-9._-]{20,}",
    r"(API" + r"_KEY|SEC" + r"RET|TOK" + r"EN|PASS" + r"WORD)\s*[:=]\s*[^\\s]+",
    r"/" + r"Users/[^\\s]+",
]
blocked_ext = {".pdf", ".epub", ".mobi", ".db", ".sqlite", ".mp3", ".mp4", ".mov", ".wav", ".m4a"}

print(f"Checking {root}")
missing = [x for x in required if not (root / x).exists()]
if missing:
    print("Missing:", ", ".join(missing))

blocked = [p for p in root.rglob("*") if p.is_file() and p.suffix.lower() in blocked_ext]
if blocked:
    print("Blocked file types:")
    for p in blocked:
        print("-", p.relative_to(root))

hits = []
for path in root.rglob("*"):
    if path.is_dir() or any(part in {".git", "node_modules", "__pycache__"} for part in path.parts):
        continue
    try:
        text = path.read_text(errors="ignore")
    except OSError:
        continue
    for i, line in enumerate(text.splitlines(), 1):
        if any(re.search(pat, line, re.I) for pat in secret_patterns):
            hits.append(f"{path.relative_to(root)}:{i}: {line[:120]}")
if hits:
    print("Potential sensitive hits:")
    print("\n".join(hits))

if missing or blocked or hits:
    print("Decision: needs-review")
    sys.exit(1)
print("Decision: public-safe structure check passed")

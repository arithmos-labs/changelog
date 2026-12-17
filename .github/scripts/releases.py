"""Publish one GitHub release per date in CHANGELOG.md, so the releases Atom feed carries every entry.
Existing releases are updated when their section changes; nothing is deleted."""
import json, os, re, subprocess, sys

text = open("CHANGELOG.md", encoding="utf-8").read()
parts = re.split(r"^## (\d{4}-\d{2}-\d{2})\s*$", text, flags=re.M)
sections = {parts[i]: parts[i + 1].strip() for i in range(1, len(parts), 2)}
if not sections:
    sys.exit("No dated sections found in CHANGELOG.md")
newest = max(sections)
sha = os.environ["GITHUB_SHA"]

existing = json.loads(subprocess.run(["gh", "release", "list", "--limit", "1000", "--json", "tagName"],
                                     check=True, capture_output=True, text=True).stdout or "[]")
have = {r["tagName"] for r in existing}

for date in sorted(sections):
    notes = sections[date] + "\n\nFull history: [CHANGELOG.md](https://github.com/arithmos-labs/changelog/blob/main/CHANGELOG.md)"
    with open("notes.md", "w", encoding="utf-8") as fh:
        fh.write(notes)
    latest = "--latest" if date == newest else "--latest=false"
    if date in have:
        subprocess.run(["gh", "release", "edit", date, "--title", date, "--notes-file", "notes.md", latest], check=True)
        print("updated", date)
    else:
        subprocess.run(["gh", "release", "create", date, "--target", sha, "--title", date, "--notes-file", "notes.md", latest], check=True)
        print("created", date)
os.remove("notes.md")

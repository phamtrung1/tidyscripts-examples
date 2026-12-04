"""Prints a folder summary and saves before/after listings for the video."""
import json, sys
from collections import Counter
from pathlib import Path

root = Path("Downloads")
files = [p for p in root.rglob("*") if p.is_file()]
top = [p.name for p in sorted(root.iterdir())]
print(f"{len(files)} files, {sum(1 for p in root.iterdir() if p.is_file())} loose at the top level")
for cat, n in Counter(p.relative_to(root).parts[0] if len(p.relative_to(root).parts) > 1 else "(loose)" for p in files).most_common():
    print(f"  {cat:<14}{n:>3}")
state = json.load(open("tree.json")) if Path("tree.json").exists() else {}
key = sys.argv[1] if len(sys.argv) > 1 else "before"
if key == "after":
    lines = []
    for d in sorted(p for p in root.iterdir() if p.is_dir()):
        lines.append(f"{d.name}/")
        for m in sorted(x for x in d.iterdir() if x.is_dir())[:2]:
            n = sum(1 for _ in m.iterdir())
            lines.append(f"  {m.name}/  ({n} file{'s' if n != 1 else ''})")
    state[key] = lines
else:
    state[key] = top
json.dump(state, open("tree.json", "w"), indent=1)

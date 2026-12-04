import csv
import re
import sys
from datetime import datetime
from pathlib import Path

FORMATS = [(r"\d{4}-\d{1,2}-\d{1,2}", "%Y-%m-%d"), (r"\d{4}\.\d{1,2}\.\d{1,2}", "%Y.%m.%d"),
           (r"\d{1,2}-\d{1,2}-\d{4}", "%m-%d-%Y"), (r"\d{1,2} [A-Z][a-z]{2} \d{4}", "%d %b %Y")]

def new_name(path):
    stem = path.stem
    date = ""
    for pattern, fmt in FORMATS:
        m = re.search(pattern, stem)
        if m:
            date = datetime.strptime(m.group(), fmt).strftime("%Y-%m-%d")
            stem = stem.replace(m.group(), "")
            break
    stem = re.sub(r"\(\d+\)|\bfinal\b", "", stem, flags=re.I)
    stem = re.sub(r"\d+", lambda m: m.group().zfill(2), stem)
    words = re.findall(r"[a-z0-9]+", stem.lower())
    return "_".join(filter(None, [date, "-".join(words)])) + path.suffix.lower()

folder = Path(sys.argv[1])
plan, taken = [], {p.name.lower() for p in folder.iterdir()}
for path in sorted(folder.iterdir()):
    target = new_name(path)
    if target == path.name:
        continue
    if target.lower() in taken and target.lower() != path.name.lower():
        print(f"SKIP  {path.name:<32} -> {target} already exists")
        continue
    taken.add(target.lower())
    plan.append((path.name, target))
    print(f"      {path.name:<32} -> {target}")

if "--apply" in sys.argv:
    with open("rename_log.csv", "w", newline="") as f:
        csv.writer(f).writerows([["folder", "old", "new"]] + [[folder, o, n] for o, n in plan])
    for old, new in plan:
        (folder / old).rename(folder / new)
    print(f"Renamed {len(plan)} files. Undo log: rename_log.csv")
else:
    print(f"DRY RUN: {len(plan)} files would be renamed. Add --apply to do it.")

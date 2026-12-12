"""Prints a folder summary and saves listings/numbers for the video visuals."""
import csv
import json
import sys
from collections import Counter
from pathlib import Path

root = Path("Photos")
mode = sys.argv[1] if len(sys.argv) > 1 else "before"
files = [p for p in root.rglob("*") if p.is_file()]
loose = [p for p in root.iterdir() if p.is_file()]
print(f"{len(files)} photos, {len(loose)} loose at the top level")

state = json.load(open("tree.json")) if Path("tree.json").exists() else {}
if mode == "before":
    state["before"] = [p.name for p in sorted(root.iterdir())]
elif mode == "after":
    months = Counter(p.parent.name for p in files
                     if p.parent.parent.name.isdigit())
    for name, n in sorted(months.items()):
        print(f"  {name:<10}{n:>3}")
    nodate = sum(1 for p in files if p.parent.name == "No date")
    print(f"  {'No date':<10}{nodate:>3}")
    lines = []
    for year in sorted(d for d in root.iterdir() if d.is_dir()):
        lines.append(f"{year.name}/")
        for m in sorted(x for x in year.iterdir() if x.is_dir()):
            n = sum(1 for _ in m.iterdir())
            lines.append(f"  {m.name}/  ({n} photos)")
    state["after"] = lines
    bars = [{"label": k, "value": v} for k, v in sorted(months.items())]
    json.dump(bars, open("bars_month.json", "w"))
    with open("month_preview.csv", "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["Folder", "Photos"])
        w.writerows(sorted(months.items()))
json.dump(state, open("tree.json", "w"), indent=1)

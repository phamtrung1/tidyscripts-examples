"""Show what is left in the workspace and export numbers for the visuals."""
import csv
import json
from collections import Counter
from pathlib import Path

root = Path("workspace")
left = Counter()
for p in root.rglob("*"):
    if p.is_file() and not p.is_symlink():
        left[p.parent.relative_to(root).as_posix()] += 1
print("Files left by folder:")
for folder, n in sorted(left.items()):
    print(f"  {folder:<10} {n}")

for name in ("logs/audit-2023.log", "temp/customer_list.xlsx",
             "temp/notes.docx", "logs/app/app.log"):
    print(f"  kept: {name:<26} exists={(root / name).exists()}")
print(f"  symlink latest.log still there: "
      f"{(root / 'logs' / 'latest.log').is_symlink()}")

bars = Counter()
with open("deleted_log.csv", newline="") as fh:
    for row in csv.DictReader(fh):
        parts = Path(row["path"]).parts
        label = "/".join(parts[:-1]) if len(parts) > 1 else parts[0]
        bars[label] += int(row["size_kb"])
json.dump([{"label": k, "value": round(v / 1024, 1)}
           for k, v in sorted(bars.items())], open("bars_freed.json", "w"))
print("Freed MB by folder:",
      {k: round(v / 1024, 1) for k, v in sorted(bars.items())})

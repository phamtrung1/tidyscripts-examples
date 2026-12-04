import csv
from pathlib import Path

rows = list(csv.DictReader(open("rename_log.csv")))
for r in reversed(rows):
    Path(r["folder"], r["new"]).rename(Path(r["folder"], r["old"]))
print(f"Restored {len(rows)} original names")
print(sorted(p.name for p in Path("inbox").iterdir())[:4], "...")

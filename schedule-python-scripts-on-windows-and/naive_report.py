"""The 'works on my machine' version: relative paths, print only."""
import csv
from pathlib import Path

rows, total = 0, 0.0
for f in sorted(Path("inbox").glob("*.csv")):
    with open(f, newline="") as fh:
        for r in csv.DictReader(fh):
            total += int(r["qty"]) * float(r["unit_price"])
            rows += 1
Path("summary.txt").write_text(f"{rows} orders, revenue {total:.2f}\n")
print(f"{rows} orders, revenue {total:.2f}")

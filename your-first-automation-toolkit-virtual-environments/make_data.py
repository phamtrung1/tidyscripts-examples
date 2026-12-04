"""Creates four synthetic weekly sales exports (fixed seed) in input/."""
import csv
import random
from datetime import date, timedelta
from pathlib import Path

rng = random.Random(30)
INPUT = Path("weekly-sales/input")
REGIONS = ["North", "South", "East", "West"]
START = date(2025, 9, 1)
ROWS = {1: 24, 2: 21, 3: 26, 4: 19}  # rows per weekly file

INPUT.mkdir(parents=True, exist_ok=True)
total = 0
for week, count in ROWS.items():
    header = ["date", "region", "amount"]
    if week == 4:
        header[2] = "amount ($)"  # someone renamed a column
    rows = []
    for _ in range(count):
        day = START + timedelta(days=7 * (week - 1) + rng.randint(0, 4))
        amount = f"{rng.uniform(40, 900):.2f}"
        rows.append([day.isoformat(), rng.choice(REGIONS), amount])
    if week == 3:
        rows[4][2] = rows[11][2] = "n/a"  # two unusable values
    path = INPUT / f"sales_week_{week:02}.csv"
    with path.open("w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(header)
        writer.writerows(rows)
    total += len(rows)
    print(f"{path.name}: {len(rows)} rows")
print(f"Wrote {len(ROWS)} files with {total} rows into {INPUT}/")

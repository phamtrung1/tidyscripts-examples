"""Generate 12 deliberately messy monthly sales exports (synthetic data, fixed seed)."""
import csv, random
from pathlib import Path

random.seed(42)
out = Path("data"); out.mkdir(exist_ok=True)
regions = ["North", "South", "East", "West"]
products = ["Desk Lamp", "Office Chair", "Monitor Arm", "Keyboard", "Webcam"]
price = {"Desk Lamp": 39.0, "Office Chair": 189.0, "Monitor Arm": 74.5, "Keyboard": 59.0, "Webcam": 89.0}
rows_total = 0
for m in range(1, 13):
    # each month's export came from a different person, so headers drift
    header = random.choice([
        ["Date", "Region", "Product", "Qty", "Amount"],
        ["date", "region ", "product", "quantity", "amount"],
        ["Order Date", "REGION", "Product Name", "Qty", "Total ($)"],
    ])
    rows = []
    for _ in range(random.randint(80, 140)):
        p = random.choice(products); q = random.randint(1, 6)
        day = random.randint(1, 28)
        date = random.choice([f"2025-{m:02d}-{day:02d}", f"{m:02d}/{day:02d}/2025"])
        amt = q * price[p]
        amount = random.choice([f"{amt:.2f}", f"${amt:,.2f}"])
        region = random.choice(regions)
        rows.append([date, random.choice([region, region.lower(), f" {region} "]), p, q, amount])
    rows += random.sample(rows, 3)          # accidental duplicate rows
    rows.insert(random.randint(0, len(rows)), ["", "", "", "", ""])  # a blank line
    with open(out / f"sales_2025_{m:02d}.csv", "w", newline="") as f:
        w = csv.writer(f); w.writerow(header); w.writerows(rows)
    rows_total += len(rows)
print(f"Wrote 12 files to data/ with {rows_total} rows in total")

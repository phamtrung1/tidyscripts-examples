"""Creates five regional order exports for one day (fixed seed)."""
import csv
import random
from pathlib import Path

random.seed(11)
PRODUCTS = {"Desk lamp": 39.0, "Monitor arm": 89.0, "Office chair": 249.0,
            "Webcam": 59.0, "USB-C dock": 129.0}
REGIONS = ["North", "South", "East", "West", "Central"]

inbox = Path(__file__).resolve().parent / "inbox"
inbox.mkdir(exist_ok=True)
total = 0
for region in REGIONS:
    n = random.randint(30, 60)
    path = inbox / f"orders_{region.lower()}_2026-11-23.csv"
    with open(path, "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["order_id", "region", "product", "qty", "unit_price"])
        for i in range(n):
            product = random.choice(list(PRODUCTS))
            w.writerow([f"{region[0]}{i + 1:04d}", region, product,
                        random.randint(1, 4), PRODUCTS[product]])
    total += n
    print(f"  {path.name:<34}{n:>3} orders")
print(f"{total} orders in {len(REGIONS)} files -> inbox/")

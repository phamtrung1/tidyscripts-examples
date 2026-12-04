import csv
import random
from datetime import date, timedelta

random.seed(21)
regions = {"North": ["Avery", "Blake"], "South": ["Casey", "Drew"], "East": ["Ellis", "Finley"], "West": ["Gray", "Harper"]}
products = {"Desk lamp": 39.0, "Office chair": 189.0, "Monitor arm": 79.0, "Standing desk": 449.0, "Cable kit": 19.0}
weights = {"North": 1.0, "South": 0.8, "East": 1.3, "West": 0.6}
rows = []
day = date(2026, 1, 1)
while day <= date(2026, 9, 30):
    for region, reps in regions.items():
        for _ in range(random.choices([0, 1, 2], [0.35, 0.45, 0.2])[0]):
            if random.random() > weights[region] / 1.3:
                continue
            product = random.choice(list(products))
            units = random.randint(1, 12 if products[product] < 100 else 4)
            rows.append([day.isoformat(), region, random.choice(reps), product, units, products[product]])
    day += timedelta(days=1)
with open("sales.csv", "w", newline="") as f:
    csv.writer(f).writerows([["Date", "Region", "Rep", "Product", "Units", "Unit price"]] + rows)
print(f"Wrote sales.csv: {len(rows)} orders, Jan-Sep 2026, {len(regions)} regions, {len(products)} products")

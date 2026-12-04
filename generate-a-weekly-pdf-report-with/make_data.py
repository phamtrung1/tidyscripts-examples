"""Creates synthetic order data (fixed seed): 8 full weeks + Mon-Wed."""
import random
from datetime import date, timedelta
from pathlib import Path

import pandas as pd

rng = random.Random(42)
REGIONS = {"North": 1.0, "South": 0.8, "East": 1.2, "West": 0.9}
START = date(2025, 9, 29)            # a Monday
DAYS = 8 * 7 + 3                     # ends on a Wednesday, on purpose

rows = []
for i in range(DAYS):
    day = START + timedelta(days=i)
    growth = 1 + 0.03 * (i // 7)     # business grows a little each week
    busy = 2 if day.weekday() >= 5 else 6
    for region, weight in REGIONS.items():
        for _ in range(rng.randint(busy - 1, busy + 2)):
            status = rng.choices(["shipped", "pending", "cancelled"],
                                 weights=[85, 10, 5])[0]
            amount = rng.uniform(60, 700) * weight * growth
            rows.append({"order_id": 10001 + len(rows), "date": day,
                         "region": region, "amount": round(amount, 2),
                         "status": status})

Path("data").mkdir(exist_ok=True)
df = pd.DataFrame(rows)
df.to_excel("data/orders.xlsx", index=False)
print(f"Wrote data/orders.xlsx: {len(df):,} orders")
print(f"Dates: {df['date'].min()} to {df['date'].max()} "
      f"({df['date'].max():%A})")
print("Statuses:", df["status"].value_counts().to_dict())

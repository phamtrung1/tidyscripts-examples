"""Create synthetic multi-currency sales and a monthly rates table."""
import random

import pandas as pd

random.seed(78)
MONTHS = pd.period_range("2026-01", "2026-06", freq="M")
# USD value of 1 unit of each currency (starting point, then a small drift)
BASE = {"EUR": 1.08, "GBP": 1.27, "CAD": 0.74, "AUD": 0.66, "JPY": 0.0067}

rows = []
for cur, base in BASE.items():
    rate = base
    for m in MONTHS:
        rate *= 1 + random.uniform(-0.03, 0.03)
        rows.append({"month": str(m), "currency": cur,
                     "usd_per_unit": round(rate, 6)})
for m in MONTHS:
    rows.append({"month": str(m), "currency": "USD", "usd_per_unit": 1.0})
pd.DataFrame(rows).to_csv("rates.csv", index=False)

REGIONS = {"USD": "US", "EUR": "EU", "GBP": "UK", "CAD": "Canada",
           "AUD": "Australia", "JPY": "Japan", "CHF": "EU"}
WEIGHTS = [30, 25, 15, 12, 10, 6, 2]
sales = []
for i in range(1, 421):
    cur = random.choices(list(REGIONS), weights=WEIGHTS)[0]
    day = pd.Timestamp("2026-01-01") + pd.Timedelta(days=random.randrange(181))
    usd = random.uniform(80, 2400)
    local = usd / (BASE.get(cur, 1.1))
    amount = round(local) if cur == "JPY" else round(local, 2)
    messy = random.choice([cur, cur, cur, cur.lower(), f" {cur} "])
    sales.append({"order_id": f"SO-{1000 + i}", "date": day.date().isoformat(),
                  "region": REGIONS[cur], "currency": messy, "amount": amount})
pd.DataFrame(sales).to_csv("sales.csv", index=False)
print(f"sales.csv: {len(sales)} orders, 7 currency codes")
print(f"rates.csv: {len(rows)} rows ({len(MONTHS)} months x 6 currencies)")

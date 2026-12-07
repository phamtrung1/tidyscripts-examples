"""Creates synthetic Q3 deals and quotas (fixed seed, no real people)."""
import csv
import os
import random
from datetime import date, timedelta

random.seed(43)
os.makedirs("data", exist_ok=True)

REPS = [
    ("Avery Stone", "East"), ("Blake Rivera", "East"),
    ("Casey Nguyen", "East"), ("Drew Patel", "West"),
    ("Emery Brooks", "West"), ("Finley Cruz", "West"),
    ("Gray Okafor", "North"), ("Harper Lin", "North"),
    ("Indy Moreau", "North"), ("Jules Weber", "South"),
    ("Kai Santos", "South"), ("Lane Murphy", "South"),
]
QUOTAS = [120000, 150000, 180000, 200000]
# how strongly each rep performs against quota (1.0 = exactly on quota)
PERF = [0.62, 0.95, 1.12, 1.30, 0.88, 1.55, 1.05, 1.80, 0.74, 1.22, 2.10, 1.01]

start = date(2025, 7, 1)
deals, quotas, n = [], [], 0
for (rep, region), perf in zip(REPS, PERF):
    quota = random.choice(QUOTAS)
    quotas.append([rep, region, quota])
    target = quota * perf
    total = 0.0
    while total < target:
        amount = round(random.uniform(4000, 22000), 2)
        n += 1
        day = start + timedelta(days=random.randint(0, 91))
        deals.append([f"D{n:04d}", rep, region, day.isoformat(), amount])
        total += amount
    if random.random() < 0.6:  # a refund booked in the same quarter
        n += 1
        day = start + timedelta(days=random.randint(60, 91))
        deals.append([f"D{n:04d}", rep, region, day.isoformat(),
                      -round(random.uniform(3000, 9000), 2)])

deals.sort(key=lambda r: (r[3], r[0]))
with open("data/deals.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["deal_id", "rep", "region", "close_date", "amount"])
    w.writerows(deals)
with open("data/quotas.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["rep", "region", "quota"])
    w.writerows(quotas)

refunds = sum(1 for d in deals if d[4] < 0)
print(f"Wrote data/deals.csv: {len(deals)} rows ({refunds} refunds)")
print(f"Wrote data/quotas.csv: {len(quotas)} reps")

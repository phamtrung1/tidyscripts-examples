"""A plain, unformatted sales-by-rep export (synthetic, fixed seed)."""
import random
import pandas as pd

random.seed(1)
reps = ["Ana Lopez", "Ben Okafor", "Chen Wei", "Dee Murphy", "Eli Novak", "Fatima Khan",
        "Gus Petersen", "Hana Sato", "Ivan Rossi", "Jo Mbeki"]
rows = []
for r in reps:
    last = random.uniform(40_000, 160_000)
    this = last * random.uniform(0.75, 1.35)
    rows.append({"Sales rep": r, "Region": random.choice(["North", "South", "East", "West"]),
                 "Q3 revenue": round(last, 4), "Q4 revenue": round(this, 4),
                 "Growth": round(this / last - 1, 6), "Deals": random.randint(8, 60)})
pd.DataFrame(rows).to_excel("sales_q4_raw.xlsx", index=False)
print(f"Wrote sales_q4_raw.xlsx: {len(rows)} reps, 6 columns, no formatting")

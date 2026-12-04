"""Create a synthetic order sheet (fixed seed) with planted data errors."""
import random

import pandas as pd

random.seed(42)

COUNTRIES = ["US", "UK", "CA", "AU"]
STATUSES = ["new", "paid", "shipped"]
N = 150

rows = []
for i in range(N):
    rows.append({
        "order_id": f"ORD-{1000 + i}",
        "customer_email": f"user{i}@example.com",
        "order_date": f"2025-{random.randint(1, 12):02d}-"
                      f"{random.randint(1, 28):02d}",
        "qty": random.randint(1, 20),
        "unit_price": round(random.uniform(5, 120), 2),
        "country": random.choice(COUNTRIES),
        "status": random.choice(STATUSES),
    })

# Plant mistakes in distinct rows so the counts are easy to check.
bad = random.sample(range(N), 24)
for i in bad[0:4]:
    rows[i]["customer_email"] = None            # missing required
for i in bad[4:7]:
    rows[i]["order_id"] = ""                    # blank required
for i in bad[7:11]:
    rows[i]["qty"] = random.choice(["ten", "2.5", "-3", "0"])
for i in bad[11:14]:
    rows[i]["unit_price"] = random.choice(["$19.99", "n/a", "12,50"])
for i in bad[14:17]:
    rows[i]["order_date"] = random.choice(["31/02/2025", "yesterday",
                                           "2025-13-01"])
for i in bad[17:20]:
    rows[i]["status"] = random.choice(["Shipped ", "done", "PAID"])
for i in bad[20:22]:
    rows[i]["country"] = random.choice(["USA", "Canada"])
for i in bad[22:23]:
    rows[i]["customer_email"] = "not-an-email"
# one duplicated order id
rows[bad[23]]["order_id"] = rows[0]["order_id"] if bad[23] != 0 else "ORD-1001"

pd.DataFrame(rows).to_excel("orders.xlsx", index=False)
print(f"Wrote orders.xlsx with {len(rows)} data rows, 7 columns")

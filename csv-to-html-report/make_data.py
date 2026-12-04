"""One week of support tickets (synthetic, fixed seed)."""
import random
from datetime import datetime, timedelta
import pandas as pd

random.seed(4)
cats = {"Billing": 10, "Login": 4, "Shipping": 30, "Bug report": 40, "Other": 8}
rows = []
start = datetime(2026, 11, 16, 8, 0)
for i in range(420):
    cat = random.choices(list(cats), weights=[25, 20, 30, 15, 10])[0]
    created = start + timedelta(minutes=random.randint(0, 7 * 24 * 60 - 1))
    hours = random.expovariate(1 / cats[cat])
    resolved = created + timedelta(hours=hours) if random.random() > 0.06 else None
    rows.append({"TicketID": f"T-{9000 + i}", "Category": cat, "Created": created,
                 "Resolved": resolved, "Agent": random.choice(["Ana", "Ben", "Chen", "Dee"])})
pd.DataFrame(rows).to_csv("tickets_week47.csv", index=False)
print(f"Wrote tickets_week47.csv with {len(rows)} tickets")

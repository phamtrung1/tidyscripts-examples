"""Create a synthetic budget file and a synthetic ledger export (seed 75)."""
import random
from pathlib import Path

import pandas as pd

random.seed(75)
MONTHS = [f"2025-{m:02d}" for m in range(1, 7)]
PLAN = {  # monthly budget per department and category
    "Marketing": {"Advertising": 9000, "Events": 4000,
                  "Software": 1500, "Travel": 2000},
    "Sales": {"Commissions": 12000, "Travel": 6000,
              "Software": 2500, "Training": 1500},
    "Operations": {"Freight": 15000, "Supplies": 5000,
                   "Maintenance": 3500, "Software": 1200},
    "IT": {"Cloud": 8000, "Software": 4500,
           "Hardware": 3000, "Support": 2500},
    "HR": {"Recruiting": 5000, "Training": 2500,
           "Benefits": 7000, "Software": 900},
}
# planted overruns so the report has something real to find
EXTRA = {("Marketing", "Events"): 1.6, ("IT", "Cloud"): 1.3,
         ("Operations", "Freight"): 1.12, ("Sales", "Training"): 0.4}


def split(total, parts):
    w = [random.random() + 0.3 for _ in range(parts)]
    cuts = [round(total * x / sum(w), 2) for x in w[:-1]]
    return cuts + [round(total - sum(cuts), 2)]


budget, ledger = [], []
for month in MONTHS:
    for dept, cats in PLAN.items():
        for cat, plan in cats.items():
            budget.append((month, dept, cat, plan))
            factor = random.gauss(1.0, 0.05)
            factor *= EXTRA.get((dept, cat), 1.0)
            for amt in split(plan * factor, random.randint(3, 7)):
                day = random.randint(1, 28)
                ledger.append((f"{month}-{day:02d}", dept, cat, amt))
# spend nobody budgeted for
for month in MONTHS[2:]:
    ledger.append((f"{month}-15", "Operations", "Consulting",
                   round(random.uniform(2500, 3500), 2)))

Path("data").mkdir(exist_ok=True)
cols = ["month", "department", "category", "budget"]
pd.DataFrame(budget, columns=cols).to_csv("data/budget.csv", index=False)
cols = ["date", "department", "category", "amount"]
pd.DataFrame(ledger, columns=cols).to_csv("data/actuals.csv", index=False)
print(f"data/budget.csv  : {len(budget)} rows")
print(f"data/actuals.csv : {len(ledger)} rows")
print(f"Budget total     : ${sum(b[3] for b in budget):,.2f}")
print(f"Ledger total     : ${sum(x[3] for x in ledger):,.2f}")

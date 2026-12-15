"""Create a messy task tracker (typed by hand, no dropdowns), fixed seed."""
import random
from collections import Counter

import pandas as pd

random.seed(58)
STATUS = {
    "Not started": ["Not started", "not started", "Not Started"],
    "In progress": ["In progress", "in progress", "In-progress", "WIP"],
    "Blocked": ["Blocked", "blocked "],
    "Done": ["Done", "done", "Done ", "Complete"],
}
PRIORITY = ["High", "Medium", "Low", "Medium", "Low", "high", "Med"]
OWNERS = ["Ana", "Ben", "Chloe", "Dev", "Ana", "Ben", "Chloe", "ben"]
TASKS = ["Update pricing page", "Reconcile invoices", "Send onboarding pack",
         "Review vendor contract", "Refresh KPI deck", "Archive old files"]

rows = []
for i in range(1, 41):
    status = random.choice(list(STATUS))
    rows.append({
        "ID": f"T-{i:03d}",
        "Task": random.choice(TASKS),
        "Status": random.choice(STATUS[status]),
        "Priority": random.choice(PRIORITY),
        "Owner": random.choice(OWNERS),
        "Due": pd.Timestamp("2026-01-05")
        + pd.Timedelta(days=random.randint(0, 330)),
        "Hours": random.choice([1, 2, 4, 8, 12, 60]),
    })

df = pd.DataFrame(rows)
df.to_excel("requests.xlsx", sheet_name="Tracker", index=False)
spellings = Counter(df["Status"])
print(f"Wrote requests.xlsx: {len(df)} rows, {len(df.columns)} columns")
print(f"Distinct Status spellings typed by hand: {len(spellings)}")
print("Priority values:", ", ".join(sorted(df["Priority"].unique())))

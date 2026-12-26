"""Creates a synthetic monthly payroll spreadsheet (fixed seed)."""
import random
from datetime import date, timedelta
from pathlib import Path

import pandas as pd

rng = random.Random(42)
FIRST = ["Alex", "Priya", "Liam", "Grace", "Noah", "Chloe", "Omar", "Ruby",
         "Ethan", "Mia", "Jack", "Zara", "Lucas", "Isla", "Daniel", "Ava",
         "Ryan", "Hannah", "Leo", "Sophie", "Kai", "Ella", "Ben", "Nina"]
LAST = ["Patel", "Nguyen", "Brown", "Wilson", "Clarke", "Singh", "Murphy",
        "Evans", "Hughes", "Walker", "Lee", "Martin", "Kelly", "Wright"]
DEPTS = ["Sales", "Operations", "Finance", "Warehouse", "Customer Care"]

rows = []
for i in range(24):
    basic = round(rng.uniform(2400, 7200), 2)
    overtime = round(rng.uniform(50, 600), 2) if rng.random() < 0.35 else 0
    bonus = rng.choice([0, 0, 0, 0, 250, 500])
    gross = basic + overtime + bonus
    born = date(1965, 1, 1) + timedelta(days=rng.randint(0, 13500))
    rows.append({
        "emp_id": f"E{1001 + i}",
        "name": f"{FIRST[i]} {rng.choice(LAST)}",
        "department": rng.choice(DEPTS),
        "date_of_birth": born,
        "basic": basic, "overtime": overtime, "bonus": bonus,
        "tax": round(gross * rng.uniform(0.17, 0.24), 2),
        "pension": round(basic * 0.05, 2),
        "other": rng.choice([0, 0, 0, 25, 40]),
    })

# Planted problems a real payroll export can contain:
rows[4]["name"] = rows[16]["name"] = "Sam Taylor"   # two people, same name
rows[12]["tax"] = None                              # blank cell
rows[18]["pension"] = rows[18]["pension"] * 100     # typo: 215.40 -> 21540

df = pd.DataFrame(rows)
Path("data").mkdir(exist_ok=True)
df.to_excel("data/payroll_2026_12.xlsx", sheet_name="Payroll", index=False)
print(f"Wrote data/payroll_2026_12.xlsx: {len(df)} employees, "
      f"{df['department'].nunique()} departments")
print(df[["emp_id", "name", "department", "basic", "tax"]]
      .head(5).to_string(index=False))

"""Creates a synthetic Q3 expense sheet with planted errors (fixed seed)."""
import random
from collections import Counter
from datetime import date, timedelta

import pandas as pd

random.seed(32)
CATS = {  # category: (rows, typical unit price, spread, vendors)
    "Travel": (120, 180, 40, ["SkyHop Air", "MetroRail", "CityCab"]),
    "Office supplies": (110, 24, 6, ["PaperCo", "DeskMart"]),
    "Catering": (90, 65, 15, ["Fork & Co", "LunchBox"]),
    "Software": (60, 49, 10, ["CloudSuite", "SecureNet"]),
    "Equipment": (16, 320, 50, ["TechDepot"]),
}
rows = []
for cat, (n, mu, sd, vendors) in CATS.items():
    for _ in range(n):
        qty = random.randint(1, 6)
        price = round(max(5, random.gauss(mu, sd)), 2)
        day = date(2025, 7, 1) + timedelta(days=random.randint(0, 91))
        rows.append({"Date": day, "Vendor": random.choice(vendors),
                     "Category": cat, "Qty": qty, "Unit Price": price,
                     "Total": round(qty * price, 2)})

df = pd.DataFrame(rows).sort_values("Date", kind="stable", ignore_index=True)
df.insert(0, "Invoice", [f"INV-{10001 + i}" for i in df.index])
df = df.astype({"Unit Price": object, "Vendor": object, "Date": object})
used, planted = set(), Counter()


def take(cat=None, min_total=0):
    pool = [i for i in df.index if i not in used
            and cat in (None, df.at[i, "Category"])
            and df.at[i, "Total"] >= min_total]
    i = random.choice(pool)
    used.add(i)
    return i


for cat in ("Equipment",) * 3 + ("Travel",) * 2:
    i = take(cat)  # typed one zero too many; total recomputed, so it adds up
    df.at[i, "Unit Price"] = round(df.at[i, "Unit Price"] * 10, 2)
    df.at[i, "Total"] = round(df.at[i, "Qty"] * df.at[i, "Unit Price"], 2)
    planted["extra zero in unit price"] += 1
i = take("Software")
df.loc[i, ["Qty", "Unit Price", "Total"]] = [1, 4800.0, 4800.0]
planted["genuine annual licence (NOT an error)"] += 1
for _ in range(4):
    i = take(min_total=100)
    s = f"{df.at[i, 'Total']:.2f}"
    if s[0] == s[1]:
        s = s[0] + str((int(s[1]) + 1) % 10) + s[2:]
    df.at[i, "Total"] = float(s[1] + s[0] + s[2:])  # swapped two digits
    planted["total typed with swapped digits"] += 1
for _ in range(2):
    i = take()
    df.at[i, "Qty"] = -df.at[i, "Qty"]
    df.at[i, "Total"] = round(df.at[i, "Qty"] * df.at[i, "Unit Price"], 2)
    planted["negative quantity"] += 1
for wrong in (date(2024, 8, 14), date(2025, 10, 3)):
    df.at[take(), "Date"] = wrong
    planted["date outside Q3"] += 1
for _ in range(3):
    i = take()
    df.at[i, "Unit Price"] = f"{df.at[i, 'Unit Price']:.2f}"
    planted["number stored as text"] += 1
for _ in range(2):
    df.at[take(), "Vendor"] = None
    planted["missing vendor"] += 1
dupes = [take() for _ in range(3)]
planted["invoice entered twice"] += 3
df = pd.concat([df, df.loc[dupes]]).sort_index(kind="stable")

df.to_excel("expenses_q3.xlsx", sheet_name="Expenses", index=False)
print(f"Wrote expenses_q3.xlsx: {len(df)} rows "
      f"({len(df) - len(dupes)} invoices + {len(dupes)} repeated)")
print("Planted problems:")
for what, n in planted.items():
    print(f"  {n}  {what}")

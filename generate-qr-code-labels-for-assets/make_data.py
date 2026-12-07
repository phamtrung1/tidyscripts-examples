"""Create a synthetic asset register (fixed seed) as assets.xlsx."""
import random
import pandas as pd

random.seed(49)

ITEMS = {
    "Laptop": ["Dell Latitude 5440", "Lenovo T14", "HP EliteBook 840"],
    "Monitor": ["Dell P2723D", "LG 27UL500"],
    "Chair": ["Ergo Mesh Chair", "Task Chair 200"],
    "Tool": ["Cordless Drill", "Pallet Jack", "Label Printer"],
    "Scanner": ["Zebra DS2208", "Honeywell 1470g"],
}
LOCATIONS = ["HQ Floor 1", "HQ Floor 2", "Warehouse A", "Warehouse B"]
OWNERS = ["Facilities", "IT", "Operations", "Finance"]

rows = []
for n in range(1, 71):
    cat = random.choice(list(ITEMS))
    rows.append({
        "Asset ID": f"AST-{n:04d}",
        "Description": random.choice(ITEMS[cat]),
        "Category": cat,
        "Location": random.choice(LOCATIONS),
        "Owner": random.choice(OWNERS),
    })

# Real registers are messy: copy a few rows, mistype some IDs, leave gaps.
for r in random.sample(rows, 3):
    rows.append(dict(r))
for r in random.sample(rows[:70], 4):
    r["Asset ID"] = random.choice([" ", ""]) + r["Asset ID"].lower() + " "
for _ in range(2):
    rows.append({"Asset ID": None, "Description": "(unlabelled item)",
                 "Category": "Tool", "Location": "Warehouse B",
                 "Owner": "Operations"})
random.shuffle(rows)

df = pd.DataFrame(rows)
df.to_excel("assets.xlsx", index=False)
print(f"Wrote assets.xlsx: {len(df)} rows, {len(df.columns)} columns")
ids = df["Asset ID"].astype("string")
norm = ids.str.strip().str.upper()
print(f"Blank IDs: {int(ids.isna().sum())}, "
      f"repeated IDs: {int(norm.dropna().duplicated().sum())}, "
      f"hand-typed IDs: {int((ids.dropna() != norm.dropna()).sum())}")
print(df.head(5).to_string(index=False))

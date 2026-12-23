import json

import pandas as pd
from openpyxl import load_workbook

SRC = "data/q3_sales_export.xlsx"
raw = pd.read_excel(SRC, header=3)
print(raw.head(8).to_string())
print("\nBlank cells per column:")
print(raw.isna().sum().to_string())

df = raw.copy()
df["Region"] = df["Region"].ffill()
df["Rep"] = df.groupby("Region")["Rep"].ffill()
print(f"\nAfter fill: {df['Region'].isna().sum()} blank regions, "
      f"{df['Rep'].isna().sum()} blank reps")

naive = raw.ffill()
print(f"Revenue blanks: raw {raw['Revenue'].isna().sum()}, "
      f"targeted fill {df['Revenue'].isna().sum()}, "
      f"naive ffill {naive['Revenue'].isna().sum()}")
print(f"Revenue total: targeted ${df['Revenue'].sum():,.2f}, "
      f"naive ${naive['Revenue'].sum():,.2f}")

before = raw.groupby("Region")["Revenue"].sum().sum()
print(f"Group by Region before fill sees ${before:,.2f} of "
      f"${df['Revenue'].sum():,.2f}")

ws = load_workbook(SRC).active
filled = {}
for rng in list(ws.merged_cells.ranges):
    top = ws.cell(rng.min_row, rng.min_col).value
    for r in range(rng.min_row, rng.max_row + 1):
        filled[(r, rng.min_col)] = top
ok = all(filled[(i + 5, 1)] == reg and filled[(i + 5, 2)] == rep
         for i, (reg, rep) in enumerate(zip(df["Region"], df["Rep"])))
print(f"openpyxl merged ranges: {len(ws.merged_cells.ranges)}, "
      f"same result as ffill: {ok}")

df.to_excel("q3_sales_flat.xlsx", index=False)
by_region = df.groupby("Region")["Revenue"].sum().round(2)
by_region = by_region.sort_values(ascending=False)
print("\nRevenue by region:")
print(by_region.to_string())
print("Saved q3_sales_flat.xlsx")

cols = ["Region", "Rep", "Product", "Units", "Revenue"]
raw[cols].head(8).to_csv("preview_before.csv", index=False,
                         float_format="%.2f")
df[cols].head(8).to_csv("preview_after.csv", index=False, float_format="%.2f")
json.dump([{"label": k, "value": round(float(v))}
           for k, v in by_region.items()], open("bars_region.json", "w"))

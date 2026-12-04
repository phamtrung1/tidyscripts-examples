"""Reads the workbook back and exports data for the video's chart/table."""
import json

import pandas as pd

wb = pd.read_excel("expenses_2026.xlsx", sheet_name=None)
for name, df in wb.items():
    print(f"{name}: {len(df)} rows x {len(df.columns)} columns")

by_month = wb["By month"]
top = by_month.head(8)
bars = [{"label": r["category"], "value": round(float(r["Total"]))}
        for _, r in top.iterrows()]
json.dump(bars, open("bars_category.json", "w"))
top.head(6).to_csv("month_preview.csv", index=False, float_format="%.0f")

tx = wb["Transactions"]
print("Groups in Transactions:",
      ", ".join(f"{g} {n}" for g, n in tx["group"].value_counts().items()))

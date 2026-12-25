"""Exports numbers from the workbook so the video's charts are real."""
import json

import pandas as pd

wb = pd.read_excel("tickets.xlsx", sheet_name=None)
plan = wb["By plan"]
json.dump([{"label": r["customer_plan"], "value": float(r["avg_hours"])}
           for _, r in plan.iterrows()], open("bars_plan.json", "w"))
cols = ["id", "created_at", "status", "priority", "customer_name",
        "customer_plan"]
wb["Tickets"][cols].head(6).to_csv("tickets_preview.csv", index=False)
print("Sheets in workbook:", ", ".join(wb))
for name, df in wb.items():
    print(f"  {name}: {len(df)} rows x {len(df.columns)} columns")

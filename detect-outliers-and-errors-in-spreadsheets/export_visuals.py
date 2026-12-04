"""Reads the review copy back and exports data for the video's visuals."""
import json

import pandas as pd
from openpyxl import load_workbook

review = pd.read_excel("expenses_q3_review.xlsx")
flagged = review[review["Issues"].notna()]
reasons = flagged["Issues"].str.split("; ").explode().value_counts()
json.dump([{"label": k, "value": int(v)} for k, v in reasons.items()],
          open("bars_issues.json", "w"))
cols = ["Invoice", "Category", "Qty", "Unit Price", "Total", "Issues"]
flagged[cols].to_csv("flagged_preview.csv", index=False)

ws = load_workbook("expenses_q3_review.xlsx")["Expenses"]
red = sum(1 for r in ws.iter_rows(min_row=2)
          if r[0].fill.fgColor.rgb == "00FFC7CE")
print(f"Review copy: {ws.max_row - 1} rows, {red} highlighted in red")
print(f"Columns: {', '.join(c.value for c in ws[1])}")
print(f"Filter: {ws.auto_filter.ref} · frozen at {ws.freeze_panes}")

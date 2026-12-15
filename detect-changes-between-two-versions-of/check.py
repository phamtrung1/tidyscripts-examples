"""Read changes.xlsx back to confirm it, and export numbers for charts."""
import json

import pandas as pd
from openpyxl import load_workbook

book = pd.read_excel("changes.xlsx", sheet_name=None)
for name, df in book.items():
    print(f"{name}: {len(df)} rows x {len(df.columns)} columns")

ws = load_workbook("changes.xlsx")["New version"]
n = sum(1 for row in ws.iter_rows(min_row=2) for c in row
        if c.fill.fgColor.rgb == "00FFF2CC")
print(f"Highlighted cells in 'New version': {n}")

changed = book["Changed cells"]
counts = changed.groupby("column").size().sort_values(ascending=False)
with open("bars_changes.json", "w") as f:
    json.dump([{"label": k, "value": int(v)} for k, v in counts.items()], f)
changed.head(6).to_csv("changes_preview.csv", index=False)

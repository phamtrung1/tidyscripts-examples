"""Read the workbook back and export numbers for the video visuals."""
import json
import pandas as pd

wb = pd.read_excel("ar_aging.xlsx", sheet_name=None)
aging = wb["Aging"]
buckets = ["Current", "1-30", "31-60", "61-90", "90+"]
bars = [{"label": b, "value": round(float(aging[b].sum()))} for b in buckets]
with open("bars_aging.json", "w") as f:
    json.dump(bars, f)
aging.head(5).to_csv("aging_preview.csv", index=False, float_format="%.0f")
print("Sheets in workbook:", ", ".join(wb))
for name, df in wb.items():
    print(f"  {name}: {len(df)} rows x {len(df.columns)} columns")

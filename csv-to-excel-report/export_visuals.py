"""Exports numbers from the generated workbook so the video's charts use the real results."""
import json
import pandas as pd

wb = pd.read_excel("sales_report_2025.xlsx", sheet_name=None)
prod = wb["By product"]
json.dump([{"label": r["product"], "value": round(float(r["amount"]))} for _, r in prod.iterrows()],
          open("bars_product.json", "w"))
reg = wb["By month & region"].head(6)
reg.to_csv("region_preview.csv", index=False, float_format="%.0f")
print("Sheets in workbook:", ", ".join(wb))
for name, df in wb.items():
    print(f"  {name}: {len(df)} rows x {len(df.columns)} columns")

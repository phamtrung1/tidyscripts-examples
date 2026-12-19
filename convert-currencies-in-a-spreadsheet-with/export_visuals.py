"""Export real numbers from the workbook for the video's chart and table."""
import json

import pandas as pd

wb = pd.read_excel("sales_usd.xlsx", sheet_name=None)
reg = wb["By region"]
data = [{"label": r["region"], "value": round(float(r["amount_usd"]))}
        for _, r in reg.iterrows()]
json.dump(data, open("bars_region.json", "w"))
orders = wb["Orders"].head(6)
orders["date"] = orders["date"].astype(str).str[:10]
orders.to_csv("orders_preview.csv", index=False)
for name, df in wb.items():
    print(f"  {name}: {len(df)} rows x {len(df.columns)} columns")

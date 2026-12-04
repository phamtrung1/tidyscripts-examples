"""Export real numbers from the workbook for the video's chart and table."""
import json
import pandas as pd

wb = pd.read_excel("orders.xlsx", sheet_name=None)
items = wb["Items"]
tot = items.groupby("country")["line_total"].sum().sort_values(ascending=False)
with open("bars_country.json", "w") as f:
    json.dump([{"label": k, "value": round(float(v))}
               for k, v in tot.items()], f)
cols = ["id", "created", "customer_name", "customer_address_city"]
wb["Orders"].head(6)[cols].to_csv("orders_preview.csv", index=False)
print("Sheets:", ", ".join(wb))
for name, df in wb.items():
    print(f"  {name}: {len(df)} rows x {len(df.columns)} columns")

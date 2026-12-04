import json
import pandas as pd
df = pd.read_excel("invoices.xlsx", sheet_name="Invoices")
v = df.groupby("vendor")["total"].agg(["count", "sum"]).sort_values("sum", ascending=False)
print(v.round(2).to_string())
print(f"\nTotal invoiced (clean rows): ${df['total'].sum():,.2f}")
json.dump([{"label": k, "value": round(s)} for k, s in v["sum"].items()], open("bars_vendor.json", "w"))

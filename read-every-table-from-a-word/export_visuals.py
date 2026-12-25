"""Exports numbers from the generated workbook for the video's visuals."""
import json
import pandas as pd

wb = pd.read_excel("tables.xlsx", sheet_name=None)
sales = next(df for n, df in wb.items() if "Sales" in n)
sales["Year"] = sales[["Q1", "Q2", "Q3", "Q4"]].sum(axis=1)
json.dump([{"label": r["Region"], "value": int(r["Year"])}
           for _, r in sales.iterrows()], open("bars_region.json", "w"))
sales.drop(columns="Year").to_csv("sales_preview.csv", index=False)
print("Sheets:", ", ".join(wb))
print("Yearly revenue by region:")
for _, r in sales.iterrows():
    print(f"  {r['Region']:<6} ${int(r['Year']):,}")

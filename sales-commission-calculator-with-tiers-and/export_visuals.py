"""Exports real results from the workbook for the video's chart and table."""
import json
import pandas as pd

wb = pd.read_excel("commission_q3.xlsx", sheet_name=None)
pay = wb["Payout"].sort_values("paid", ascending=False)
json.dump([{"label": r["rep"], "value": round(float(r["paid"]))}
           for _, r in pay.iterrows()], open("bars_paid.json", "w"))
pay["attainment"] = (pay["attainment"] * 100).round(0).astype(int).astype(str) + "%"
pay[["rep", "quota", "net_sales", "attainment", "raw", "paid"]].to_csv(
    "payout_preview.csv", index=False, float_format="%.0f")
print("Sheets in workbook:", ", ".join(wb))
for name, df in wb.items():
    print(f"  {name}: {len(df)} rows x {len(df.columns)} columns")

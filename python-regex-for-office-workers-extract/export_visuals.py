"""Export numbers from the extracted workbook for the video's charts."""
import json
import pandas as pd

df = pd.read_excel("extracted_invoices.xlsx")
df["month"] = pd.to_datetime(df["due"]).dt.strftime("%Y-%m")
top = df.groupby("month")["amount"].sum().nlargest(6).round()
json.dump([{"label": k, "value": int(v)} for k, v in top.items()],
          open("bars_month.json", "w"))
df.head(6).to_csv("invoice_preview.csv", index=False)
print("Workbook rows:", len(df), "columns:", ", ".join(df.columns[:4]))

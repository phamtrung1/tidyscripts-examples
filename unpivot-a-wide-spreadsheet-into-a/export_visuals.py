"""Exports real numbers from the tidy file for the video's charts."""
import json
import pandas as pd

tidy = pd.read_csv("tidy_sales.csv")
reg = tidy.groupby("Region")["Sales"].sum().sort_values(ascending=False)
json.dump([{"label": k, "value": round(float(v))} for k, v in reg.items()],
          open("bars_region.json", "w"))
tidy.head(8).to_csv("tidy_preview.csv", index=False, float_format="%.0f")
print(f"Rows in tidy_sales.csv: {len(tidy)}")
print("Missing Sales values:", int(tidy["Sales"].isna().sum()))

"""Exports the report's real numbers and charts for the video's visuals."""
import json

import pandas as pd

df = pd.read_excel("data/orders.xlsx", parse_dates=["date"])
df = df[df["status"] != "cancelled"]
df["week"] = df["date"].dt.to_period("W-SUN")
this_wk, last_wk = sorted(df["week"].unique())[-3:-1]   # skip partial week

by_region = df[df["week"] == this_wk].groupby("region")["amount"].sum()
json.dump([{"label": r, "value": round(float(v))}
           for r, v in by_region.sort_values(ascending=False).items()],
          open("bars_region.json", "w"))

table = df[df["week"].isin([this_wk, last_wk])].pivot_table(
    index="region", columns="week", values="amount", aggfunc="sum")
table.columns = ["Last week ($)", "This week ($)"]
table["Change (%)"] = (table.iloc[:, 1] / table.iloc[:, 0] - 1) * 100
table.round(1).to_csv("region_table.csv", float_format="%.1f")

img = "<img src='out/{}.png' style='display:block;width:100%'>"
html = ("<body style='margin:0;background:#fff'>"
        + img.format("daily") + img.format("trend") + "</body>")
open("charts_preview.html", "w").write(html)
print(f"Week {this_wk.start_time:%G-W%V}: revenue by region")
for region, value in by_region.items():
    print(f"  {region:<6} ${value:>9,.0f}")

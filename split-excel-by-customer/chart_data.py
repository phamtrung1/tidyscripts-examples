"""Exports per-customer revenue from the split files for the video's chart."""
import json
from pathlib import Path
import pandas as pd

data = []
for p in sorted(Path("by_customer").glob("*.xlsx")):
    df = pd.read_excel(p).iloc[:-1]
    data.append({"label": df["Customer"].iloc[0], "value": round(float(df["Total"].sum()))})
data.sort(key=lambda d: -d["value"])
json.dump(data[:6], open("bars.json", "w"))
print("Top customer:", data[0]["label"], f"${data[0]['value']:,}")

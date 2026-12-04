"""Reads the real summary workbook and exports chart data for the video."""
import json

import pandas as pd

summary = pd.read_excel("weekly-sales/output/summary.xlsx")
bars = [{"label": r["region"], "value": round(float(r["amount"]))}
        for _, r in summary.sort_values("amount", ascending=False).iterrows()]
with open("bars_region.json", "w") as f:
    json.dump(bars, f)

print("summary.xlsx, amount by region:")
for bar in bars:
    print(f"  {bar['label']:6} {bar['value']:>8,}")

"""Exports real numbers from master.xlsx for the video's chart and table."""
import json

import pandas as pd

m = pd.read_excel("master.xlsx")
by = m.groupby("product")["amount"].sum().sort_values(ascending=False)
json.dump([{"label": k, "value": round(float(v))} for k, v in by.items()],
          open("bars_product.json", "w"))
m.head(6).to_csv("master_preview.csv", index=False, float_format="%.2f")
per = m.groupby("source_file").size()
print(f"Files: {per.size}, rows per file min {per.min()} max {per.max()}")
print(f"Sheet names seen: {', '.join(sorted(m['sheet'].unique()))}")

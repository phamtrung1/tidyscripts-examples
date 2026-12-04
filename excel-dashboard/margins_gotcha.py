import json
import pandas as pd
df = pd.read_csv("sales.csv")
df["Revenue"] = df["Units"] * df["Unit price"]
p = df.pivot_table(values="Revenue", index="Region", aggfunc="sum", margins=True)
print(p.to_string())
json.dump([{"label": r, "value": round(v)} for r, v in p["Revenue"].items()], open("bars_with_all.json", "w"))
print("\nIf the chart range includes the 'All' row, one bar is the total of all the others.")

"""Export real numbers from the cleaned register for the video's charts."""
import json
import pandas as pd

df = pd.read_excel("assets.xlsx")
df["Asset ID"] = df["Asset ID"].astype("string").str.strip().str.upper()
df = df.dropna(subset=["Asset ID"]).drop_duplicates(subset="Asset ID")
df = df.sort_values("Asset ID")

by_loc = df["Location"].value_counts().sort_values(ascending=False)
json.dump([{"label": k, "value": int(v)} for k, v in by_loc.items()],
          open("bars_location.json", "w"))
df.head(6)[["Asset ID", "Description", "Location", "Owner"]].to_csv(
    "label_preview.csv", index=False)
print("Labels per location:")
for name, n in by_loc.items():
    print(f"  {name}: {n}")

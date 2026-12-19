"""Exports real numbers so the video's chart and table match the run."""
import json
import pandas as pd

raw = pd.read_csv("survey.csv")
long = pd.read_csv("survey_long.csv")
counts = long["tool"].value_counts()
json.dump([{"label": k, "value": int(v)} for k, v in counts.items()],
          open("bars_tools.json", "w"))
raw.head(5).to_csv("raw_preview.csv", index=False)
long.head(6).to_csv("long_preview.csv", index=False)
print("Exported chart and preview files")

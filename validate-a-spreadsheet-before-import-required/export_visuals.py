"""Export the real error counts so charts and tables use the real results."""
import json

import pandas as pd

rep = pd.read_excel("import_errors.xlsx", dtype=object)
counts = rep["rule"].value_counts()
with open("bars_rules.json", "w") as f:
    json.dump([{"label": k, "value": int(v)} for k, v in counts.items()], f)
rep.head(6).to_csv("errors_preview.csv", index=False)
print("Rules in report:", len(counts))
print("Rows in report:", len(rep))

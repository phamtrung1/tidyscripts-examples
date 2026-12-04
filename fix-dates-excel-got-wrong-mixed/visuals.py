"""Export small files so the video charts use the real numbers."""
import json
from collections import Counter

import pandas as pd

key = pd.read_csv("answer_key.csv")
c = Counter(key["kind"])
json.dump([{"label": k, "value": v} for k, v in c.most_common()],
          open("bars_kinds.json", "w"))
raw = pd.read_excel("invoices.xlsx")
fixed = pd.read_excel("invoices_fixed.xlsx")
out = pd.DataFrame({"invoice": raw["invoice"],
                    "before": raw["date"].astype(str),
                    "after": fixed["date"].astype(str).str[:10]})
out.iloc[:6].to_csv("before_after.csv", index=False)
print(out.iloc[:6].to_string(index=False))

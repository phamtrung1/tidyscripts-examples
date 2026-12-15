import csv
import json
from collections import Counter

rows = list(csv.DictReader(open("issues.csv")))
counts = Counter(r["Column"] for r in rows)
data = [{"label": c, "value": counts.get(c, 0)}
        for c in ("Status", "Priority", "Owner")]
json.dump(data, open("bars_issues.json", "w"))
print("Wrote bars_issues.json:", counts.most_common())

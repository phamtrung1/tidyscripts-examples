"""Exports numbers from the real change log for the video's chart."""
import csv
import json
from collections import Counter

LABELS = {
    "Northwind Traders Ltd": "Company name",
    "14 Harbour Road, Leeds LS1 4AB": "Office address",
    "legal@northwind-traders.example": "Legal email",
}
totals = Counter()
with open("changes_log.csv", newline="") as fh:
    for row in csv.DictReader(fh):
        totals[LABELS[row["find"]]] += int(row["replacements"])
data = [{"label": k, "value": v} for k, v in totals.most_common()]
with open("bars_rules.json", "w") as fh:
    json.dump(data, fh)
for item in data:
    print(f"  {item['label']:<15}{item['value']:>4} replacements")
print(f"Total: {sum(totals.values())} replacements logged")

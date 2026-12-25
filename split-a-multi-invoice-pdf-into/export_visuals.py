"""Export real numbers from the split for the video's chart and table."""
import csv
import json

with open("invoices/index.csv") as f:
    rows = list(csv.DictReader(f))
bars = [{"label": r["file"].replace(".pdf", ""), "value": int(r["pages"])}
        for r in rows]
with open("bars_pages.json", "w") as f:
    json.dump(bars, f)
with open("index_preview.csv", "w", newline="") as f:
    wr = csv.writer(f)
    wr.writerow(["file", "vendor", "pages", "status"])
    for r in rows:
        wr.writerow([r["file"], r["vendor"] or "-", r["pages"], r["status"]])
print(f"Wrote bars_pages.json ({len(bars)} bars) and index_preview.csv")

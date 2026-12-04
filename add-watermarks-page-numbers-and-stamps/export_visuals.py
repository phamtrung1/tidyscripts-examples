"""Exports real numbers from the PDFs for the video's charts."""
import csv
import json
from pathlib import Path
from pypdf import PdfReader

rows = []
for dst in sorted(Path("stamped").glob("*.pdf")):
    src = Path("inbox") / dst.name
    pages = len(PdfReader(src).pages)
    rows.append((dst.name, pages, round(src.stat().st_size / 1024),
                 round(dst.stat().st_size / 1024)))
with open("bars_pages.json", "w") as f:
    json.dump([{"label": r[0], "value": r[1]} for r in rows], f)
with open("size_preview.csv", "w", newline="") as f:
    wr = csv.writer(f)
    wr.writerow(["file", "pages", "size before (KB)", "size after (KB)"])
    wr.writerows(rows)
for r in rows:
    print(f"{r[0]}: {r[1]} pages, {r[2]} KB -> {r[3]} KB")

"""Exports real numbers from the runs for the video's chart and table."""
import csv
import json
from pathlib import Path
from pypdf import PdfReader
from pagelib import describe
from task import plan

bars, rows = [], []
for src in sorted(Path("scans").glob("*.pdf")):
    before = len(PdfReader(src).pages)
    after = len(PdfReader(Path("fixed") / src.name).pages)
    bars.append({"label": src.stem + " (scan)", "value": before})
    bars.append({"label": src.stem + " (fixed)", "value": after})
    print(f"{src.name}: {before} -> {after} pages")

reader = PdfReader("scans/lease_packet.pdf")
keep, blanks = plan(reader)
final = {i: n for n, (_, i, _) in enumerate(keep, start=1)}
for i, page in enumerate(reader.pages):
    info = describe(page)
    action = "delete" if info["kind"] == "blank" else (
        f"rotate {-info['rot'] % 360}" if info["rot"] else "keep")
    rows.append([i + 1, info["num"] or "-", info["rot"], action,
                 final.get(i, "-")])

with open("bars_pages.json", "w") as f:
    json.dump(bars, f)
with open("plan_preview.csv", "w", newline="") as f:
    wr = csv.writer(f)
    wr.writerow(["scan pos", "printed page", "rotation", "action",
                 "final pos"])
    wr.writerows(rows)
print("Wrote bars_pages.json and plan_preview.csv")

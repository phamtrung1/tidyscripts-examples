"""Exports real results (names, sizes, images) for the video's visuals."""
import csv
import json
from pathlib import Path
from urllib.parse import quote

from PIL import Image

with open("rename_log.csv", newline="") as f:
    log = list(csv.DictReader(f))

before = sorted(p.name for p in Path("photos").iterdir())
after = sorted(p.name for p in Path("web").iterdir())
json.dump({"before": before[:7] + [f"… ({len(before)} files)"],
           "after": after[:7] + [f"… ({len(after)} files)"]},
          open("tree.json", "w"), indent=1)

with open("rename_preview.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["Original", "New name", "Size", "KB before", "KB after"])
    for r in log[:8]:
        w.writerow([r["original"], r["new_name"], r["size"],
                    round(int(r["bytes_in"]) / 1024),
                    round(int(r["bytes_out"]) / 1024)])

# Side-by-side preview: first PNG cut-out, first upright phone photo.
def see_through(name):
    with Image.open(Path("photos") / name) as im:
        return im.mode == "RGBA"


picks = [r for r in log if r["original"].endswith(".png")
         and see_through(r["original"])][:1]
picks += [r for r in log if r["size"] == "1200x1600"][:1]
cell = ("<figure style='margin:0;flex:1'><img src='{}' style='width:100%;"
        "height:300px;object-fit:contain;background:#ccc'>"
        "<figcaption style='font:16px sans-serif'>{}</figcaption></figure>")
rows = ""
for r in picks:
    kb_in = int(r["bytes_in"]) / 1024
    kb_out = int(r["bytes_out"]) / 1024
    rows += ("<div style='display:flex;gap:12px;margin:8px'>"
             + cell.format("photos/" + quote(r["original"]),
                           f"{r['original']} · {kb_in:,.0f} KB")
             + cell.format("web/" + quote(r["new_name"]),
                           f"{r['new_name']} · {kb_out:,.0f} KB")
             + "</div>")
Path("preview.html").write_text(
    "<body style='margin:0;background:#fff'>" + rows + "</body>",
    encoding="utf-8")
print(f"photos/: {len(before)} files, web/: {len(after)} files")
print(f"Preview pairs: {len(picks)}, table rows: {min(8, len(log))}")

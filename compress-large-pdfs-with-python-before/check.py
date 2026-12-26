"""Check the compressed files: same pages, smaller images, text intact."""
import json
from pathlib import Path

from pypdf import PdfReader

bars = []
for src in sorted(Path("scans").glob("*.pdf")):
    old, new = PdfReader(src), PdfReader(Path("compressed") / src.name)
    same = len(old.pages) == len(new.pages)
    imgs_old, imgs_new = old.pages[0].images, new.pages[0].images
    if imgs_old:
        a, b = imgs_old[0].image.size, imgs_new[0].image.size
        detail = f"image {a[0]}x{a[1]} -> {b[0]}x{b[1]}"
    else:
        same_text = (old.pages[0].extract_text()
                     == new.pages[0].extract_text())
        detail = f"no images, text identical: {same_text}"
    print(f"{src.name:<22}pages {len(old.pages)} -> {len(new.pages)}"
          f" {'OK' if same else 'MISMATCH'}  {detail}")
    if not imgs_old:
        continue  # the chart only shows the scanned files
    for label, path in (("before", src), ("after", Path("compressed")
                                           / src.name)):
        bars.append({"label": f"{src.stem} ({label})",
                     "value": round(path.stat().st_size / 1_000_000, 2)})

with open("bars_sizes.json", "w") as f:
    json.dump(bars, f)
print("Wrote bars_sizes.json")

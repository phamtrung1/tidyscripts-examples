"""Open the finished PDF with pypdf and check what we made."""
import csv
from collections import Counter

from pypdf import PdfReader

reader = PdfReader("expenses_2025-11.pdf")
sizes = Counter()
for page in reader.pages:
    w, h = page.mediabox.width / 72, page.mediabox.height / 72
    sizes[f"{w:.1f} x {h:.1f} in"] += 1
print(f"Pages in PDF: {len(reader.pages)}")
for size, n in sizes.items():
    print(f"  {n} pages at {size}")
rows = list(csv.DictReader(open("expenses_index.csv")))
print(f"Index rows: {len(rows)}, first: {rows[0]['file']},"
      f" last: {rows[-1]['file']}")
text = "".join(page.extract_text() or "" for page in reader.pages)
print(f"Searchable text characters: {len(text)}")

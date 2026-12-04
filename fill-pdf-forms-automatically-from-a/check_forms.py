"""Reads every filled PDF back and compares it with the spreadsheet."""
from pathlib import Path

import pandas as pd
from pypdf import PdfReader

from fill_forms import OUT, form_values

pdfs = {p.name[:5]: p for p in sorted(OUT.glob("*.pdf"))}
rows = pd.read_excel("data/new_hires.xlsx")
compared = matched = 0
for _, row in rows.iterrows():
    pdf = pdfs.get(str(int(row["Employee ID"])).zfill(5))
    if pdf is None:
        continue
    got = PdfReader(pdf).get_form_text_fields()
    for field, want in form_values(row).items():
        compared += 1
        matched += got.get(field) == want
print(f"PDFs read back: {len(pdfs)}")
print(f"Field values compared: {compared}   matching: {matched}")

sample = next(iter(pdfs.values()))
print(f"\nInside {Path(sample).name}:")
for field, value in PdfReader(sample).get_form_text_fields().items():
    print(f"  {field:<14} {value}")

"""Read every PDF back with pypdf and compare its total to the Excel data."""
import json
import re
from pathlib import Path

import pandas as pd
from pypdf import PdfReader

df = pd.read_excel("invoices.xlsx")
df["amount"] = (df.qty * df.rate).round(2)
rows, bars, bad = [], [], 0
for path in sorted(Path("invoices").glob("*.pdf")):
    reader = PdfReader(path)
    text = "\n".join(p.extract_text() for p in reader.pages)
    shown = float(re.search(r"TOTAL DUE\s*\$([\d,]+\.\d\d)", text)
                  .group(1).replace(",", ""))
    g = df[df.invoice_no == path.stem]
    expected = round(g.amount.sum() * 1.08, 2)
    ok = abs(shown - expected) < 0.005
    bad += not ok
    kb = path.stat().st_size / 1024
    print(f"{path.name}: {len(reader.pages)} page(s), {kb:.1f} KB, "
          f"total ${shown:,.2f} {'OK' if ok else 'MISMATCH'}")
    rows.append([path.stem, g.client.iloc[0], len(g), f"{shown:.2f}"])
    bars.append({"label": path.stem, "value": round(shown)})
print(f"{len(rows) - bad} of {len(rows)} totals match the spreadsheet")

pd.DataFrame(rows, columns=["invoice", "client", "lines", "total"]).to_csv(
    "invoice_summary.csv", index=False)
Path("bars_totals.json").write_text(json.dumps(bars))

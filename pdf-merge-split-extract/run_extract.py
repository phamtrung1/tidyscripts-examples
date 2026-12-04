import csv
from pathlib import Path
from pdf_tools import read_invoice
rows = [read_invoice(p) for p in sorted(Path("pdfs").glob("INV-*.pdf"))]
with open("invoices.csv", "w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=rows[0].keys())
    writer.writeheader(); writer.writerows(rows)
for r in rows:
    print(f"{r['number']}  {r['date']}  {r['client']:<20} ${r['total']}")
total = sum(float(r["total"].replace(",", "")) for r in rows)
print(f"Saved invoices.csv · {len(rows)} invoices · total ${total:,.2f}")

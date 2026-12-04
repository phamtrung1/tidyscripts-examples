import random
import shutil
from datetime import date, timedelta
from pathlib import Path
from fpdf import FPDF
from PIL import Image, ImageDraw

random.seed(5)
out = Path("invoices")
shutil.rmtree(out, ignore_errors=True)
out.mkdir()
vendors = ["Northwind Supplies", "Contoso Cloud", "Fabrikam Freight", "Lakeside Catering", "Tailspin Print"]
items = ["Consulting hours", "Paper (box)", "Toner", "Delivery", "Catering lunch", "License seat", "Shipping"]


def lines():
    rows = []
    for _ in range(random.randint(1, 4)):
        qty, price = random.randint(1, 20), random.choice([12.5, 19.99, 45.0, 89.0, 120.0, 249.0])
        rows.append((random.choice(items), qty, price))
    return rows


def layout_a(pdf, v, no, d, rows, total):           # label: value on one line
    pdf.cell(0, 10, v, new_x="LMARGIN", new_y="NEXT")
    pdf.cell(0, 8, f"Invoice No: {no}", new_x="LMARGIN", new_y="NEXT")
    pdf.cell(0, 8, f"Invoice Date: {d:%m/%d/%Y}", new_x="LMARGIN", new_y="NEXT")
    for name, q, p in rows:
        pdf.cell(0, 8, f"{name}  {q} x {p:,.2f}  {q * p:,.2f}", new_x="LMARGIN", new_y="NEXT")
    pdf.cell(0, 10, f"Total Due: ${total:,.2f}", new_x="LMARGIN", new_y="NEXT")


def layout_b(pdf, v, no, d, rows, total):           # labels in a column, values in another
    pdf.cell(0, 10, f"{v.upper()} - INVOICE", new_x="LMARGIN", new_y="NEXT")
    for label, value in [("Number", no), ("Date", d.isoformat())]:
        pdf.cell(40, 8, label); pdf.cell(0, 8, value, new_x="LMARGIN", new_y="NEXT")
    for name, q, p in rows:
        pdf.cell(0, 8, f"{q} {name} @ {p:,.2f}", new_x="LMARGIN", new_y="NEXT")
    pdf.cell(40, 8, "AMOUNT DUE"); pdf.cell(0, 8, f"USD {total:,.2f}", new_x="LMARGIN", new_y="NEXT")


made = 0
for i in range(100):
    v = random.choice(vendors)
    no = f"INV-{2026}{i + 1:04d}"
    d = date(2026, 10, 1) + timedelta(days=random.randint(0, 30))
    rows = lines()
    total = round(sum(q * p for _, q, p in rows), 2)
    if i == 41:
        total += 100                                  # a vendor's arithmetic error
    pdf = FPDF(); pdf.add_page(); pdf.set_font("Helvetica", size=12)
    (layout_b if v in ("Fabrikam Freight", "Tailspin Print") else layout_a)(pdf, v, no, d, rows, total)
    if i in (17, 63):                                 # scanned: just a picture of an invoice
        img = Image.new("RGB", (800, 400), "white")
        ImageDraw.Draw(img).text((20, 20), f"{v}\nInvoice {no}\nTotal ${total:,.2f}", fill="black")
        img.save(out / "scan.png")
        pdf = FPDF(); pdf.add_page(); pdf.image(str(out / "scan.png"), x=10, y=10, w=180)
        (out / "scan.png").unlink()
    pdf.output(str(out / f"{v.split()[0].lower()}_{no}.pdf"))
    made += 1
print(f"Created {made} invoice PDFs in invoices/ ({len(vendors)} vendors, 2 layouts, 2 scans)")

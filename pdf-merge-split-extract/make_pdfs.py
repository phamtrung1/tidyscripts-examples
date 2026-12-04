"""Create sample PDFs (synthetic): 3 invoices, a 6-page handbook, and one image-only 'scan'."""
from pathlib import Path
from fpdf import FPDF
from PIL import Image, ImageDraw

out = Path("pdfs"); out.mkdir(exist_ok=True)
invoices = [("INV-1041", "Northwind Supplies", "2025-03-04", [("Desk Lamp", 4, 39.00), ("Keyboard", 2, 59.00)]),
            ("INV-1042", "Blue Harbor Cafe", "2025-03-11", [("Office Chair", 3, 189.00)]),
            ("INV-1043", "Kestrel Studio", "2025-03-19", [("Monitor Arm", 5, 74.50), ("Webcam", 1, 89.00)])]
for number, client, date, lines in invoices:
    pdf = FPDF(); pdf.add_page(); pdf.set_font("Helvetica", size=12)
    pdf.set_font("Helvetica", "B", 20); pdf.cell(0, 12, "INVOICE", new_x="LMARGIN", new_y="NEXT")
    pdf.set_font("Helvetica", size=12)
    for label, val in [("Invoice number", number), ("Client", client), ("Date", date)]:
        pdf.cell(0, 8, f"{label}: {val}", new_x="LMARGIN", new_y="NEXT")
    pdf.ln(4)
    total = 0
    for item, qty, price in lines:
        pdf.cell(0, 8, f"{item}  x{qty}  @ ${price:.2f}  = ${qty * price:.2f}", new_x="LMARGIN", new_y="NEXT")
        total += qty * price
    pdf.ln(4); pdf.set_font("Helvetica", "B", 14)
    pdf.cell(0, 10, f"Total due: ${total:,.2f}", new_x="LMARGIN", new_y="NEXT")
    pdf.output(out / f"{number}.pdf")

hb = FPDF(); hb.set_font("Helvetica", size=14)
for i, title in enumerate(["Welcome", "Your first week", "Expenses policy", "Travel policy", "IT and security", "Contacts"], 1):
    hb.add_page(); hb.set_font("Helvetica", "B", 22); hb.cell(0, 14, f"{i}. {title}", new_x="LMARGIN", new_y="NEXT")
    hb.set_font("Helvetica", size=13); hb.multi_cell(0, 8, f"This is page {i} of the sample employee handbook. " * 6)
hb.output(out / "handbook.pdf")

img = Image.new("RGB", (1240, 1754), "white"); d = ImageDraw.Draw(img)
d.text((100, 100), "SCANNED RECEIPT  Total: $42.10", fill="black")
img.save("scan.png"); s = FPDF(); s.add_page(); s.image("scan.png", x=0, y=0, w=210); s.output(out / "scanned_receipt.pdf")
print("Created:", ", ".join(sorted(p.name for p in out.glob("*.pdf"))))

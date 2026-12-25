"""Build one batched 'scan' PDF holding many invoices (fixed seed)."""
import io
import random

from fpdf import FPDF
from PIL import Image, ImageDraw

rng = random.Random(42)
VENDORS = ["Northwind Supplies", "Brightline Print", "Cedar Freight",
           "Harbor Office Co", "Lumen Cleaning", "Pioneer IT", "Oakridge Foods"]
ITEMS = ["Paper A4", "Toner", "Courier", "Cleaning", "Cables", "Support",
         "Coffee", "Folders", "Labels", "Delivery"]

invoices = []
for i, pages in enumerate([1, 2, 1, 3, 1, 2, 1, 2, 1]):
    invoices.append({
        "no": f"INV-{40210 + i * 7}", "pages": pages,
        "vendor": VENDORS[i % len(VENDORS)],
        "po": f"PO-{rng.randint(1000, 9999)}",
        "scan": i == 8,  # the last invoice is a photo: no text layer
    })

pdf = FPDF()
pdf.set_auto_page_break(False)
plan = []  # (invoice, page number, kind)
for inv in invoices:
    for p in range(1, inv["pages"] + 1):
        plan.append((inv, p, "image" if inv["scan"] else "text"))
# a resent copy of invoice #3 turns up later in the batch
plan.insert(8, (invoices[2], 1, "text"))


def lines_for(inv, p):
    rows = []
    for _ in range(4 if inv["pages"] == 1 else 8):
        rows.append((rng.choice(ITEMS), rng.randint(1, 9),
                     rng.randrange(1500, 9500, 25) / 100))
    return rows


for inv, p, kind in plan:
    rows = lines_for(inv, p)
    total = sum(q * u for _, q, u in rows)
    head = [f"Invoice No: {inv['no']}", f"Vendor: {inv['vendor']}",
            f"Page {p} of {inv['pages']}"]
    if inv["no"] == "INV-40231" and p == 2:
        head[0] = "(header cut off by the scanner)"
    body = [f"{n}  x{q}  ${u:,.2f}" for n, q, u in rows]
    foot = [f"Ref: {inv['po']}"]
    if inv["no"] == "INV-40245" and p == 1:
        foot.append("Replaces invoice INV-40100")
    if p == inv["pages"]:
        foot.append(f"Total due: ${total:,.2f}")
    pdf.add_page()
    if kind == "image":
        img = Image.new("L", (800, 500), 255)
        d = ImageDraw.Draw(img)
        for k, text in enumerate(head + body + foot):
            d.text((30, 30 + k * 28), text, fill=0)
        buf = io.BytesIO()
        img.save(buf, format="PNG")
        buf.seek(0)
        pdf.image(buf, x=10, y=10, w=190)
        continue
    pdf.set_font("Helvetica", "B", 16)
    pdf.set_xy(15, 20)
    pdf.cell(0, 10, head[0], new_x="LMARGIN", new_y="NEXT")
    pdf.set_font("Helvetica", size=11)
    for t in head[1:] + body + foot:
        pdf.cell(0, 8, t, new_x="LMARGIN", new_y="NEXT")

pdf.output("batch_scan.pdf")
print(f"Wrote batch_scan.pdf: {len(plan)} pages in one file")
print(f"Invoices planted: {len(invoices)} (+1 resent copy)")
print("One invoice is a photo-style scan with no text layer")

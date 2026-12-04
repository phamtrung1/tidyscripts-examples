"""Adds a watermark, 'Page X of N' numbers and a stamp to every PDF."""
import io
from pathlib import Path
from fpdf import FPDF
from pypdf import PdfReader, PdfWriter

WATERMARK = "CONFIDENTIAL"
STAMPS = {  # file name -> stamp text (first page only)
    "service_agreement.pdf": "APPROVED 2026-03-02",
    "invoice_2026_014.pdf": "PAID 2026-03-02",
}


def overlay(w, h, n, total, stamp):
    """One transparent page (same size as the source) as PDF bytes."""
    pdf = FPDF(unit="pt", format=(w, h))
    pdf.set_auto_page_break(False)
    pdf.add_page()
    with pdf.local_context(fill_opacity=0.15):
        pdf.set_font("helvetica", "B", 80)
        pdf.set_text_color(120, 120, 120)
        with pdf.rotation(45, w / 2, h / 2):
            pdf.set_xy(w / 2 - 250, h / 2 - 40)
            pdf.cell(500, 80, WATERMARK, align="C")
    pdf.set_font("helvetica", size=10)
    pdf.set_text_color(0, 0, 0)
    pdf.set_xy(0, h - 36)
    pdf.cell(w, 12, f"Page {n} of {total}", align="C")
    if stamp:
        pdf.set_draw_color(190, 0, 0)
        pdf.set_text_color(190, 0, 0)
        pdf.set_line_width(2)
        pdf.set_font("helvetica", "B", 14)
        pdf.rect(w - 230, 40, 190, 34)
        pdf.set_xy(w - 230, 50)
        pdf.cell(190, 14, stamp, align="C")
    return io.BytesIO(bytes(pdf.output()))


def process(src, dst):
    reader = PdfReader(src)
    total = len(reader.pages)
    writer = PdfWriter()
    for i, page in enumerate(reader.pages, start=1):
        w, h = float(page.mediabox.width), float(page.mediabox.height)
        stamp = STAMPS.get(src.name) if i == 1 else None
        page = writer.add_page(page)
        page.merge_page(PdfReader(overlay(w, h, i, total, stamp)).pages[0])
    with open(dst, "wb") as f:
        writer.write(f)
    return total


out = Path("stamped")
out.mkdir(exist_ok=True)
pages = 0
for src in sorted(Path("inbox").glob("*.pdf")):
    n = process(src, out / src.name)
    pages += n
    stamp = STAMPS.get(src.name, "no stamp")
    print(f"{src.name}: {n} pages, stamp: {stamp}")
print(f"Done: {pages} pages marked, files saved in {out}/")

# verify by reading the text back from the result
check = PdfReader(out / "service_agreement.pdf")
last = check.pages[-1].extract_text()
print("Last page of service_agreement.pdf contains:")
for key in ("Page 6 of 6", WATERMARK):
    print(f"  {key!r}: {key in last}")
print("First page has stamp:", "APPROVED" in check.pages[0].extract_text())

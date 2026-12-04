"""Builds a blank, fillable onboarding form to stand in for an official one.

In real life the form comes from HR, a bank or a government office. Here we
draw it with fpdf2 and add real AcroForm text fields with pypdf, so the demo
is fully reproducible.
"""
from io import BytesIO
from pathlib import Path

from fpdf import FPDF
from pypdf import PdfReader, PdfWriter
from pypdf.generic import (ArrayObject, DictionaryObject, NameObject,
                           NumberObject, TextStringObject)

TEMPLATE = Path("forms/onboarding_form.pdf")
PAGE_H = 297                     # A4 height in mm
MM = 72 / 25.4                   # PDF points per millimetre
BOX_H = 9                        # field height in mm
FONT_SIZE = 10                   # text size inside the fields
FIELDS = [  # (field name, printed label, x mm, y mm from top, width mm)
    ("employee_name", "Full name", 20, 50, 110),
    ("employee_id", "Employee ID", 140, 50, 50),
    ("department", "Department", 20, 72, 80),
    ("job_title", "Job title", 110, 72, 80),
    ("start_date", "Start date", 20, 94, 80),
    ("manager", "Reporting manager", 110, 94, 80),
    ("salary", "Annual salary (USD)", 20, 116, 80),
    ("email", "Work email", 110, 116, 80),
]


def draw_page() -> bytes:
    pdf = FPDF(format="A4")
    pdf.add_page()
    pdf.set_font("helvetica", "B", 18)
    pdf.text(20, 25, "New Hire Onboarding Form")
    pdf.set_font("helvetica", size=9)
    pdf.text(20, 32, "Synthetic demo form - Tidy Scripts")
    for _, label, x, y, w in FIELDS:
        pdf.text(x, y - 2, label)
        pdf.rect(x, y, w, BOX_H)
    pdf.line(20, 160, 100, 160)
    pdf.text(20, 165, "Employee signature (sign by hand)")
    return bytes(pdf.output())


def add_fields(writer: PdfWriter) -> None:
    da = TextStringObject(f"/Helv {FONT_SIZE} Tf 0 g")
    refs = ArrayObject()
    for name, label, x, y, w in FIELDS:
        top = (PAGE_H - y) * MM
        rect = [x * MM, top - BOX_H * MM, (x + w) * MM, top]
        widget = writer.add_annotation(0, {
            "/Type": "/Annot", "/Subtype": "/Widget", "/FT": "/Tx",
            "/T": name, "/TU": label, "/Rect": rect,
        })
        widget[NameObject("/F")] = NumberObject(4)    # 4 = printable
        widget[NameObject("/DA")] = da
        refs.append(widget.indirect_reference)
    helv = DictionaryObject({
        NameObject("/Type"): NameObject("/Font"),
        NameObject("/Subtype"): NameObject("/Type1"),
        NameObject("/BaseFont"): NameObject("/Helvetica"),
        NameObject("/Encoding"): NameObject("/WinAnsiEncoding"),
    })
    writer.root_object[NameObject("/AcroForm")] = DictionaryObject({
        NameObject("/Fields"): refs,
        NameObject("/DA"): da,
        NameObject("/DR"): DictionaryObject({
            NameObject("/Font"): DictionaryObject({NameObject("/Helv"): helv})
        }),
    })


if __name__ == "__main__":
    writer = PdfWriter(clone_from=PdfReader(BytesIO(draw_page())))
    add_fields(writer)
    TEMPLATE.parent.mkdir(exist_ok=True)
    with open(TEMPLATE, "wb") as f:
        writer.write(f)
    print(f"Wrote {TEMPLATE}: 1 page, {len(FIELDS)} empty text fields")

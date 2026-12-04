"""Shows the limit of the built-in PDF fonts (Helvetica, Times, Courier)."""
from fpdf import FPDF
from fpdf.errors import FPDFUnicodeEncodingException

TESTS = [("latin-1", "Sales in Zürich up 4%"),
         ("latin-1", "Target: €50k – on track"),
         ("cp1252", "Target: €50k – on track"),
         ("cp1252", "New office in Łódź")]

for encoding, text in TESTS:
    pdf = FPDF()
    pdf.core_fonts_encoding = encoding
    pdf.add_page()
    pdf.set_font("Helvetica", size=12)
    try:
        pdf.cell(0, 10, text)
        print(f"OK      {encoding:<8} {text}")
    except FPDFUnicodeEncodingException as err:
        print(f"FAILED  {encoding:<8} {text}  -> {err.character!r} "
              "is not in the font")
print("Beyond cp1252: pdf.add_font(fname=<a .ttf file>), then set_font")

"""Creates three synthetic PDFs in inbox/ (fixed seed)."""
import random
from pathlib import Path
from fpdf import FPDF

random.seed(42)
Path("inbox").mkdir(exist_ok=True)

DOCS = {
    "service_agreement.pdf": ("Service Agreement", 6),
    "invoice_2026_014.pdf": ("Invoice 2026-014", 2),
    "board_minutes.pdf": ("Board Minutes", 5),
}
WORDS = ("party terms payment notice schedule delivery review amount "
         "approval record clause meeting budget report").split()

total = 0
for name, (title, pages) in DOCS.items():
    pdf = FPDF(format="Letter")
    pdf.set_auto_page_break(False)
    for n in range(1, pages + 1):
        pdf.add_page()
        pdf.set_font("helvetica", "B", 16)
        pdf.cell(0, 10, f"{title} - section {n}", new_x="LMARGIN",
                 new_y="NEXT")
        pdf.set_font("helvetica", size=11)
        for _ in range(18):
            line = " ".join(random.choices(WORDS, k=12)).capitalize()
            pdf.cell(0, 7, line + ".", new_x="LMARGIN", new_y="NEXT")
    pdf.output(f"inbox/{name}")
    total += pages
    print(f"inbox/{name}: {pages} pages")
print(f"Created {len(DOCS)} PDFs, {total} pages in total")

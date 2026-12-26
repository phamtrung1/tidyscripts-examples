"""Create synthetic 'scanned' PDFs plus one digital PDF (fixed seed)."""
import io
import random
from pathlib import Path

from fpdf import FPDF
from PIL import Image, ImageDraw, ImageFilter, ImageFont

rng = random.Random(67)
W, H = 2480, 3508  # A4 page scanned at 300 dpi
WORDS = ("invoice amount supplier delivery signed agreement total "
         "date payment terms receipt office account reference "
         "schedule party clause period notice approved").split()
try:
    FONT = ImageFont.load_default(size=46)
    TITLE = ImageFont.load_default(size=80)
except TypeError:  # very old Pillow
    FONT = TITLE = ImageFont.load_default()


def scan_page(title, page_no):
    """A noisy, slightly off-white page that looks like a scanner made it."""
    paper = Image.frombytes("L", (W, H), rng.randbytes(W * H))
    paper = paper.point(lambda v: 228 + v % 14)
    paper = paper.filter(ImageFilter.GaussianBlur(0.8))
    draw = ImageDraw.Draw(paper)
    draw.text((220, 260), title, fill=35, font=TITLE)
    y = 480
    while y < H - 420:
        line = " ".join(rng.choice(WORDS) for _ in range(rng.randint(6, 11)))
        draw.text((220, y), line.capitalize() + ".", fill=55, font=FONT)
        y += rng.choice([70, 70, 70, 140])
    draw.text((W - 520, H - 260), f"Page {page_no}", fill=60, font=FONT)
    blue = paper.point(lambda v: max(0, v - 10))  # warm paper tint
    rgb = Image.merge("RGB", (paper, paper, blue))
    buf = io.BytesIO()
    rgb.save(buf, "JPEG", quality=92)  # typical scanner default
    return buf


def make_scan(path, title, pages):
    pdf = FPDF(unit="mm", format="A4")
    for n in range(1, pages + 1):
        pdf.add_page()
        pdf.image(scan_page(title, n), x=0, y=0, w=210, h=297)
    pdf.output(path)


def make_digital(path):
    pdf = FPDF()
    for n in range(1, 3):
        pdf.add_page()
        pdf.set_font("Helvetica", "B", 18)
        pdf.cell(0, 12, f"Quarterly summary - page {n}",
                 new_x="LMARGIN", new_y="NEXT")
        pdf.set_font("Helvetica", size=11)
        for _ in range(30):
            words = " ".join(rng.choice(WORDS) for _ in range(9))
            pdf.cell(0, 7, words.capitalize() + ".",
                     new_x="LMARGIN", new_y="NEXT")
    pdf.output(path)


out = Path("scans")
out.mkdir(exist_ok=True)
SCANS = [("signed_contract.pdf", "SERVICE AGREEMENT", 8),
         ("expense_receipts.pdf", "EXPENSE RECEIPTS", 5),
         ("delivery_notes.pdf", "DELIVERY NOTE", 3)]
for name, title, pages in SCANS:
    make_scan(out / name, title, pages)
make_digital(out / "quarterly_summary.pdf")

for f in sorted(out.glob("*.pdf")):
    kb = f.stat().st_size / 1000
    size = f"{kb / 1000:6.1f} MB" if kb >= 100 else f"{kb:6.1f} KB"
    print(f"{f.name:<24}{size}")
print(f"Created {len(SCANS)} scanned PDFs (300 dpi) and 1 digital PDF")

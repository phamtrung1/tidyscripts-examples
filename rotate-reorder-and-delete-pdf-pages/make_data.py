"""Creates three synthetic 'scanner' PDFs in scans/ (fixed seed).

Each file has the usual scan problems: pages flagged sideways or upside
down, pages out of order, and blank backs of sheets stored as noisy images.
"""
import random
from pathlib import Path
from fpdf import FPDF
from PIL import Image, ImageDraw
from pypdf import PdfReader, PdfWriter

rng = random.Random(42)
W, H = 200, 260
WORDS = ("tenant landlord rent deposit notice repair access term "
         "inspection signed amount clause schedule record").split()

# page codes: pN = printed page N, "@90" = scanner flagged it rotated,
# blank = back of a sheet, cover = image-only cover sheet (no text layer)
DOCS = {
    "lease_packet.pdf": ("Lease Packet", 10,
                         "cover p1 p2@90 p3 blank p4 p5@180 blank "
                         "p8 p7@270 p6 blank p9 p10@90"),
    "inspection_report.pdf": ("Inspection Report", 6,
                              "p1 p3 p2@90 blank p4 p5@180 p6"),
    "tenant_forms.pdf": ("Tenant Forms", 4, "p1 p2@270 p3 p4"),
}


def blank_image():
    """Near-white scan with light speckle and a few dark dust specks."""
    img = Image.new("L", (W, H), 245)
    px = img.load()
    for _ in range(1500):
        px[rng.randrange(W), rng.randrange(H)] = rng.randint(200, 240)
    for _ in range(8):
        px[rng.randrange(W), rng.randrange(H)] = 120
    return img


def cover_image():
    img = Image.new("L", (W, H), 245)
    d = ImageDraw.Draw(img)
    d.rectangle((10, 10, W - 10, H - 10), outline=30, width=3)
    d.text((40, 40), "SIGNED COVER SHEET", fill=0)
    for y in range(80, 220, 14):
        d.rectangle((30, y, rng.randint(120, 170), y + 6), fill=40)
    return img


def make_pdf(name, title, total, codes):
    pdf = FPDF(format="Letter")
    pdf.set_auto_page_break(False)
    rotations = []
    for code in codes.split():
        pdf.add_page()
        code, _, rot = code.partition("@")
        rotations.append(int(rot or 0))
        if code in ("blank", "cover"):
            img = blank_image() if code == "blank" else cover_image()
            pdf.image(img, x=3, y=3, w=210, h=273)
            continue
        pdf.set_font("helvetica", "B", 16)
        pdf.cell(0, 10, f"{title} - Page {code[1:]} of {total}",
                 new_x="LMARGIN", new_y="NEXT")
        pdf.set_font("helvetica", size=11)
        for _ in range(16):
            line = " ".join(rng.choices(WORDS, k=11)).capitalize()
            pdf.cell(0, 7, line + ".", new_x="LMARGIN", new_y="NEXT")
    raw = Path("scans") / f"raw_{name}"
    pdf.output(str(raw))
    writer = PdfWriter()
    for page, rot in zip(PdfReader(raw).pages, rotations):
        page = writer.add_page(page)
        if rot:
            page.rotate(rot)
    with open(Path("scans") / name, "wb") as f:
        writer.write(f)
    raw.unlink()
    return len(rotations)


Path("scans").mkdir(exist_ok=True)
all_pages = 0
for name, (title, total, codes) in DOCS.items():
    n = make_pdf(name, title, total, codes)
    all_pages += n
    print(f"scans/{name}: {n} scanned pages")
print(f"Created {len(DOCS)} scans, {all_pages} pages in total")

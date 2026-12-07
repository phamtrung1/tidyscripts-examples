"""Turn an asset spreadsheet into a PDF of QR code labels (Avery 5160 grid)."""
import pandas as pd
from fpdf import FPDF
from PIL import Image
from pypdf import PdfReader

from qr import encode, decode

BASE_URL = "https://assets.example.com/a/"
COLS, ROWS = 3, 10                      # Avery 5160: 30 labels per sheet
LABEL_W, LABEL_H = 2.625, 1.0           # inches
LEFT, TOP, GAP_X = 0.1875, 0.5, 0.125
QR_SIZE = 0.76

df = pd.read_excel("assets.xlsx")
raw_rows = len(df)
df["Asset ID"] = df["Asset ID"].astype("string").str.strip().str.upper()
df = df.dropna(subset=["Asset ID"]).drop_duplicates(subset="Asset ID")
df = df.sort_values("Asset ID").reset_index(drop=True)
print(f"Rows read: {raw_rows}, usable unique assets: {len(df)}")

codes = {}
for asset_id in df["Asset ID"]:
    codes[asset_id] = encode(BASE_URL + asset_id)
versions = sorted({c[1] for c in codes.values()})
sample_id = df["Asset ID"][0]
matrix, ver, mask = codes[sample_id]
print(f"Encoded {len(codes)} codes; version {ver} = {len(matrix)}x"
      f"{len(matrix)} modules (versions used: {versions})")

bad = [i for i, (m, _, _) in codes.items() if decode(m) != BASE_URL + i]
print(f"Round-trip decode check: {len(codes) - len(bad)}/{len(codes)} OK")


def draw_qr(pdf, matrix, x, y, size):
    step = size / len(matrix)
    for r, row in enumerate(matrix):
        for c, dark in enumerate(row):
            if dark:
                pdf.rect(x + c * step, y + r * step, step, step, style="F")


pdf = FPDF(unit="in", format="Letter")
pdf.set_auto_page_break(False)
pdf.set_fill_color(0, 0, 0)
per_sheet = COLS * ROWS
for i, rec in df.iterrows():
    if i % per_sheet == 0:
        pdf.add_page()
    slot = i % per_sheet
    x = LEFT + (slot % COLS) * (LABEL_W + GAP_X)
    y = TOP + (slot // COLS) * LABEL_H
    draw_qr(pdf, codes[rec["Asset ID"]][0], x + 0.12, y + 0.12, QR_SIZE)
    pdf.set_xy(x + 0.98, y + 0.16)
    pdf.set_font("Helvetica", "B", 11)
    pdf.cell(1.6, 0.2, rec["Asset ID"])
    pdf.set_font("Helvetica", "", 8)
    for n, text in enumerate([rec["Description"], rec["Location"],
                              f"Owner: {rec['Owner']}"]):
        pdf.set_xy(x + 0.98, y + 0.38 + n * 0.16)
        pdf.cell(1.6, 0.16, str(text)[:26])
pdf.output("asset_labels.pdf")

reader = PdfReader("asset_labels.pdf")
counts = [p.extract_text().count("AST-") for p in reader.pages]
print(f"Wrote asset_labels.pdf: {len(reader.pages)} pages, "
      f"labels per page {counts}")

# A PNG of one code, for label printers that take images instead of PDF
scale, border = 10, 4
side = (len(matrix) + 2 * border) * scale
img = Image.new("1", (side, side), 1)
for r, row in enumerate(matrix):
    for c, dark in enumerate(row):
        if dark:
            x0, y0 = (c + border) * scale, (r + border) * scale
            img.paste(0, (x0, y0, x0 + scale, y0 + scale))
img.save(f"{sample_id}.png")
print(f"Saved {sample_id}.png ({img.width}x{img.height} px)")

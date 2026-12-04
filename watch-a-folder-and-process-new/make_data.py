"""Create synthetic files in staging/ that will 'arrive' in the inbox later."""
import random
import shutil
from pathlib import Path

import pandas as pd
from fpdf import FPDF
from PIL import Image

random.seed(42)
root = Path("staging")
shutil.rmtree(root, ignore_errors=True)
root.mkdir()

ITEMS = ["Chair", "Desk", "Lamp", "Monitor", "Webcam"]


def orders(n):
    return pd.DataFrame({
        "order_id": [1000 + i for i in range(n)],
        "item": [random.choice(ITEMS) for _ in range(n)],
        "qty": [random.randint(1, 9) for _ in range(n)],
        "amount": [round(random.uniform(20, 400), 2) for _ in range(n)],
    })


orders(40).to_csv(root / "orders_north.csv", index=False)
orders(25).to_csv(root / "orders_south.csv", index=False)
shutil.copy(root / "orders_south.csv", root / "orders_south_copy.csv")
orders(12).to_excel(root / "inventory.xlsx", index=False)

# a CSV missing a required column
orders(5).drop(columns=["amount"]).to_csv(root / "broken.csv", index=False)

pdf = FPDF()
for page in range(1, 4):
    pdf.add_page()
    pdf.set_font("Helvetica", size=14)
    pdf.cell(0, 10, f"Invoice 2041 - page {page}")
pdf.output(str(root / "invoice_2041.pdf"))

Image.new("RGB", (1600, 900), (40, 90, 160)).save(root / "photo.png")
(root / "notes.xyz").write_text("unknown format\n")

for p in sorted(root.iterdir()):
    print(f"{p.name:<22}{p.stat().st_size:>8} bytes")
print(f"{len(list(root.iterdir()))} files staged")

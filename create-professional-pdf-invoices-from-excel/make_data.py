"""Create a synthetic invoice workbook and a logo (fixed seed)."""
import random

import pandas as pd
from PIL import Image, ImageDraw

random.seed(70)
CLIENTS = [
    ("Harbor Dental", "accounts@harbordental.example"),
    ("Birch & Finch Cafe", "hello@birchfinch.example"),
    ("Lumen Yoga Studio", "billing@lumenyoga.example"),
    ("Redwood Builders", "office@redwood.example"),
    ("Pine Street Books", "shop@pinestreet.example"),
]
SERVICES = [
    ("Website maintenance (hour)", 65.0),
    ("Logo design", 240.0),
    ("Monthly report", 120.0),
    ("Photo editing (hour)", 45.0),
    ("Copywriting (500 words)", 90.0),
]

rows = []
for n in range(8):
    client, email = CLIENTS[n % len(CLIENTS)]
    date = pd.Timestamp("2025-03-03") + pd.Timedelta(days=9 * n)
    # invoice 1003 is deliberately long, to test page breaks
    count = 34 if n == 2 else random.randint(2, 6)
    for _ in range(count):
        item, rate = random.choice(SERVICES)
        rows.append([f"INV-{1001 + n}", date.date(), client, email,
                     item, random.randint(1, 8), rate])

cols = ["invoice_no", "date", "client", "email", "description", "qty", "rate"]
df = pd.DataFrame(rows, columns=cols)
df.to_excel("invoices.xlsx", index=False)

img = Image.new("RGB", (240, 80), "#1f4e79")
draw = ImageDraw.Draw(img)
draw.rectangle([6, 6, 233, 73], outline="white", width=2)
draw.text((70, 34), "NORTHLINE STUDIO", fill="white")
img.save("logo.png")

print(f"Wrote invoices.xlsx: {len(df)} line items, "
      f"{df.invoice_no.nunique()} invoices, {df.client.nunique()} clients")
print("Wrote logo.png (240x80)")

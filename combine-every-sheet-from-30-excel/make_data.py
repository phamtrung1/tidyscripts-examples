"""Creates 30 messy Excel workbooks with several sheets each (fixed seed)."""
import random
from datetime import date, timedelta
from pathlib import Path

from openpyxl import Workbook

random.seed(33)
OUT = Path("workbooks")
OUT.mkdir(exist_ok=True)

HEADERS = [
    ["Date", "Product", "Qty", "Amount"],
    ["Order Date", "Item", "Quantity", "Total"],
    ["date", "product", "qty", "amount"],
]
PRODUCTS = ["Desk", "Chair", "Lamp", "Monitor Arm", "Webcam"]
PRICE = {"Desk": 240, "Chair": 130, "Lamp": 35, "Monitor Arm": 60,
         "Webcam": 45}

total_rows = total_sheets = 0
for n in range(1, 31):
    wb = Workbook()
    wb.remove(wb.active)
    hdr = random.choice(HEADERS)
    sheet_names = random.choice([["Jan", "Feb", "Mar"], ["Q1", "Q2"],
                                 ["North", "South", "East", "West"]])
    grand = 0.0
    for s_name in sheet_names:
        ws = wb.create_sheet(s_name)
        if n % 4 == 0:  # some files carry two title rows above the header
            ws.append([f"Branch {n:02d} sales export"])
            ws.append([])
        ws.append(hdr)
        for _ in range(random.randint(8, 25)):
            p = random.choice(PRODUCTS)
            q = random.randint(1, 6)
            d = date(2025, 1, 1) + timedelta(days=random.randint(0, 89))
            amt = round(q * PRICE[p] * random.uniform(0.9, 1.1), 2)
            ws.append([d, p, q, amt])
            grand += amt
            total_rows += 1
        total_sheets += 1
    sm = wb.create_sheet("Summary")  # a sheet we must NOT import
    sm.append(["Branch total", round(grand, 2)])
    wb.create_sheet("Notes")  # empty sheet
    wb.save(OUT / f"branch_{n:02d}.xlsx")

print(f"Created 30 workbooks in {OUT}/")
print(f"Data sheets: {total_sheets}, plus a Summary and an empty Notes "
      "sheet per file")
print(f"Data rows written: {total_rows}")

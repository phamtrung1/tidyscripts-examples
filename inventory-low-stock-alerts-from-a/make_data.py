"""Create a synthetic inventory workbook (fixed seed) for the demo.

Sheet "Stock": one row per SKU, typed by hand, with the mistakes real
sheets have (a blank count, "n/a", numbers stored as text, a missing
reorder point). Sheet "Sales": units out per SKU per day, 28 days.
"""
import random
from datetime import date, timedelta
from openpyxl import Workbook

random.seed(26)
# sku, item, category, supplier, on_hand, reorder_point, reorder_qty
ROWS = [
    ("PAC-001", "Box S", "Packaging", "BoxCo", 340, 120, 300),
    ("PAC-002", "Box M", "Packaging", "BoxCo", 95, 110, 300),
    ("PAC-003", "Box L", "Packaging", "BoxCo", 0, 60, 150),
    ("PAC-004", "Mailer bag", "Packaging", "BoxCo", 410, 150, 400),
    ("PAC-005", "Bubble wrap", "Packaging", "BoxCo", None, 8, 20),
    ("PAC-006", "Packing tape", "Packaging", "BoxCo", 36, 40, 96),
    ("PAC-007", "Void fill", "Packaging", "BoxCo", 22, 10, 25),
    ("LAB-008", "Shipping label", "Labels", "LabelHub", 2600, 1500, 5000),
    ("LAB-009", "Barcode roll", "Labels", "LabelHub", 12, 10, 24),
    ("LAB-010", "Fragile sticker", "Labels", "LabelHub", "n/a", 200, 500),
    ("CLE-011", "Hand soap", "Cleaning", "CleanPro", 18, 12, 24),
    ("CLE-012", "Paper towel", "Cleaning", "CleanPro", 9, 15, 40),
    ("CLE-013", "Floor cleaner", "Cleaning", "CleanPro", 6, 4, 10),
    ("CLE-014", "Bin liner", "Cleaning", "CleanPro", 0, 30, 100),
    ("CLE-015", "Glass spray", "Cleaning", "CleanPro", "14 ", 5, 12),
    ("OFF-016", "Printer paper", "Office", "DeskDirect", 25, 20, 50),
    ("OFF-017", "Toner black", "Office", "DeskDirect", 2, 3, 6),
    ("OFF-018", "Pens blue", "Office", "DeskDirect", 140, 60, 200),
    ("OFF-019", "Sticky notes", "Office", "DeskDirect", 48, None, 60),
    ("OFF-020", "Stapler pins", "Office", "DeskDirect", 30, 10, 40),
    ("OFF-021", "Notebook A5", "Office", "DeskDirect", 55, 25, 80),
    ("RET-022", "Gift card", "Retail", "ShopSupply", 180, 100, 250),
    ("RET-023", "Tote bag", "Retail", "ShopSupply", 60, 75, 200),
    ("RET-024", "Receipt roll", "Retail", "ShopSupply", "7", 12, 40),
    ("RET-025", "Price gun ink", "Retail", "ShopSupply", 4, 3, 10),
    ("RET-026", "Hanger", "Retail", "ShopSupply", 900, 400, 1000),
    ("RET-027", "Tissue paper", "Retail", "ShopSupply", 0, 50, 200),
]

wb = Workbook()
stock = wb.active
stock.title = "Stock"
stock.append(["sku", "item", "category", "supplier", "on_hand",
              "reorder_point", "reorder_qty"])
sales = wb.create_sheet("Sales")
sales.append(["date", "sku", "qty"])

start = date(2025, 10, 27)
for row in ROWS:
    stock.append(row)
    use = max(1, (row[5] or 24) / 6)          # rough daily usage
    for d in range(28):
        qty = max(0, round(random.gauss(use, use / 3)))
        sales.append([start + timedelta(days=d), row[0], qty])

wb.save("inventory.xlsx")
print(f"Wrote inventory.xlsx: {len(ROWS)} SKUs, "
      f"{sales.max_row - 1} sales lines")
print("Planted: 1 blank count, 1 'n/a', 2 numbers stored as text, "
      "1 missing reorder point")

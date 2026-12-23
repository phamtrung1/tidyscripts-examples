"""Build a synthetic merged-cell sales report, like an ERP export."""
import random
from pathlib import Path

from openpyxl import Workbook
from openpyxl.styles import Alignment, Font

rng = random.Random(61)
TEAM = {
    "North": ["Avery", "Blake", "Casey"],
    "South": ["Drew", "Emery"],
    "East": ["Finley", "Gray", "Harper"],
    "West": ["Indigo", "Jules"],
}
PRICE = {"Desk": 310, "Chair": 185, "Monitor": 240, "Lamp": 45,
         "Dock": 120, "Webcam": 70}

wb = Workbook()
ws = wb.active
ws.title = "Q3 Sales"
ws["A1"] = "Q3 Sales by Region (ERP export)"
ws["A1"].font = Font(bold=True, size=14)
ws["A2"] = "Generated automatically - do not edit"
ws.append([])
ws.append(["Region", "Rep", "Product", "Units", "Revenue"])
for cell in ws[4]:
    cell.font = Font(bold=True)

center = Alignment(vertical="center")
row = 5
for region, reps in TEAM.items():
    region_start = row
    for rep in reps:
        rep_start = row
        for product in rng.sample(sorted(PRICE), rng.randint(2, 4)):
            units = rng.randint(5, 60)
            revenue = round(units * PRICE[product] * rng.uniform(0.9, 1.1), 2)
            if rng.random() < 0.08:
                revenue = None  # a genuinely missing figure
            ws.cell(row, 3, product)
            ws.cell(row, 4, units)
            ws.cell(row, 5, revenue)
            row += 1
        ws.cell(rep_start, 2, rep)
        ws.merge_cells(start_row=rep_start, start_column=2,
                       end_row=row - 1, end_column=2)
        ws.cell(rep_start, 2).alignment = center
    ws.cell(region_start, 1, region)
    ws.merge_cells(start_row=region_start, start_column=1,
                   end_row=row - 1, end_column=1)
    ws.cell(region_start, 1).alignment = center

Path("data").mkdir(exist_ok=True)
wb.save("data/q3_sales_export.xlsx")
n_rows = row - 5
print(f"Wrote data/q3_sales_export.xlsx: {n_rows} data rows")
print(f"Merged ranges: {len(ws.merged_cells.ranges)}")

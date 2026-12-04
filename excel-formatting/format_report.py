from openpyxl import load_workbook
from openpyxl.formatting.rule import CellIsRule, ColorScaleRule
from openpyxl.styles import Alignment, Font, PatternFill

wb = load_workbook("sales_q4_raw.xlsx")
ws = wb.active
last = ws.max_row

for cell in ws[1]:
    cell.font = Font(bold=True, color="FFFFFF")
    cell.fill = PatternFill("solid", fgColor="1B2B44")
    cell.alignment = Alignment(horizontal="center", wrap_text=True)

for col in ("C", "D"):
    for cell in ws[col][1:]:
        cell.number_format = '"$"#,##0'
for cell in ws["E"][1:]:
    cell.number_format = "+0.0%;-0.0%;0.0%"

for column in ws.columns:
    longest = max(len(str(c.value)) for c in column if c.value is not None)
    ws.column_dimensions[column[0].column_letter].width = min(longest + 3, 40)
ws.column_dimensions["C"].width = ws.column_dimensions["D"].width = 14

red = Font(color="C0392B", bold=True)
ws.conditional_formatting.add(f"E2:E{last}",
                              CellIsRule(operator="lessThan", formula=["0"], font=red))
ws.conditional_formatting.add(f"D2:D{last}", ColorScaleRule(
    start_type="min", start_color="FFFFFF", end_type="max", end_color="7BE495"))

ws.freeze_panes = "B2"
ws.auto_filter.ref = ws.dimensions
wb.save("sales_q4_formatted.xlsx")
print(f"Formatted {last - 1} rows -> sales_q4_formatted.xlsx")

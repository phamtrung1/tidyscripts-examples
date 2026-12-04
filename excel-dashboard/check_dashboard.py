from openpyxl import load_workbook
wb = load_workbook("dashboard.xlsx")
ws = wb["Dashboard"]
print("Sheets:", wb.sheetnames)
for r in range(1, 5):
    print(f"  {ws.cell(r, 1).value!s:<10} {ws.cell(r, 2).value!s:<20} format: {ws.cell(r, 2).number_format}")
print("Charts on Dashboard:", [c.title.tx.rich.p[0].r[0].t for c in ws._charts])
print("Data sheet: filter on", wb["Data"].auto_filter.ref, "· frozen at", wb["Data"].freeze_panes)

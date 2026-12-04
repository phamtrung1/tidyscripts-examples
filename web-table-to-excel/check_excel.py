from openpyxl import load_workbook
wb = load_workbook("fuel_sales.xlsx")
ws = wb["Data"]
print("Sheets:", wb.sheetnames, "· Data rows:", ws.max_row - 1)
for row in ws.iter_rows(min_row=1, max_row=4, values_only=True):
    print(row)
print("Cell C2 type in Excel:", type(ws["C2"].value).__name__, "· D2:", type(ws["D2"].value).__name__)

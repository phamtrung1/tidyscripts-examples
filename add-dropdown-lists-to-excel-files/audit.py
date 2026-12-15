import csv

from openpyxl import load_workbook
from openpyxl.styles import PatternFill

wb = load_workbook("tracker_template.xlsx")
ws = wb["Tracker"]
RED = PatternFill("solid", fgColor="FFC7CE")
n_rows = ws.max_row - 1  # read before iterating the validated ranges


def allowed_values(dv):
    f = dv.formula1
    if f.startswith('"'):
        return f.strip('"').split(",")
    sheet, rng = f.lstrip("=").split("!")
    cells = wb[sheet][rng.replace("$", "")]
    return [c[0].value for c in cells]


issues = []
for dv in ws.data_validations.dataValidation:
    if dv.type != "list":
        continue
    ok = set(allowed_values(dv))
    for rng in dv.sqref.ranges:
        for row in ws.iter_rows(min_row=rng.min_row, max_row=rng.max_row,
                                min_col=rng.min_col, max_col=rng.max_col):
            cell = row[0]
            if cell.value is not None and cell.value not in ok:
                cell.fill = RED
                header = ws.cell(row=1, column=cell.column).value
                issues.append([cell.coordinate, header, repr(cell.value)])

wb.save("tracker_checked.xlsx")
with open("issues.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["Cell", "Column", "Value found"])
    w.writerows(issues)

print(f"Checked {n_rows} existing rows against the dropdown lists")
for col in ("Status", "Priority", "Owner"):
    n = sum(1 for i in issues if i[1] == col)
    print(f"  {col}: {n} values not in the list")
print(f"Total flagged: {len(issues)} (highlighted in tracker_checked.xlsx)")

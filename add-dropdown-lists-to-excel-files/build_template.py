from openpyxl import load_workbook
from openpyxl.worksheet.datavalidation import DataValidation

wb = load_workbook("requests.xlsx")
ws = wb["Tracker"]

lists = wb.create_sheet("Lists")
lists["A1"] = "Owner"
for row, name in enumerate(["Ana", "Ben", "Chloe", "Dev"], start=2):
    lists.cell(row=row, column=1, value=name)

LAST = 200  # cover empty rows below the data too


def add_rule(dv, column, title, prompt):
    dv.promptTitle, dv.prompt = title, prompt
    dv.errorTitle, dv.error = "Invalid " + title, prompt
    dv.showInputMessage = dv.showErrorMessage = True
    dv.add(f"{column}2:{column}{LAST}")
    ws.add_data_validation(dv)


add_rule(DataValidation(type="list", allow_blank=True,
         formula1='"Not started,In progress,Blocked,Done"'),
         "C", "Status", "Pick a status from the list.")
add_rule(DataValidation(type="list", allow_blank=True,
         formula1='"High,Medium,Low"'),
         "D", "Priority", "Choose High, Medium or Low.")
add_rule(DataValidation(type="list", allow_blank=True,
         formula1="=Lists!$A$2:$A$5"),
         "E", "Owner", "Pick an owner from the Lists sheet.")
add_rule(DataValidation(type="date", operator="between",
         formula1="DATE(2026,1,1)", formula2="DATE(2026,12,31)"),
         "F", "Due date", "Enter a date in 2026.")
add_rule(DataValidation(type="decimal", operator="between",
         formula1="0", formula2="40"),
         "G", "Hours", "Hours must be between 0 and 40.")

wb.save("tracker_template.xlsx")

check = load_workbook("tracker_template.xlsx")["Tracker"]
rules = check.data_validations.dataValidation
print(f"Saved tracker_template.xlsx with {len(rules)} rules:")
for dv in rules:
    print(f"  {str(dv.sqref):9} {dv.type:8} {dv.formula1}")

import re
from pathlib import Path
import pandas as pd
from openpyxl.styles import Font, PatternFill

def safe_name(name):
    cleaned = re.sub(r'[\\/:*?"<>|]', "-", name)
    return re.sub(r"\s+", "_", cleaned).strip("_.")

orders = pd.read_excel("all_orders_2025.xlsx")
out = Path("by_customer")
out.mkdir(exist_ok=True)

summary = []
for customer, group in orders.groupby("Customer"):
    path = out / f"{safe_name(customer)}_orders_2025.xlsx"
    with pd.ExcelWriter(path, engine="openpyxl") as xl:
        group.to_excel(xl, index=False, sheet_name="Orders")
        ws = xl.sheets["Orders"]
        for cell in ws[1]:
            cell.font = Font(bold=True, color="FFFFFF")
            cell.fill = PatternFill("solid", fgColor="1B2B44")
        last = ws.max_row
        ws.cell(row=last + 1, column=6, value="Total").font = Font(bold=True)
        ws.cell(row=last + 1, column=7, value=f"=SUM(G2:G{last})")
        ws.freeze_panes = "A2"
    summary.append((customer, path.name, len(group), group["Total"].sum()))

for customer, name, n, total in summary:
    print(f"{name:<44} {n:>4} orders  ${total:>10,.2f}")
print(f"Created {len(summary)} files in {out}/")

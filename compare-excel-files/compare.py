import pandas as pd
from openpyxl import load_workbook
from openpyxl.styles import PatternFill

KEY = "SKU"
old = pd.read_excel("price_list_v1.xlsx").set_index(KEY)
new = pd.read_excel("price_list_v2.xlsx").set_index(KEY)

added = new.index.difference(old.index)
removed = old.index.difference(new.index)
common = new.index.intersection(old.index)

changes = []
for sku in common:
    for col in new.columns:
        before, after = old.at[sku, col], new.at[sku, col]
        both_empty = pd.isna(before) and pd.isna(after)
        if before != after and not both_empty:
            changes.append((sku, col, before, after))

for sku, col, before, after in changes:
    print(f"CHANGED {sku} {col}: {before} -> {after}")
print(f"ADDED {list(added)} · REMOVED {list(removed)}")

wb = load_workbook("price_list_v2.xlsx")
ws = wb.active
yellow = PatternFill("solid", fgColor="FFE699")
green = PatternFill("solid", fgColor="C6EFCE")
headers = [c.value for c in ws[1]]
row_of = {ws.cell(r, 1).value: r for r in range(2, ws.max_row + 1)}
for sku, col, _, _ in changes:
    ws.cell(row_of[sku], headers.index(col) + 1).fill = yellow
for sku in added:
    for cell in ws[row_of[sku]]:
        cell.fill = green
wb.save("price_list_v2_highlighted.xlsx")
print("Saved price_list_v2_highlighted.xlsx")

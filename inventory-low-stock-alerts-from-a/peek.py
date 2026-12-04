"""Show what is literally stored in the Stock sheet's number cells."""
from openpyxl import load_workbook

ws = load_workbook("inventory.xlsx")["Stock"]
print(f"Stock sheet: {ws.max_row - 1} SKUs")
print("Cells in on_hand / reorder_point that are not whole numbers:")
for sku, item, _, _, on_hand, rop, _ in ws.iter_rows(min_row=2,
                                                    values_only=True):
    for name, value in [("on_hand", on_hand), ("reorder_point", rop)]:
        if not isinstance(value, int):
            print(f"  {sku}  {item:<16} {name:<14} {value!r}")

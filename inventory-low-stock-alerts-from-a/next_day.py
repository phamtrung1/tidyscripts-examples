"""Simulate the sheet three days later: deliveries in, stock used.

Edits inventory.xlsx in place with openpyxl so the Sales sheet and
the layout stay untouched. Integer maths only, so it is repeatable.
"""
from openpyxl import load_workbook

wb = load_workbook("inventory.xlsx")
ws = wb["Stock"]
received, recounted, used = [], [], 0
for row in ws.iter_rows(min_row=2):
    sku, on_hand, rop, qty = row[0], row[4], row[5], row[6]
    value = on_hand.value
    if value == 0:                              # delivery arrived
        on_hand.value = qty.value
        received.append(sku.value)
    elif value is None or value == "n/a":       # someone recounted
        on_hand.value = (rop.value or 20) * 2
        recounted.append(sku.value)
    else:                                       # three days of use
        count = int(str(value).strip())
        on_hand.value = max(0, count - (rop.value or 20) * 35 // 100)
        used += 1
wb.save("inventory.xlsx")
print(f"Deliveries received: {received}")
print(f"Recounted (blank or n/a before): {recounted}")
print(f"Other SKUs reduced by three days of use: {used}")

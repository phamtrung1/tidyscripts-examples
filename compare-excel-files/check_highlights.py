"""Reads the highlighted workbook back and lists every coloured cell."""
from openpyxl import load_workbook
ws = load_workbook("price_list_v2_highlighted.xlsx").active
for row in ws.iter_rows(min_row=2):
    for cell in row:
        color = cell.fill.fgColor.rgb if cell.fill.fill_type == "solid" else None
        if color:
            label = {"00FFE699": "changed", "00C6EFCE": "added"}.get(color, color)
            print(f"{cell.coordinate:<5} {label:<8} {cell.value}")

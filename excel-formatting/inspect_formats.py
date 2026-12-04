"""Reads the formatted file back and reports what was actually stored."""
from openpyxl import load_workbook
ws = load_workbook("sales_q4_formatted.xlsx").active
c, e = ws["C2"], ws["E2"]
print(f"C2 stored value: {c.value!r}  displayed with format: {c.number_format}")
print(f"E2 stored value: {e.value!r}  displayed with format: {e.number_format}")
print("Column widths:", {k: round(v.width) for k, v in ws.column_dimensions.items()})
print("Header bold/fill:", ws["A1"].font.b, ws["A1"].fill.fgColor.rgb)
print("Freeze panes:", ws.freeze_panes, "· filter:", ws.auto_filter.ref)
rules = [(str(r.sqref), r.rules[0].type) for r in ws.conditional_formatting]
print("Conditional rules:", rules)
neg = [ws[f"A{r}"].value for r in range(2, ws.max_row + 1) if ws[f"E{r}"].value < 0]
print(f"Reps with negative growth (will show red): {neg}")

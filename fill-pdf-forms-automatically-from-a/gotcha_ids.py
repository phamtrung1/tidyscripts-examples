"""Why employee IDs lose their leading zeros, and the one-line fix."""
import pandas as pd
from openpyxl import load_workbook

cell = load_workbook("data/new_hires.xlsx").active["A2"]
df = pd.read_excel("data/new_hires.xlsx")
raw = int(df.loc[0, "Employee ID"])
print(f"Excel shows   : {cell.value:05d}  (cell format {cell.number_format})")
print(f"Cell stores   : {cell.value}")
print(f"pandas reads  : {raw}  (dtype {df['Employee ID'].dtype})")
print(f"Naive text    : {str(raw)!r}   <- leading zeros gone")
print(f"With zfill(5) : {str(raw).zfill(5)!r}")

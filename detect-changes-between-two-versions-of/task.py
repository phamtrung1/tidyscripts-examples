"""Compare two versions of a sheet by key and write a change report."""
import pandas as pd
from openpyxl import load_workbook
from openpyxl.styles import PatternFill

KEY = "sku"
old = pd.read_excel("price_list_v1.xlsx", dtype={KEY: str})
new = pd.read_excel("price_list_v2.xlsx", dtype={KEY: str})

# Naive way: compare row 1 with row 1, row 2 with row 2 ...
n = min(len(old), len(new))
naive = (old.head(n).reset_index(drop=True)
         != new.head(n).reset_index(drop=True)).any(axis=1).sum()
print(f"Naive row-by-row: {naive} of {n} rows look different")

# Clean text so stray spaces do not count as changes
for df in (old, new):
    for col in df.columns:
        if pd.api.types.is_string_dtype(df[col]):
            df[col] = df[col].str.strip()
    assert df[KEY].is_unique, "duplicate keys: pick a better key"

old, new = old.set_index(KEY), new.set_index(KEY)
removed = old.loc[old.index.difference(new.index)]
added = new.loc[new.index.difference(old.index)]
both = old.index.intersection(new.index)

changes = []
for col in old.columns:
    a, b = old.loc[both, col], new.loc[both, col]
    for sku in both[a.ne(b)]:
        changes.append({"sku": sku, "column": col,
                        "old": a[sku], "new": b[sku]})
changes = pd.DataFrame(changes).sort_values(["sku", "column"])

print(f"Key-based compare on '{KEY}':")
print(f"  added rows:    {len(added)}")
print(f"  removed rows:  {len(removed)}")
print(f"  changed cells: {len(changes)} "
      f"in {changes['sku'].nunique()} rows")
print(changes.groupby("column").size().to_string())
print()
print(changes.head(8).to_string(index=False))

with pd.ExcelWriter("changes.xlsx", engine="openpyxl") as xl:
    changes.to_excel(xl, sheet_name="Changed cells", index=False)
    added.to_excel(xl, sheet_name="Added")
    removed.to_excel(xl, sheet_name="Removed")
    new.reset_index().to_excel(xl, sheet_name="New version", index=False)

wb = load_workbook("changes.xlsx")
ws = wb["New version"]
yellow = PatternFill("solid", fgColor="FFF2CC")
cols = {c.value: c.column for c in ws[1]}
rows = {ws.cell(r, 1).value: r for r in range(2, ws.max_row + 1)}
for _, c in changes.iterrows():
    ws.cell(rows[c["sku"]], cols[c["column"]]).fill = yellow
wb.save("changes.xlsx")
print("\nSaved changes.xlsx (4 sheets, changed cells highlighted)")

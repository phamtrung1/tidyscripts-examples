"""Flags likely errors in an expense sheet and writes a review copy."""
import pandas as pd
from openpyxl import load_workbook
from openpyxl.styles import PatternFill

SRC, OUT = "expenses_q3.xlsx", "expenses_q3_review.xlsx"
START, END = pd.Timestamp("2025-07-01"), pd.Timestamp("2025-09-30")

df = pd.read_excel(SRC)
issues = {i: [] for i in df.index}


def flag(mask, reason):
    for i in df.index[mask]:
        issues[i].append(reason)


# 1. rule checks: things that are simply wrong
flag(df["Unit Price"].map(lambda v: isinstance(v, str)),
     "number stored as text")
price = pd.to_numeric(df["Unit Price"], errors="coerce")
flag(df[["Vendor", "Category", "Qty"]].isna().any(axis=1) | price.isna(),
     "missing value")
flag(df.duplicated("Invoice", keep=False), "duplicate invoice")
flag((df["Qty"] * price - df["Total"]).abs() > 0.005, "total != qty x price")
flag(df["Qty"] <= 0, "quantity not positive")
flag(~df["Date"].between(START, END), "date outside Q3")

# 2. outliers: modified z-score per category (median and MAD)
med = price.groupby(df["Category"]).transform("median")
mad = (price - med).abs().groupby(df["Category"]).transform("median")
mod_z = 0.6745 * (price - med) / mad
flag(mod_z.abs() > 3.5, "unusual unit price")

# 3. review copy: original rows, red fill, reasons in a new column
flagged = {i: r for i, r in issues.items() if r}
wb = load_workbook(SRC)
ws = wb["Expenses"]
red = PatternFill("solid", fgColor="FFC7CE")
col = ws.max_column + 1
ws.cell(1, col, "Issues")
for i, reasons in flagged.items():
    ws.cell(i + 2, col, "; ".join(reasons))
    for cell in ws[i + 2]:
        cell.fill = red
ws.auto_filter.ref = ws.dimensions
ws.freeze_panes = "A2"
wb.save(OUT)

print(f"Checked {len(df)} rows, flagged {len(flagged)} for review")
counts = pd.Series([r for rs in flagged.values() for r in rs]).value_counts()
print(counts.to_string(header=False))
print(f"Review copy: {OUT} (the original file is untouched)")

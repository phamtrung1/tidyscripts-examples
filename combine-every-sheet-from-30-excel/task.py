"""Combine every data sheet from every workbook into one master table."""
from pathlib import Path

import pandas as pd

STANDARD = {"date": "date", "order date": "date", "product": "product",
            "item": "product", "qty": "qty", "quantity": "qty",
            "amount": "amount", "total": "amount"}
SKIP = {"summary", "notes"}


def read_sheet(raw):
    """Find the header row (first row containing 'date'), return a frame."""
    for i, row in raw.iterrows():
        if any(str(v).strip().lower() in ("date", "order date") for v in row):
            df = raw.iloc[i + 1:].copy()
            df.columns = [str(c).strip().lower() for c in raw.iloc[i]]
            return df.rename(columns=STANDARD)
    return None


frames, skipped = [], 0
files = sorted(Path("workbooks").glob("*.xlsx"))
for path in files:
    book = pd.read_excel(path, sheet_name=None, header=None)
    for name, raw in book.items():
        if name.lower() in SKIP or raw.empty:
            skipped += 1
            continue
        df = read_sheet(raw)
        df["source_file"] = path.name
        df["sheet"] = name
        frames.append(df[["source_file", "sheet", "date", "product",
                          "qty", "amount"]])

master = pd.concat(frames, ignore_index=True)
master["date"] = pd.to_datetime(master["date"])
master["qty"] = master["qty"].astype(int)
master["amount"] = master["amount"].astype(float)
master.to_excel("master.xlsx", index=False)

print(f"Workbooks read: {len(files)}")
print(f"Sheets combined: {len(frames)}, skipped: {skipped}")
print(f"Master rows: {len(master)}")
print(f"Date range: {master['date'].min():%Y-%m-%d} to "
      f"{master['date'].max():%Y-%m-%d}")
print(f"Total amount: ${master['amount'].sum():,.2f}")

# Reconcile against each workbook's own Summary sheet
bad = 0
for path in files:
    stated = pd.read_excel(path, sheet_name="Summary", header=None)[1][0]
    mine = master.loc[master["source_file"] == path.name, "amount"].sum()
    if abs(stated - mine) > 0.01:
        bad += 1
print(f"Workbooks matching their Summary total: {len(files) - bad}/"
      f"{len(files)}")
print(master.groupby("product")["amount"].sum().round(0)
      .sort_values(ascending=False).to_string())

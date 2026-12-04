"""Turn every kind of date in invoices.xlsx into one real Excel date."""
import csv
from datetime import date, datetime, timedelta

from openpyxl import load_workbook

ORIGIN = date(1899, 12, 30)
TEXT_FORMATS = ["%Y-%m-%d", "%m/%d/%Y", "%d-%b-%Y", "%B %d, %Y"]


def fix(value):
    """Return (date or None, how it was handled)."""
    if isinstance(value, datetime):
        return value.date(), "already a date"
    if isinstance(value, (int, float)):
        return ORIGIN + timedelta(days=int(value)), "serial number"
    text = (value or "").strip()
    for fmt in TEXT_FORMATS:
        try:
            return datetime.strptime(text, fmt).date(), "text parsed"
        except ValueError:
            pass
    return None, "needs review"


def ambiguous(text):
    """True for a/b/yyyy where both parts could be a month."""
    parts = str(text).strip().split("/")
    if len(parts) != 3:
        return False
    a, b = int(parts[0]), int(parts[1])
    return a <= 12 and b <= 12 and a != b


wb = load_workbook("invoices.xlsx")
ws = wb["Invoices"]
fixed = {}
how = {}
amb = 0
review = []
for row in range(2, ws.max_row + 1):
    cell = ws.cell(row=row, column=4)
    raw = cell.value
    d, kind = fix(raw)
    how[kind] = how.get(kind, 0) + 1
    if isinstance(raw, str) and ambiguous(raw):
        amb += 1
    inv = ws.cell(row=row, column=1).value
    if d is None:
        review.append(repr(raw))
        cell.value = None
    else:
        cell.value = datetime(d.year, d.month, d.day)
        cell.number_format = "yyyy-mm-dd"
    fixed[inv] = d
ws.column_dimensions["D"].width = 14
wb.save("invoices_fixed.xlsx")

print("Handled by rule:")
for k in ["already a date", "serial number", "text parsed", "needs review"]:
    print("  " + k.ljust(15) + str(how.get(k, 0)).rjust(4))
print("Slash dates that day-first would read differently:", amb)
print("Left blank for a human:", review[:5])

with open("answer_key.csv") as f:
    key = list(csv.DictReader(f))
ok = 0
for r in key:
    want = date.fromisoformat(r["true_date"]) if r["true_date"] else None
    ok += fixed[r["invoice"]] == want
print("Matches the answer key:", ok, "of", len(key))
dates = [d for d in fixed.values() if d]
print("Date range:", min(dates), "to", max(dates))

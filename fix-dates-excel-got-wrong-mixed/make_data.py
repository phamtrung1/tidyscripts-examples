"""Create invoices.xlsx whose Date column is a mess, plus a hidden answer key."""
import csv
import random
from collections import Counter
from datetime import date, datetime, timedelta

from openpyxl import Workbook

random.seed(35)
N = 200
START = date(2024, 1, 1)
EXCEL_ORIGIN = date(1899, 12, 30)  # day zero of Excel's 1900 date system

KINDS = ["real date", "serial number", "iso text", "us slash text",
         "dd-Mon-yyyy text", "long text", "junk"]
WEIGHTS = [25, 20, 15, 15, 10, 8, 7]
JUNK = ["TBD", "n/a", "", "pending", "??"]


def render(kind, d):
    if kind == "real date":
        return datetime(d.year, d.month, d.day)
    if kind == "serial number":
        return (d - EXCEL_ORIGIN).days
    if kind == "iso text":
        return d.strftime("%Y-%m-%d")
    if kind == "us slash text":
        return str(d.month) + "/" + str(d.day) + "/" + str(d.year)
    if kind == "dd-Mon-yyyy text":
        return d.strftime("%d-%b-%Y")
    if kind == "long text":
        return d.strftime("%B") + " " + str(d.day) + ", " + str(d.year)
    return random.choice(JUNK)


wb = Workbook()
ws = wb.active
ws.title = "Invoices"
ws.append(["invoice", "customer", "amount", "date"])
truth = []
kinds = Counter()
for i in range(N):
    kind = random.choices(KINDS, WEIGHTS)[0]
    d = START + timedelta(days=random.randint(0, 540))
    cell = render(kind, d)
    inv = "INV-" + str(1000 + i)
    cust = random.choice(["Acme", "Birch Ltd", "Corvid", "Delta Co"])
    ws.append([inv, cust, round(random.uniform(80, 2400), 2), cell])
    if isinstance(cell, datetime):
        ws.cell(row=i + 2, column=4).number_format = "yyyy-mm-dd"
    truth.append([inv, kind, "" if kind == "junk" else d])
    kinds[kind] += 1
wb.save("invoices.xlsx")

with open("answer_key.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["invoice", "kind", "true_date"])
    w.writerows(truth)

print("Wrote invoices.xlsx with", N, "rows")
for k in KINDS:
    print("  " + k.ljust(18) + str(kinds[k]).rjust(4))

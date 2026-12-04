"""Creates 3 months of synthetic bank and credit card CSV exports.

Two layouts on purpose, like real banks:
  checking: Date (MM/DD/YYYY), Description, Amount (negative = money out)
  card:     Trans. Date (YYYY-MM-DD), Description, Debit, Credit
"""
import csv
import random
from datetime import date
from pathlib import Path

random.seed(21)
OUT = Path("bank")
OUT.mkdir(exist_ok=True)
MONTHS = [(2026, 8), (2026, 9), (2026, 10)]


def num():
    return random.randint(100, 9999)


# (description builder, min $, max $, how many per month)
CARD = [
    (lambda: f"SQ *BLUE BOTTLE COFFEE {num()}", 4, 9, (6, 10)),
    (lambda: f"TRADER JOE'S #{num()}", 35, 120, (3, 5)),
    (lambda: f"WHOLE FOODS MKT #{num()}", 40, 150, (2, 3)),
    (lambda: f"SAFEWAY #{num()}", 20, 90, (1, 3)),
    (lambda: f"SQ *DOWNTOWN FARMERS MKT {num()}", 15, 45, (2, 3)),
    (lambda: f"SHELL OIL {num()}", 35, 70, (2, 3)),
    (lambda: f"CHEVRON {num()}", 35, 70, (1, 2)),
    (lambda: "UBER *TRIP HELP.UBER.COM", 12, 38, (2, 4)),
    (lambda: "UBER *EATS HELP.UBER.COM", 18, 45, (2, 3)),
    (lambda: f"APPLEBEES {num()}", 30, 70, (1, 1)),
    (lambda: "APPLE.COM/BILL", 9.99, 9.99, (1, 1)),
    (lambda: "NETFLIX.COM", 15.49, 15.49, (1, 1)),
    (lambda: "SPOTIFY USA", 11.99, 11.99, (1, 1)),
    (lambda: "ADOBE *CREATIVE CLD", 59.99, 59.99, (1, 1)),
    (lambda: "GITHUB INC", 4, 4, (1, 1)),
    (lambda: "ZOOM.US 888-799-9666", 15.99, 15.99, (1, 1)),
    (lambda: "NOTION LABS INC", 10, 10, (1, 1)),
    (lambda: "WEWORK MEMBERSHIP", 350, 350, (1, 1)),
    (lambda: "PAYPAL *KJSTUDIO", 400, 700, (1, 1)),
    (lambda: f"AMZN MKTP US*{num()}", 12, 90, (3, 5)),
    (lambda: f"CVS/PHARMACY #{num()}", 8, 40, (1, 2)),
]
CHECKING = [
    (lambda: f"STRIPE TRANSFER ST-{num()}", -4200, -1800, (2, 3)),
    (lambda: "ACME CORP PAYROLL", -2950, -2950, (2, 2)),
    (lambda: "ONLINE PMT OAKVIEW PROPERTIES", 1850, 1850, (1, 1)),
    (lambda: "PG&E WEB ONLINE", 80, 160, (1, 1)),
    (lambda: "COMCAST CABLE COMM", 79.99, 79.99, (1, 1)),
    (lambda: f"TRANSFER TO SAV XXXX{num()}", 300, 300, (1, 1)),
    (lambda: f"ATM WITHDRAWAL {num()} MAIN ST", 60, 200, (1, 2)),
    (lambda: f"CHECK {num()}", 50, 400, (1, 1)),
    (lambda: f"VENMO PAYMENT {num()}", 15, 120, (1, 2)),
]


def rows_for(spec, y, m):
    out = []
    for make, lo, hi, (a, b) in spec:
        for _ in range(random.randint(a, b)):
            day = date(y, m, random.randint(1, 28))
            out.append([day, make(), round(random.uniform(lo, hi), 2)])
    return out


total = 0
for y, m in MONTHS:
    card = rows_for(CARD, y, m)
    if m == 9:
        card.append([date(y, m, 18), "DELTA AIR 0062384719", 412.60])
        card.append([date(y, m, 22), f"AMZN MKTP US*{num()}", -34.99])
    pay = round(sum(r[2] for r in card) * 0.8, 2)   # pay most of the bill
    card.append([date(y, m, 25), "PAYMENT THANK YOU", -pay])
    chk = rows_for(CHECKING, y, m)
    chk.append([date(y, m, 25), "CITI CARD AUTOPAY", pay])

    with open(OUT / f"card_{y}_{m:02d}.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["Trans. Date", "Description", "Debit", "Credit"])
        for d, desc, amt in sorted(card, key=lambda r: r[0]):
            cell = f"{abs(amt):.2f}"
            debit, credit = (cell, "") if amt > 0 else ("", cell)
            w.writerow([d.isoformat(), desc, debit, credit])
    with open(OUT / f"checking_{y}_{m:02d}.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["Date", "Description", "Amount"])
        for d, desc, amt in sorted(chk, key=lambda r: r[0]):
            w.writerow([d.strftime("%m/%d/%Y"), desc, f"{-amt:.2f}"])
    total += len(card) + len(chk)

print(f"Wrote {len(MONTHS) * 2} CSV exports to bank/ ({total} transactions)")

import csv
import random
from datetime import date, timedelta

random.seed(42)
start = date(2026, 10, 1)
payees = ["Office Depot", "City Utilities", "Northwind Supplies", "Contoso Cloud", "Fabrikam Freight",
          "Lakeside Catering", "Metro Telecom", "Acme Insurance", "Client payment", "Client payment"]

ledger, bank = [], []
for i in range(36):
    d = start + timedelta(days=random.randint(0, 29))
    payee = random.choice(payees)
    cents = random.randint(2500, 480000)
    amount = cents if payee == "Client payment" else -cents
    ref = f"L{1001 + i}"
    ledger.append([d, ref, payee, amount])
    bank.append([d + timedelta(days=random.choice([0, 0, 0, 1, 2])), payee.upper(), amount])

# Real-world differences the script has to find
bank.append([date(2026, 10, 31), "MONTHLY SERVICE FEE", -1500])            # fee the books don't know about
bank.append([date(2026, 10, 15), "INTEREST PAID", 312])                    # interest the books don't know about
ledger.append([date(2026, 10, 29), "L1037", "Check #2214 Lakeside Catering", -86000])  # check not cleared yet
typo = ledger[7]
typo[3] = -125400 if typo[3] < 0 else 125400                              # typed 1,254.00 ...
bank[7][2] = -124500 if bank[7][2] < 0 else 124500                         # ... bank says 1,245.00
ledger.append(list(ledger[12][:1]) + ["L1038"] + ledger[12][2:])           # same invoice entered twice

def money(c):
    s = f"{abs(c) / 100:,.2f}"
    return f"({s})" if c < 0 else s                                       # bank style: (1,234.56)

random.shuffle(bank)
with open("bank_statement.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["Date", "Description", "Amount"])
    for d, desc, c in sorted(bank):
        w.writerow([d.strftime("%m/%d/%Y"), desc, money(c)])
with open("ledger.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["Date", "Ref", "Payee", "Amount"])
    for d, ref, payee, c in sorted(ledger, key=lambda r: (r[0], r[1])):
        w.writerow([d.isoformat(), ref, payee, f"{c / 100:.2f}"])
print(f"Wrote bank_statement.csv ({len(bank)} lines) and ledger.csv ({len(ledger)} entries)")

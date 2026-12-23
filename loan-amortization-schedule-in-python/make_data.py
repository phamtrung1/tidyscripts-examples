"""Create a small synthetic loan book (fixed seed) for the demo."""
import csv
import random

random.seed(76)
KINDS = ["Car loan", "Equipment loan", "Home loan", "Personal loan"]
TERMS = {"Car loan": 60, "Equipment loan": 36,
         "Home loan": 360, "Personal loan": 24}

rows = []
for i, kind in enumerate(KINDS, start=1):
    principal = random.randrange(8, 40) * 1000
    if kind == "Home loan":
        principal = random.randrange(150, 400, 10) * 1000
    rate = round(random.uniform(4.5, 9.5), 2)
    rows.append([f"L{i:02d}", kind, principal, rate, TERMS[kind]])

with open("loans.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["loan_id", "kind", "principal", "annual_rate_pct", "months"])
    w.writerows(rows)

print(f"Wrote loans.csv with {len(rows)} loans")
for r in rows:
    print(f"  {r[0]}  {r[1]:<15} ${r[2]:>9,}  {r[3]:.2f}%  {r[4]} months")

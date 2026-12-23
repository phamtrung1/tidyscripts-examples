"""Build amortization schedules and check them against Excel's PMT."""
import json
from decimal import Decimal, ROUND_HALF_UP

import pandas as pd
from openpyxl import Workbook, load_workbook


def pmt(rate, nper, pv):
    """Excel PMT: payment per period (negative = money you pay out)."""
    if rate == 0:
        return -pv / nper
    return -pv * rate / (1 - (1 + rate) ** -nper)


def cents(x):
    return Decimal(str(x)).quantize(Decimal("0.01"), ROUND_HALF_UP)


def schedule(principal, annual_pct, months, extra=0):
    rate = Decimal(str(annual_pct)) / 100 / 12
    pay = cents(-pmt(float(rate), months, principal))
    bal, rows, n = Decimal(int(principal)), [], 0
    while bal > 0:
        n += 1
        interest = cents(bal * rate)
        due = min(pay + Decimal(extra), bal + interest)
        if n == months:  # last payment absorbs the rounding residue
            due = bal + interest
        princ = due - interest
        bal -= princ
        rows.append((n, float(due), float(interest), float(princ),
                     float(bal)))
    cols = ["month", "payment", "interest", "principal", "balance"]
    return pd.DataFrame(rows, columns=cols), float(pay)


loans = pd.read_csv("loans.csv")
print("1) Our PMT vs the worked example in Excel's documentation")
print(f"   PMT(8%/12, 10, 10000) = {pmt(0.08 / 12, 10, 10000):.2f}")

print("\n2) Schedules for all loans")
pays, books = [], {}
for _, ln in loans.iterrows():
    df, pay = schedule(ln.principal, ln.annual_rate_pct, ln.months)
    books[ln.loan_id] = df
    pays.append(pay)
    total_int = round(df.interest.sum(), 2)
    last_diff = df.payment.iloc[-1] - pay
    print(f"   {ln.loan_id} pay ${pay:>8,.2f}  "
          f"interest ${total_int:>10,.2f}  "
          f"last {last_diff:+.2f}  end {df.balance.iloc[-1]:.2f}")
    exact = -pmt(ln.annual_rate_pct / 1200, ln.months, ln.principal)
    assert abs(pay - exact) < 0.005
    assert df.balance.iloc[-1] == 0

main = loans.iloc[0]
df = books[main.loan_id]
print(f"\n3) Check: {main.loan_id} principal repaid equals the loan?")
print(f"   sum of principal = {df.principal.sum():,.2f} "
      f"vs ${main.principal:,.2f}")

print("\n4) Excel formulas next to the Python numbers")
wb = Workbook()
ws = wb.active
ws.title = "Check"
ws.append(["loan_id", "principal", "rate", "months", "Excel PMT", "Python"])
for i, (_, ln) in enumerate(loans.iterrows(), start=2):
    ws.append([ln.loan_id, int(ln.principal), ln.annual_rate_pct / 100,
               int(ln.months), f"=-PMT(C{i}/12,D{i},B{i})", pays[i - 2]])
wb.save("loan_check.xlsx")
formula = load_workbook("loan_check.xlsx")["Check"]["E2"].value
print(f"   saved loan_check.xlsx, cell E2 holds {formula}")
print("   Excel calculates it when opened; openpyxl does not.")

print("\n5) What does an extra $100 a month change?")
base, _ = schedule(main.principal, main.annual_rate_pct, main.months)
fast, _ = schedule(main.principal, main.annual_rate_pct, main.months, 100)
print(f"   months: {len(base)} -> {len(fast)}")
print(f"   interest: ${base.interest.sum():,.2f} -> "
      f"${fast.interest.sum():,.2f}")
print(f"   saved: ${base.interest.sum() - fast.interest.sum():,.2f}")

with pd.ExcelWriter("amortization.xlsx") as xw:
    for key, book in books.items():
        book.to_excel(xw, sheet_name=key, index=False)
yearly = df[df.month % 12 == 0]
data = [{"label": f"Year {m // 12}", "value": round(b)}
        for m, b in zip(yearly.month, yearly.balance)]
with open("bars_balance.json", "w") as f:
    json.dump(data, f)
df.head(6).to_csv("schedule_preview.csv", index=False, float_format="%.2f")
print("\nSaved amortization.xlsx with one sheet per loan")

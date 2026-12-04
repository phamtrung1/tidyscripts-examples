import pandas as pd
from reconcile import bank_only, book_only

print("POSSIBLE TYPOS (same date window, same digits in a different order)")
for _, b in bank_only.iterrows():
    for _, l in book_only.iterrows():
        close = abs((l["Date"] - b["Date"]).days) <= 3
        same_digits = sorted(str(abs(b["Cents"]))) == sorted(str(abs(l["Cents"])))
        if close and same_digits and b["Cents"] != l["Cents"]:
            diff = abs(b["Cents"] - l["Cents"]) / 100
            print(f"  bank {b['Amount']:>12}  vs  {l['Ref']} {l['Amount']:>10}"
                  f"  diff {diff:,.2f} (divisible by 9: {diff * 100 % 9 == 0})")

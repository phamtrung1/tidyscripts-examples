"""Run the matcher and write a three-sheet Excel workbook for the clerk."""
import pandas as pd
from matcher import match_payments

inv = pd.read_csv("invoices.csv")
pay = pd.read_csv("payments.csv")
res = pd.DataFrame(match_payments(inv, pay, threshold=0.8))

print(f"Payments: {len(pay)}   Open invoices: {len(inv)}")
print(res.groupby(["status", "method"]).size().to_string())

ok = res[res["status"] == "matched"]
print(f"\nAuto-matched: {len(ok)} payments, ${ok['amount'].sum():,.2f}")
print("\nNeeds a human:")
for r in res[res["status"] != "matched"].itertuples():
    print(f"  {r.payment_id} {r.payer[:18]:<18} ${r.amount:>8,.2f}  {r.note}")

left = inv[~inv["invoice_no"].isin(ok["invoice_no"])]
print(f"\nStill open: {len(left)} invoices, ${left['amount'].sum():,.2f}")

with pd.ExcelWriter("matches.xlsx", engine="openpyxl") as xl:
    todo = res[res["status"] != "matched"]
    for name, df in [("Matched", ok), ("Review", todo), ("Still open", left)]:
        df.to_excel(xl, sheet_name=name, index=False)
        xl.sheets[name].freeze_panes = "A2"
print("Saved matches.xlsx")

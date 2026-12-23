"""Score the matcher against the planted answers and sweep the threshold."""
import json
import pandas as pd
from matcher import match_payments, similarity

inv = pd.read_csv("invoices.csv")
pay = pd.read_csv("payments.csv")
truth = pd.read_csv("truth.csv", keep_default_na=False)
want = dict(zip(truth["payment_id"], truth["invoice_no"]))

print("threshold  matched  wrong  to review")
rows = []
for t in (0.5, 0.7, 0.8, 0.9, 0.95):
    res = pd.DataFrame(match_payments(inv, pay, threshold=t))
    ok = res[res["status"] == "matched"]
    wrong = sum(want[r.payment_id] != r.invoice_no for r in ok.itertuples())
    print(f"{t:>9}  {len(ok):>7}  {wrong:>5}  {len(res) - len(ok):>9}")
    rows.append({"label": f"threshold {t}", "value": len(ok)})
json.dump(rows, open("bars_threshold.json", "w"))

print("\nName similarity examples:")
for a, b in [("NORTHWIND TRADERS LIMITED", "Northwind Traders Ltd"),
             ("Harlow and Finch Accountants", "Harlow & Finch Accountants"),
             ("Maple Ridge", "Maple Ridge Hardware"),
             ("Summit Roofing Co", "Silverline Cycles")]:
    print(f"  {similarity(a, b):.2f}  {a} | {b}")

res = pd.DataFrame(match_payments(inv, pay))
res.head(6)[["payment_id", "payer", "invoice_no", "method", "status"]
            ].to_csv("preview.csv", index=False)

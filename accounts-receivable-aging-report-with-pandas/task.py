import pandas as pd

AS_OF = pd.Timestamp("2025-06-30")
LABELS = ["Current", "1-30", "31-60", "61-90", "90+"]

inv = pd.read_csv("invoices.csv", parse_dates=["invoice_date", "due_date"])
inv["balance"] = (inv["amount"] - inv["paid"]).round(2)
open_inv = inv[inv["balance"] > 0].copy()
print(f"{len(inv)} invoices, {len(open_inv)} with a balance")

open_inv["days_late"] = (AS_OF - open_inv["due_date"]).dt.days
open_inv["bucket"] = pd.cut(open_inv["days_late"],
                            bins=[-10000, 0, 30, 60, 90, 10000],
                            labels=LABELS)

by_bucket = (open_inv.groupby("bucket", observed=False)["balance"]
             .sum().reindex(LABELS))
aging = open_inv.pivot_table(index="customer", columns="bucket",
                             values="balance", aggfunc="sum",
                             observed=False, fill_value=0)[LABELS]
aging["Total"] = aging.sum(axis=1)
aging = aging.sort_values("Total", ascending=False)

with pd.ExcelWriter("ar_aging.xlsx", engine="openpyxl") as xl:
    aging.round(2).to_excel(xl, sheet_name="Aging")
    open_inv.sort_values("days_late", ascending=False).to_excel(
        xl, sheet_name="Open invoices", index=False)
    for ws in xl.book.worksheets:
        ws.freeze_panes = "B2"
        for col in ws.columns:
            ws.column_dimensions[col[0].column_letter].width = 15

total = by_bucket.sum()
print(f"Total outstanding: ${total:,.2f}")
for label, value in by_bucket.items():
    print(f"  {label:<8}${value:>10,.2f}  {value / total:5.1%}")
over90 = open_inv[open_inv["days_late"] > 90]
print(f"Invoices over 90 days late: {len(over90)}")
print("Saved ar_aging.xlsx")

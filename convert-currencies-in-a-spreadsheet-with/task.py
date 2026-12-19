"""Convert every order to USD with a monthly rates table, then report."""
import pandas as pd

sales = pd.read_csv("sales.csv", parse_dates=["date"])
rates = pd.read_csv("rates.csv")

sales["currency"] = sales["currency"].str.strip().str.upper()
sales["month"] = sales["date"].dt.strftime("%Y-%m")

merged = sales.merge(rates, on=["month", "currency"], how="left",
                     validate="many_to_one", indicator=True)
missing = merged[merged["_merge"] == "left_only"]
ok = merged[merged["_merge"] == "both"].copy()
ok["amount_usd"] = (ok["amount"] * ok["usd_per_unit"]).round(2)

print(f"Orders: {len(sales)}  converted: {len(ok)}  no rate: {len(missing)}")
print("No rate for:", ", ".join(sorted(missing["currency"].unique())))

by_cur = ok.groupby("currency").agg(orders=("order_id", "count"),
                                    local=("amount", "sum"),
                                    usd=("amount_usd", "sum")).round(0)
by_region = ok.groupby("region")["amount_usd"].sum().round(0)
by_region = by_region.sort_values(ascending=False)
print(by_cur.to_string())
print("Total USD:", f"{ok['amount_usd'].sum():,.2f}")

# What a single flat rate (the June one) would have said instead
june = rates[rates["month"] == "2026-06"].set_index("currency")["usd_per_unit"]
flat = (ok["amount"] * ok["currency"].map(june)).sum()
print(f"Flat June rate total: {flat:,.2f}  "
      f"(diff {flat - ok['amount_usd'].sum():+,.2f})")

with pd.ExcelWriter("sales_usd.xlsx", engine="openpyxl") as xw:
    cols = ["order_id", "date", "region", "currency", "amount",
            "usd_per_unit", "amount_usd"]
    ok[cols].to_excel(xw, sheet_name="Orders", index=False)
    by_region.to_frame().to_excel(xw, sheet_name="By region")
    missing[["order_id", "date", "currency", "amount"]].to_excel(
        xw, sheet_name="Needs rate", index=False)
    rates.to_excel(xw, sheet_name="Rates", index=False)
    for ws in xw.book.worksheets:
        ws.freeze_panes = "A2"
        for col in ws.columns:
            ws.column_dimensions[col[0].column_letter].width = 14
print("Wrote sales_usd.xlsx:", ", ".join(xw.book.sheetnames))

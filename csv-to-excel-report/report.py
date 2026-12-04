from pathlib import Path
import pandas as pd

COLUMNS = {
    "order date": "date", "date": "date", "region": "region",
    "product": "product", "product name": "product",
    "qty": "qty", "quantity": "qty",
    "amount": "amount", "total ($)": "amount",
}

frames = []
for path in sorted(Path("data").glob("sales_*.csv")):
    df = pd.read_csv(path)
    df.columns = [COLUMNS[c.strip().lower()] for c in df.columns]
    df["source_file"] = path.name
    frames.append(df)

sales = pd.concat(frames, ignore_index=True)
print(f"Loaded {len(frames)} files, {len(sales)} raw rows")

sales = sales.dropna(how="all", subset=["date", "region", "product"])
sales["region"] = sales["region"].str.strip().str.title()
sales["amount"] = (sales["amount"].astype(str)
                   .str.replace(r"[$,]", "", regex=True).astype(float))
sales["date"] = pd.to_datetime(sales["date"], format="mixed")
before = len(sales)
key = ["date", "region", "product", "qty", "amount"]
sales = sales.drop_duplicates(subset=key)
print(f"Removed {before - len(sales)} duplicate rows, {len(sales)} clean rows")

sales["month"] = sales["date"].dt.to_period("M").astype(str)
by_region = sales.pivot_table(index="month", columns="region",
                              values="amount", aggfunc="sum").round(2)
by_product = (sales.groupby("product")["amount"].sum()
              .sort_values(ascending=False).round(2))

with pd.ExcelWriter("sales_report_2025.xlsx", engine="openpyxl") as xl:
    by_region.to_excel(xl, sheet_name="By month & region")
    by_product.to_excel(xl, sheet_name="By product")
    sales.to_excel(xl, sheet_name="Clean data", index=False)
    for ws in xl.book.worksheets:
        ws.freeze_panes = "B2"
        for col in ws.columns:
            ws.column_dimensions[col[0].column_letter].width = 16

print(f"Total revenue: ${sales['amount'].sum():,.2f}")
print(by_product.to_string())
print("Saved sales_report_2025.xlsx")

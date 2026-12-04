import pandas as pd

from expenses import apply_rules, load_exports, merchant_key

tx, n_files = load_exports("bank")
rules = pd.read_csv("rules.csv")
print(f"Loaded {n_files} files: {len(tx)} transactions, "
      f"{tx['description'].nunique()} unique descriptions")

tx = apply_rules(tx, rules)
done = tx["category"].notna()
print(f"{len(rules)} rules categorized {done.sum()} of {len(tx)} "
      f"({done.mean():.1%})")

todo = tx[~done].copy()
todo["merchant"] = todo["description"].map(merchant_key)
if len(todo):
    print(f"\nUncategorized: {len(todo)} rows. Most common:")
    for name, n in todo["merchant"].value_counts().head(6).items():
        print(f"  {n:>2} x {name}")

tx["category"] = tx["category"].fillna("Uncategorized")
tx["group"] = tx["group"].fillna("Unknown")
tx["month"] = tx["date"].dt.strftime("%Y-%m")
spend = tx[~tx["group"].isin(["Transfer", "Income"])].copy()
spend["spent"] = -spend["amount"]          # refunds reduce spending
money_out = -tx.loc[tx["amount"] < 0, "amount"].sum()
print(f"\nAll money out, both accounts: {money_out:>10,.2f}")
print(f"Real spending (no transfers): {spend['spent'].sum():>10,.2f}")

by_cat = spend.groupby("category")["spent"].sum()
print("\nSpending by category, Aug-Oct 2026:")
for cat, total in by_cat.sort_values(ascending=False).items():
    print(f"  {cat:<14}{total:>10,.2f}")
groups = spend.groupby("group")["spent"].sum()
print("By group:", ", ".join(f"{g} {v:,.2f}" for g, v in groups.items()))
income = tx.loc[tx["group"] == "Income", "amount"].sum()
print(f"Income: {income:,.2f}")

pivot = spend.pivot_table(index="category", columns="month",
                          values="spent", aggfunc="sum", fill_value=0)
pivot["Total"] = pivot.sum(axis=1)
pivot = pivot.sort_values("Total", ascending=False).round(2)
tx["date"] = tx["date"].dt.date
todo["date"] = todo["date"].dt.date
with pd.ExcelWriter("expenses_2026.xlsx", engine="openpyxl") as xl:
    pivot.to_excel(xl, sheet_name="By month")
    tx.drop(columns="month").to_excel(xl, sheet_name="Transactions",
                                      index=False)
    todo.to_excel(xl, sheet_name="To review", index=False)
    for ws in xl.book.worksheets:
        ws.freeze_panes = "B2"
        for col in ws.columns:
            ws.column_dimensions[col[0].column_letter].width = 14
        if ws.title != "By month":
            ws.column_dimensions["C"].width = 34
    sheets = len(xl.book.worksheets)
print(f"\nSaved expenses_2026.xlsx ({sheets} sheets)")

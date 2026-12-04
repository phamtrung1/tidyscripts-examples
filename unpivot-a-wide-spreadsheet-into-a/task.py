import pandas as pd

wide = pd.read_excel("wide_sales.xlsx", header=2)
print("Wide shape:", wide.shape)
print(wide.iloc[:3, :6].to_string(index=False))

wide = wide[wide["Store"] != "Total"].drop(columns="Total")
months = [c for c in wide.columns if c not in ("Store", "Region")]

tidy = wide.melt(id_vars=["Store", "Region"], value_vars=months,
                 var_name="Month", value_name="Sales")
print("\nTidy shape:", tidy.shape)
print(tidy.head(4).to_string(index=False))

bad = tidy[pd.to_numeric(tidy["Sales"], errors="coerce").isna()]
print("\nCells that are not numbers:")
print(bad.to_string(index=False))

tidy["Sales"] = pd.to_numeric(tidy["Sales"], errors="coerce")
tidy["Month"] = pd.Categorical(tidy["Month"], categories=months,
                               ordered=True)
tidy = tidy.sort_values(["Store", "Month"]).reset_index(drop=True)

check = wide[months].apply(pd.to_numeric, errors="coerce").sum().sum()
print(f"\nWide grand total: {check:,.0f}")
print(f"Tidy grand total: {tidy['Sales'].sum():,.0f}")

by_region = tidy.groupby("Region")["Sales"].sum().sort_values()
print("\nSales by region:")
print(by_region.map("{:,.0f}".format).to_string())

back = tidy.pivot(index="Store", columns="Month", values="Sales")
print("\nPivot back to wide:", back.shape)

tidy.to_csv("tidy_sales.csv", index=False)
print("Saved tidy_sales.csv")

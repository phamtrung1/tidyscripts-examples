import pandas as pd

orders = pd.read_csv("orders.csv")
customers = pd.read_excel("customers.xlsx")

orders["CustomerID"] = orders["CustomerID"].str.strip().str.upper()
customers["CustomerID"] = customers["CustomerID"].str.strip().str.upper()

customers = (customers.sort_values("Updated")
             .drop_duplicates("CustomerID", keep="last"))

merged = orders.merge(customers, on="CustomerID", how="left",
                      validate="many_to_one", indicator=True)

unmatched = merged[merged["_merge"] == "left_only"]
print(f"Orders in: {len(orders)} · rows out: {len(merged)}")
print(f"Total before: ${orders['Amount'].sum():,.2f}"
      f" · after: ${merged['Amount'].sum():,.2f}")
print(f"Unmatched orders: {len(unmatched)} ->",
      sorted(unmatched["CustomerID"].unique()))
print(merged.groupby("Region")["Amount"].sum().round(2).to_string())
merged.drop(columns="_merge").to_excel("orders_with_customers.xlsx", index=False)

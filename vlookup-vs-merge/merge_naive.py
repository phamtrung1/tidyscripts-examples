import pandas as pd
orders = pd.read_csv("orders.csv")
customers = pd.read_excel("customers.xlsx")
merged = orders.merge(customers, on="CustomerID", how="left")
print(f"Orders in: {len(orders)} · rows out: {len(merged)}")
print(f"Total before: ${orders['Amount'].sum():,.2f} · after: ${merged['Amount'].sum():,.2f}")
print(f"Rows with no customer found: {merged['Name'].isna().sum()}")

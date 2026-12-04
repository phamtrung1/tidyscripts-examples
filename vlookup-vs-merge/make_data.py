"""Orders export + customer master list, with the problems real lookups hit (synthetic, fixed seed)."""
import random
import pandas as pd

random.seed(21)
customers = pd.DataFrame({
    "CustomerID": ["C-101", "C-102", "C-103", "C-104", "C-105", "C-104"],
    "Name": ["Northwind Supplies", "Blue Harbor Cafe", "Kestrel Studio", "Summit Dental", "Riverbend Books", "Summit Dental"],
    "Region": ["North", "South", "East", "North", "West", "West"],
    "Updated": ["2025-01-10", "2025-02-02", "2025-01-15", "2024-06-30", "2025-03-01", "2025-04-18"],
})
ids = ["C-101", "C-102", "C-103", "C-104", "C-105"]
rows = []
for i in range(300):
    cid = random.choice(ids)
    if i % 37 == 0:
        cid = cid.lower() + " "          # typed by hand: lowercase + trailing space
    if i % 61 == 0:
        cid = "C-199"                    # customer missing from the master list
    rows.append({"OrderID": f"SO-{5000 + i}", "CustomerID": cid, "Amount": round(random.uniform(20, 900), 2)})
orders = pd.DataFrame(rows)
customers.to_excel("customers.xlsx", index=False)
orders.to_csv("orders.csv", index=False)
print(f"orders.csv: {len(orders)} orders, total ${orders['Amount'].sum():,.2f}")
print(f"customers.xlsx: {len(customers)} rows for {customers['CustomerID'].nunique()} IDs")

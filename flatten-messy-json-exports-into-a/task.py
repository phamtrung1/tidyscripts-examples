"""Flatten a nested JSON export into Excel sheets with json_normalize."""
import json
import pandas as pd

with open("export.json") as f:
    data = json.load(f)

orders = pd.json_normalize(data["orders"])
print("Orders table:", orders.shape)
print(list(orders.columns))

items = pd.json_normalize(
    data["orders"],
    record_path="items",
    meta=["id", "created", ["customer", "address", "country"]],
)
items["line_total"] = items["qty"] * items["price"]
items = items.rename(columns={"customer.address.country": "country"})
print("Items table:", items.shape)

missing = orders["shipping.method"].isna().sum()
print("Orders with no shipping block:", int(missing))
orders["tags"] = orders["tags"].apply(
    lambda t: ", ".join(t) if isinstance(t, list) else "")
orders = orders.drop(columns="items")
orders.columns = [c.replace(".", "_") for c in orders.columns]

by_country = items.groupby("country")["line_total"].sum().round(2)
print(by_country.sort_values(ascending=False).to_string())

with pd.ExcelWriter("orders.xlsx") as xw:
    orders.to_excel(xw, sheet_name="Orders", index=False)
    items.to_excel(xw, sheet_name="Items", index=False)
print("Saved orders.xlsx")

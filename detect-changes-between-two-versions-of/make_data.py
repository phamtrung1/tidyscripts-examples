"""Create two versions of a price list: price_list_v1.xlsx and _v2.xlsx."""
import random

import pandas as pd

random.seed(81)

NAMES = ["Desk Lamp", "Office Chair", "Monitor Arm", "Webcam", "Stapler",
         "Notebook", "Headset", "Keyboard", "Mouse", "Docking Station"]
CATEGORIES = ["Lighting", "Furniture", "Accessories", "Electronics"]
SUPPLIERS = ["Northwind", "Contoso", "Fabrikam", "Adatum"]

rows = []
for i in range(30):
    rows.append({
        "sku": f"SKU-{1001 + i}",
        "product": f"{NAMES[i % 10]} {chr(65 + i // 10)}",
        "category": random.choice(CATEGORIES),
        "price": round(random.uniform(5, 250), 2),
        "stock": random.randint(0, 200),
        "supplier": random.choice(SUPPLIERS),
    })
v1 = pd.DataFrame(rows)

v2 = v1.copy()
# 1) price changes on 6 products
for i in random.sample(range(30), 6):
    v2.loc[i, "price"] = round(v2.loc[i, "price"] * 1.1, 2)
# 2) stock changes on 8 products
for i in random.sample(range(30), 8):
    v2.loc[i, "stock"] = max(0, v2.loc[i, "stock"] + random.randint(-30, 30))
# 3) one supplier switch
v2.loc[4, "supplier"] = "Globex"
# 4) harmless noise: trailing spaces in a product name
v2.loc[10, "product"] = v2.loc[10, "product"] + "  "
# 5) three products discontinued
v2 = v2.drop(index=[7, 19, 25])
# 6) four new products
for n in range(4):
    v2.loc[100 + n] = {
        "sku": f"SKU-{1031 + n}", "product": f"New Item {n + 1}",
        "category": random.choice(CATEGORIES),
        "price": round(random.uniform(5, 250), 2),
        "stock": random.randint(10, 100),
        "supplier": random.choice(SUPPLIERS),
    }
# 7) someone sorted the sheet by price, so row order changed
v2 = v2.sort_values("price").reset_index(drop=True)

v1.to_excel("price_list_v1.xlsx", index=False)
v2.to_excel("price_list_v2.xlsx", index=False)
print(f"price_list_v1.xlsx: {len(v1)} rows")
print(f"price_list_v2.xlsx: {len(v2)} rows (re-sorted by price)")

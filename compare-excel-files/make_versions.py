"""Create two versions of a supplier price list (synthetic, fixed seed) with realistic edits."""
import random
import pandas as pd

random.seed(3)
items = ["Desk Lamp", "Office Chair", "Monitor Arm", "Keyboard", "Webcam", "Mouse", "Headset", "Docking Station",
         "USB-C Hub", "Laptop Stand", "Cable Tray", "Footrest", "Whiteboard", "Desk Mat", "Label Printer",
         "Shredder", "Paper Tray", "LED Panel", "Surge Protector", "Filing Cabinet"]
v1 = pd.DataFrame({"SKU": [f"TS-{100 + i}" for i in range(len(items))], "Product": items,
                   "Price": [round(random.uniform(9, 240), 2) for _ in items], "Stock": [random.randint(0, 80) for _ in items]})
v2 = v1.copy()
v2.loc[v2["SKU"] == "TS-103", "Price"] = 64.0          # price change
v2.loc[v2["SKU"] == "TS-108", "Price"] = 31.5          # price change
v2.loc[v2["SKU"] == "TS-111", "Stock"] = 0             # stock change
v2.loc[v2["SKU"] == "TS-106", "Product"] = "Wireless Headset"  # rename
v2 = v2[v2["SKU"] != "TS-115"]                         # discontinued
new = pd.DataFrame([{"SKU": "TS-120", "Product": "Monitor Light Bar", "Price": 45.0, "Stock": 25}])
v2 = pd.concat([new, v2], ignore_index=True)           # new item inserted at the TOP
v1.to_excel("price_list_v1.xlsx", index=False)
v2.to_excel("price_list_v2.xlsx", index=False)
print(f"v1: {len(v1)} rows · v2: {len(v2)} rows (new item added at the top)")

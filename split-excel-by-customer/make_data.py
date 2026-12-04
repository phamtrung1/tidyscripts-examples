"""Create one big order export (synthetic, fixed seed) like the ones sales ops receive."""
import random
import pandas as pd

random.seed(11)
customers = ["Northwind Supplies", "Blue Harbor Cafe", "Kestrel Studio", "A/B Testing Co.",
             "Maple & Oak Interiors", "Summit Dental", "Riverbend Books", "Copper Kettle"]
products = {"Desk Lamp": 39.0, "Office Chair": 189.0, "Monitor Arm": 74.5, "Keyboard": 59.0, "Webcam": 89.0}
rows = []
for i in range(1, 1601):
    c = random.choice(customers)
    p = random.choice(list(products))
    q = random.randint(1, 8)
    rows.append({"Order ID": f"SO-{10000 + i}", "Date": f"2025-{random.randint(1, 12):02d}-{random.randint(1, 28):02d}",
                 "Customer": c, "Product": p, "Qty": q, "Unit Price": products[p], "Total": q * products[p]})
df = pd.DataFrame(rows).sort_values("Date")
df.to_excel("all_orders_2025.xlsx", index=False)
print(f"Wrote all_orders_2025.xlsx: {len(df)} orders, {df['Customer'].nunique()} customers")

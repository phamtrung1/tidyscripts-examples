"""Create a synthetic, messy JSON export like a web shop would give you."""
import json
import random

random.seed(47)
CITIES = [("Austin", "US"), ("Leeds", "UK"), ("Toronto", "CA"),
          ("Perth", "AU"), ("Denver", "US")]
PRODUCTS = [("Desk lamp", 24.5), ("Notebook", 6.0), ("Webcam", 49.0),
            ("Monitor arm", 61.0), ("Cable kit", 12.0)]
orders = []
for i in range(1, 121):
    city, country = random.choice(CITIES)
    month, day = random.randint(1, 6), random.randint(1, 28)
    order = {
        "id": 1000 + i,
        "created": f"2025-{month:02d}-{day:02d}",
        "customer": {"name": f"Customer {i}",
                     "address": {"city": city, "country": country}},
        "items": [],
    }
    for _ in range(random.randint(1, 4)):
        name, price = random.choice(PRODUCTS)
        order["items"].append({"sku": name.upper().replace(" ", "-"),
                               "name": name, "qty": random.randint(1, 5),
                               "price": price})
    if random.random() < 0.6:
        order["shipping"] = {"method": random.choice(["standard", "express"]),
                             "cost": random.choice([0, 4.99, 9.99])}
    if random.random() < 0.3:
        order["customer"]["phone"] = f"555-01{random.randint(10, 99)}"
    if random.random() < 0.25:
        order["tags"] = random.sample(["gift", "repeat", "promo", "b2b"], 2)
    orders.append(order)

with open("export.json", "w") as f:
    json.dump({"exported_at": "2025-07-01", "orders": orders}, f, indent=1)
print(f"Wrote export.json with {len(orders)} orders")
print("Nested keys: customer.address, items[], shipping (sometimes)")

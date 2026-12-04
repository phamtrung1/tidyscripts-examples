"""Same data, two rule orders: why specific patterns must come first."""
import pandas as pd

from expenses import apply_rules, load_exports

tx, _ = load_exports("bank")
good = pd.read_csv("rules.csv")
# Lazy version: short, broad keywords listed before the specific ones
lazy = pd.DataFrame([
    ("UBER", "Transport", "Personal"),
    ("UBER *EATS", "Dining out", "Personal"),
    ("APPLE", "Subscriptions", "Personal"),
    ("APPLEBEES", "Dining out", "Personal"),
], columns=["pattern", "category", "group"])

for name, rules in [("lazy order", lazy), ("rules.csv", good)]:
    out = apply_rules(tx, rules)
    print(f"{name}:")
    for shop in ["UBER *EATS", "APPLEBEES"]:
        rows = out[out["description"].str.contains(shop, regex=False)]
        cats = rows["category"].value_counts()
        found = ", ".join(f"{c} x{n}" for c, n in cats.items())
        print(f"  {shop:<11} -> {found}")

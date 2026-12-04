"""Why the classic z-score can miss the very outliers you care about."""
import pandas as pd

df = pd.read_excel("expenses_q3.xlsx")
price = pd.to_numeric(df["Unit Price"])
cat = df["Category"]
g = price.groupby(cat)
z = (price - g.transform("mean")) / g.transform("std")
med = g.transform("median")
mad = (price - med).abs().groupby(cat).transform("median")
mod_z = 0.6745 * (price - med) / mad

table = pd.DataFrame({
    "rows": g.size(),
    "z > 3": (z.abs() > 3).groupby(cat).sum(),
    "modified z > 3.5": (mod_z.abs() > 3.5).groupby(cat).sum(),
})
print(table.to_string())

eq = df[cat == "Equipment"].assign(z=z.round(2), mod_z=mod_z.round(1))
print("\nEquipment, highest unit prices:")
top = eq.sort_values("mod_z", ascending=False).head(4)
print(top[["Invoice", "Unit Price", "z", "mod_z"]].to_string(index=False))

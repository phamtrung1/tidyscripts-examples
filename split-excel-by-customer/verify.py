"""Reads every split file back and reconciles it with the original export."""
from pathlib import Path
import pandas as pd

original = pd.read_excel("all_orders_2025.xlsx")
parts = [pd.read_excel(p).iloc[:-1] for p in sorted(Path("by_customer").glob("*.xlsx"))]
combined = pd.concat(parts)
print(f"Original: {len(original)} rows, ${original['Total'].sum():,.2f}")
print(f"Split files: {len(combined)} rows, ${combined['Total'].sum():,.2f}")
missing = set(original["Order ID"]) - set(combined["Order ID"])
dupes = combined["Order ID"].duplicated().sum()
print(f"Missing orders: {len(missing)} · duplicated orders: {dupes}")
print("RECONCILED" if not missing and not dupes and len(combined) == len(original) else "MISMATCH")

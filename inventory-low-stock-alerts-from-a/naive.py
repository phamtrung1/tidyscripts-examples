"""The obvious one-line check, and the rows it silently ignores."""
import pandas as pd

NUM = ["on_hand", "reorder_point"]
stock = pd.read_excel("inventory.xlsx", sheet_name="Stock",
                      dtype={c: str for c in NUM})
for col in NUM:
    text = stock[col].astype(str).str.strip()
    stock[col] = pd.to_numeric(text, errors="coerce")

low = stock[stock["on_hand"] <= stock["reorder_point"]]
print(f"Naive check: {len(low)} items flagged as low")

blind = stock[stock["on_hand"].isna() | stock["reorder_point"].isna()]
print(f"Rows the check could not judge: {len(blind)}")
print(blind[["sku", "item", "on_hand", "reorder_point"]]
      .to_string(index=False))
print("NaN <= anything is False, so these rows never raise an alert.")

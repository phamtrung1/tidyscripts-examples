"""The tempting approach: compare cell by cell, row by row."""
import pandas as pd
a = pd.read_excel("price_list_v1.xlsx")
b = pd.read_excel("price_list_v2.xlsx")
n = min(len(a), len(b))
diff = (a.iloc[:n].astype(str).values != b.iloc[:n].astype(str).values).sum()
print(f"Cell-by-cell differences: {diff} (out of {n * a.shape[1]} cells compared)")

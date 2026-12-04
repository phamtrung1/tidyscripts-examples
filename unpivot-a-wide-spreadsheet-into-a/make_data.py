"""Builds a wide monthly sales report like the ones finance sends out."""
import numpy as np
import pandas as pd

rng = np.random.default_rng(34)
MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
          "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
STORES = [("Austin", "South"), ("Boston", "East"), ("Chicago", "Central"),
          ("Denver", "West"), ("Miami", "South"), ("Seattle", "West"),
          ("Phoenix", "West"), ("Atlanta", "South")]

rows = []
for store, region in STORES:
    base = int(rng.integers(20, 60)) * 1000
    vals = (base * rng.uniform(0.7, 1.3, len(MONTHS))).round(0)
    rows.append([store, region, *vals.tolist()])

wide = pd.DataFrame(rows, columns=["Store", "Region", *MONTHS])
wide["Mar"] = wide["Mar"].astype(object)
wide["Jul"] = wide["Jul"].astype(object)
wide.loc[2, "Mar"] = None     # a store that did not report
wide.loc[5, "Jul"] = "n/a"    # text typed into a number column
nums = wide[MONTHS].apply(pd.to_numeric, errors="coerce")
wide["Total"] = nums.sum(axis=1)
wide.loc[len(wide)] = ["Total", "", *nums.sum().tolist(),
                       float(nums.sum().sum())]

with pd.ExcelWriter("wide_sales.xlsx", engine="openpyxl") as xl:
    wide.to_excel(xl, sheet_name="Sales", index=False, startrow=2)
    xl.sheets["Sales"]["A1"] = "Store sales by month (USD) - FY report"

print(f"Wrote wide_sales.xlsx: {len(wide)} rows x {len(wide.columns)} cols")
print("Includes a Total column, a Total row, 1 blank cell and 1 'n/a'")

from io import StringIO
import pandas as pd
import requests
import testsite

URL = testsite.start()
HEADERS = {"User-Agent": "TidyScripts-demo/1.0 (contact: you@example.com)"}

pages = []
for n in range(1, 50):
    html = requests.get(URL, params={"page": n}, headers=HEADERS, timeout=10).text
    found = pd.read_html(StringIO(html), match="Gallons sold") if "Gallons sold" in html else []
    if not found:
        break
    pages.append(found[0])
df = pd.concat(pages, ignore_index=True)

price = df["Avg price / gal"].astype(str).str.replace(r"\[.*?\]|\$", "", regex=True)
df["Avg price / gal"] = pd.to_numeric(price, errors="coerce")
df["Month"] = pd.to_datetime(df["Month"], format="%Y-%m")

print(f"Pages read: {len(pages)} · rows: {len(df)} · missing prices: {df['Avg price / gal'].isna().sum()}")
print(df.dtypes.to_string())
summary = df.groupby("Station").agg(avg_price=("Avg price / gal", "mean"), gallons=("Gallons sold", "sum"))
print(summary.sort_values("gallons", ascending=False).round(2).to_string())

with pd.ExcelWriter("fuel_sales.xlsx") as xl:
    df.to_excel(xl, sheet_name="Data", index=False)
    summary.round(2).to_excel(xl, sheet_name="By station")
print("Saved fuel_sales.xlsx (sheets: Data, By station)")

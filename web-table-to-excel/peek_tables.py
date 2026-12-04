from io import StringIO
import pandas as pd
import requests
import testsite

url = testsite.start()
html = requests.get(url, headers={"User-Agent": "TidyScripts-demo/1.0"}, timeout=10).text
tables = pd.read_html(StringIO(html))
print(f"read_html found {len(tables)} tables on the page:")
for i, t in enumerate(tables):
    print(f"  [{i}] {t.shape[0]:>2} rows x {t.shape[1]} cols  columns: {list(t.columns)[:4]}")
fuel = pd.read_html(StringIO(html), match="Gallons sold")[0]
print("\nWith match='Gallons sold':")
print(fuel.head(6).to_string(index=False))
print("\ndtypes:", dict(fuel.dtypes.astype(str)))

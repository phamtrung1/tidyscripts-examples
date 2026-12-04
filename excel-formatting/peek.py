"""Shows the raw export as Python sees it: long decimals, growth as fractions."""
import pandas as pd
print(pd.read_excel("sales_q4_raw.xlsx").head(4).to_string(index=False))

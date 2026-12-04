import pandas as pd
print(pd.read_csv("customers_merged.csv", dtype=str).head(8).to_string(index=False))

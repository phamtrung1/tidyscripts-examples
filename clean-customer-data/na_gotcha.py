"""What pandas does with the text 'n/a' by default."""
import pandas as pd
default = pd.read_csv("customers_merged.csv", dtype=str)
safe = pd.read_csv("customers_merged.csv", dtype=str, keep_default_na=False)
print("Default read, last phone:", repr(default["Phone"].iloc[-1]))
print("keep_default_na=False:   ", repr(safe["Phone"].iloc[-1]))

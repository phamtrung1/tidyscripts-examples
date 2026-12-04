"""First look at the sheet: a few rows and the column types."""
import pandas as pd

pd.set_option("display.width", 80)
df = pd.read_excel("expenses_q3.xlsx")
print(df.head(5).to_string(index=False))
print(f"\n{len(df)} rows. Column types as pandas sees them:")
print(df.dtypes.to_string())

"""Why we format instead of rounding: rounding changes the data you add up."""
import pandas as pd
df = pd.read_excel("sales_q4_raw.xlsx")
exact = df["Q4 revenue"].sum()
rounded = df["Q4 revenue"].round(-3).sum()      # 'tidy' numbers to the nearest $1,000
print(f"Total from exact values:        ${exact:,.2f}")
print(f"Total after rounding each cell: ${rounded:,.2f}")
print(f"Difference introduced:          ${rounded - exact:,.2f}")

"""Why 'qty x price == total' needs a tolerance."""
import pandas as pd

df = pd.read_excel("expenses_q3.xlsx")
price = pd.to_numeric(df["Unit Price"])
calc = df["Qty"] * price

exact = calc != df["Total"]
tolerant = (calc - df["Total"]).abs() > 0.005
print(f"Rows where qty x price != total, exact compare: {exact.sum()}")
print(f"Same check with a half-cent tolerance:          {tolerant.sum()}")

row = df[exact & ~tolerant].iloc[0]
q, p = int(row["Qty"]), float(row["Unit Price"])
print(f"\nExample {row['Invoice']}: {q} x {p} = {q * p!r}")
print(f"The sheet says {row['Total']}, which is correct to the cent.")

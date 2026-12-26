"""Two mistakes the payslip script avoids, shown on the same data."""
import pandas as pd

df = pd.read_excel("data/payroll_2026_12.xlsx")

print("1) A blank cell is not zero")
row = df[df["tax"].isna()].iloc[0]
gross = row[["basic", "overtime", "bonus"]].sum()
naive = gross - row[["tax", "pension", "other"]].sum()   # sum skips NaN
print(f"   {row['emp_id']} tax cell is blank -> pandas sum treats it as 0")
print(f"   naive net pay would be ${naive:,.2f}, with no tax at all")

print("2) Names are not unique")
by_name = df["name"].str.lower().str.replace(" ", "_") + ".pdf"
print(f"   {len(df)} employees -> {by_name.nunique()} file names")
twins = df[df["name"].duplicated(keep=False)]
for _, r in twins.iterrows():
    print(f"   {r['emp_id']}  {r['name']}  ({r['department']})")
print("   the second Sam Taylor would silently overwrite the first")

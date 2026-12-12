"""Reconcile the finished workbook against the raw ledger."""
import pandas as pd

sheets = pd.read_excel("variance_report.xlsx", sheet_name=None)
for name, d in sheets.items():
    print(f"{name}: {len(d)} rows x {len(d.columns)} columns")
ledger = pd.read_csv("data/actuals.csv")["amount"].sum()
report = sheets["Monthly detail"]["actual"].sum()
print(f"Ledger total : ${ledger:,.2f}")
print(f"Report actual: ${report:,.2f}")
print("Reconciled" if abs(ledger - report) < 0.01 else "MISMATCH")

import pandas as pd
from reconcile import bank, book, bank_only, book_only

bank_total = bank["Cents"].sum()
book_total = book["Cents"].sum()
adjusted = book_total + bank_only["Cents"].sum() - book_only["Cents"].sum()
print(f"Ledger total:              {book_total / 100:>12,.2f}")
print(f"+ bank-only items:         {bank_only['Cents'].sum() / 100:>12,.2f}")
print(f"- ledger-only items:       {-book_only['Cents'].sum() / 100:>12,.2f}")
print(f"= adjusted ledger:         {adjusted / 100:>12,.2f}")
print(f"Bank statement total:      {bank_total / 100:>12,.2f}")
print("Difference:", f"{(bank_total - adjusted) / 100:.2f}", "-> reconciled" if bank_total == adjusted else "-> CHECK")

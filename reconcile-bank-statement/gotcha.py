import pandas as pd
bank = pd.read_csv("bank_statement.csv")
total = bank["Amount"].sum()
print("Column type:", bank["Amount"].dtype)
print("sum() gives:", repr(total[:52]) + "...")
print("0.1 + 0.2 == 0.3 ->", 0.1 + 0.2 == 0.3)
print("in cents: 10 + 20 == 30 ->", 10 + 20 == 30)

import pandas as pd
print("BANK STATEMENT")
print(pd.read_csv("bank_statement.csv").head(5).to_string(index=False))
print("\nLEDGER")
print(pd.read_csv("ledger.csv").head(5).to_string(index=False))

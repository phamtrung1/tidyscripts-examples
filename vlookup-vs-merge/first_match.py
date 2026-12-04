"""Simulates the rule VLOOKUP follows in exact-match mode: return the FIRST matching row.
(This is a Python simulation of that documented behaviour, not Excel itself.)"""
import pandas as pd
customers = pd.read_excel("customers.xlsx")
def first_match(key, column):
    hits = customers[customers["CustomerID"] == key]
    return hits.iloc[0][column] if len(hits) else "#N/A"
print("C-104 rows in customers.xlsx:")
print(customers[customers["CustomerID"] == "C-104"].to_string(index=False))
print(f"First-match lookup of C-104 region -> {first_match('C-104', 'Region')}")
print(f"First-match lookup of 'c-104 ' -> {first_match('c-104 ', 'Region')}")

import pandas as pd
orders = pd.read_csv("orders.csv")
customers = pd.read_excel("customers.xlsx")
orders.merge(customers, on="CustomerID", how="left", validate="many_to_one")

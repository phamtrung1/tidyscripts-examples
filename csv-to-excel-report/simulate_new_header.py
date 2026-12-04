"""Simulate next month's export arriving with a header the script has never seen."""
import csv
rows = list(csv.reader(open("data/sales_2025_12.csv")))
rows[0] = ["Date", "Sales Region", "Product", "Qty", "Amount"]
with open("data/sales_2026_01.csv", "w", newline="") as f:
    csv.writer(f).writerows(rows)
print("Added data/sales_2026_01.csv with header:", ", ".join(rows[0]))

"""Pull invoice IDs, due dates and amounts out of free text with re."""
import re
import pandas as pd

ID_RE = re.compile(r"\bINV-\d{4}-\d{4}\b")
AMOUNT_RE = re.compile(r"""
    (?:\$|USD\s)            # a $ sign or the word USD
    (?P<num>\d[\d,]*(?:\.\d{2})?)
    |
    (?P<num2>\d[\d,]*(?:\.\d{2})?)\sdollars
""", re.VERBOSE)
DATE_RE = re.compile(
    r"\b(\d{4}-\d{2}-\d{2}|\d{2}/\d{2}/\d{4}|\d{1,2} [A-Z][a-z]{2} \d{4})\b")

rows = []
for n, line in enumerate(open("inbox_notes.txt"), start=1):
    inv = ID_RE.search(line)
    if not inv:
        continue
    m = AMOUNT_RE.search(line)
    amount = None
    if m:
        amount = float((m["num"] or m["num2"]).replace(",", ""))
    d = DATE_RE.search(line)
    due = pd.to_datetime(d.group(1), format="mixed") if d else pd.NaT
    rows.append({"line": n, "invoice": inv.group(), "amount": amount,
                 "due": due})

df = pd.DataFrame(rows)
print("Lines with an invoice ID:", len(df))
print("Amounts found:", df["amount"].notna().sum())
print("Dates found:", df["due"].notna().sum())
print(df.head(5).to_string(index=False))

df["month"] = df["due"].dt.strftime("%Y-%m")
by_month = df.groupby("month")["amount"].sum().round(0)
print("Total amount: $" + format(df["amount"].sum(), ",.2f"))
print("Duplicate IDs:", df["invoice"].duplicated().sum())
print("Biggest month:", by_month.idxmax(), "$" + format(by_month.max(), ",.0f"))
df.to_excel("extracted_invoices.xlsx", index=False)
print("Saved extracted_invoices.xlsx")

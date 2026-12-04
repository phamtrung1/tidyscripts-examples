import pandas as pd

def to_cents(text):
    s = str(text).replace(",", "").replace("$", "").strip()
    neg = s.startswith("(") or s.startswith("-")
    cents = round(float(s.strip("()-")) * 100)
    return -cents if neg else cents

bank = pd.read_csv("bank_statement.csv", dtype=str)
book = pd.read_csv("ledger.csv", dtype=str)
for df in (bank, book):
    df["Date"] = pd.to_datetime(df["Date"], format="mixed")
    df["Cents"] = df["Amount"].map(to_cents)

matches, used = [], set()
for i, b in bank.iterrows():
    candidates = book[(book["Cents"] == b["Cents"]) & ~book.index.isin(used)
                      & ((book["Date"] - b["Date"]).abs().dt.days <= 3)]
    if len(candidates):
        j = (candidates["Date"] - b["Date"]).abs().idxmin()
        used.add(j)
        matches.append((i, j))

bank_only = bank.drop(index=[i for i, _ in matches])
book_only = book.drop(index=[j for _, j in matches])

if __name__ == "__main__":
    print(f"Bank lines: {len(bank)} · ledger entries: {len(book)} · matched: {len(matches)}")
    print("\nIN BANK, NOT IN LEDGER")
    print(bank_only[["Date", "Description", "Amount"]].to_string(index=False))
    print("\nIN LEDGER, NOT IN BANK")
    print(book_only[["Date", "Ref", "Payee", "Amount"]].to_string(index=False))
    report = pd.concat([bank_only.assign(Side="bank only"), book_only.assign(Side="ledger only")])
    report.drop(columns="Cents").to_csv("to_investigate.csv", index=False)

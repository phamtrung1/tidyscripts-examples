"""What pandas does if you just trust the Date column."""
import pandas as pd

df = pd.read_excel("invoices.xlsx")
print("dtype after read_excel:", df["date"].dtype)
print("python types inside:",
      sorted({type(v).__name__ for v in df["date"]}))
naive = pd.to_datetime(df["date"], errors="coerce", format="mixed")
print("parsed:", int(naive.notna().sum()), "of", len(df))
wrong = naive[naive.dt.year < 2000]
print("dated before 2000:", len(wrong))
print(df.loc[wrong.index[:2], "date"].tolist(), "->",
      [str(v.date()) for v in wrong.iloc[:2]])

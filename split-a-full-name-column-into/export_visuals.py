"""Export per-kind results so the video's charts use the real numbers."""
import json
import pandas as pd
from splitter import split_name

contacts = pd.read_csv("contacts.csv", dtype=str, keep_default_na=False)
truth = pd.read_csv("truth.csv", dtype=str, keep_default_na=False)

naive = contacts["full_name"].str.split(" ", n=1, expand=True).fillna("")
naive.columns = ["first", "last"]
rules = pd.DataFrame(contacts["full_name"].map(split_name).tolist())


def correct(df):
    return (df["first"] == truth["first"]) & (df["last"] == truth["last"])


res = pd.DataFrame({"kind": truth["kind"], "naive": correct(naive),
                    "rules": correct(rules)})
g = res.groupby("kind").agg(rows=("kind", "size"), naive_ok=("naive", "sum"),
                            rules_ok=("rules", "sum"))
g = g.sort_values("rows", ascending=False).reset_index()
g.to_csv("kind_results.csv", index=False)

wrong = (g["rows"] - g["naive_ok"]).astype(int)
bars = [{"label": k, "value": int(v)} for k, v in zip(g["kind"], wrong) if v]
bars.sort(key=lambda b: -b["value"])
json.dump(bars, open("bars_naive_wrong.json", "w"))
print(g.to_string(index=False))

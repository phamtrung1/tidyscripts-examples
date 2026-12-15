"""The common one-liner: split on the first space. How wrong is it?"""
import pandas as pd

contacts = pd.read_csv("contacts.csv", dtype=str, keep_default_na=False)
truth = pd.read_csv("truth.csv", dtype=str, keep_default_na=False)

parts = contacts["full_name"].str.split(" ", n=1, expand=True)
parts.columns = ["first", "last"]
parts = parts.fillna("")

ok = (parts["first"] == truth["first"]) & (parts["last"] == truth["last"])
print(f"Naive split correct: {ok.sum()} of {len(ok)} ({ok.mean():.1%})")

print("Examples of what goes wrong:")
for kind in ["comma", "middle", "spaces", "title", "suffix"]:
    i = (~ok & (truth["kind"] == kind)).idxmax()
    name = contacts.loc[i, "full_name"]
    first, last = parts.loc[i, "first"], parts.loc[i, "last"]
    print(f"  {name!r} -> {first!r} | {last!r}")

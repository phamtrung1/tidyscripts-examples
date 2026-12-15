"""Split full names with rules, then check the result against the key."""
import pandas as pd
from splitter import split_name

contacts = pd.read_csv("contacts.csv", dtype=str, keep_default_na=False)
truth = pd.read_csv("truth.csv", dtype=str, keep_default_na=False)

parts = pd.DataFrame(contacts["full_name"].map(split_name).tolist())
clean = pd.concat([contacts, parts], axis=1)

ok = (clean["first"] == truth["first"]) & (clean["last"] == truth["last"])
print(f"Rows: {len(clean)}")
print(f"Rule-based split correct: {ok.sum()} ({ok.mean():.1%})")
print(f"Flagged for manual review (no last name): "
      f"{clean['needs_review'].sum()}")
print(f"Titles removed: {(clean['title'] != '').sum()}, "
      f"suffixes moved: {(clean['suffix'] != '').sum()}")

if (~ok).any():
    print("Still wrong:")
    for i in clean.index[~ok]:
        print(f"  {clean.loc[i, 'full_name']!r} -> "
              f"{clean.loc[i, 'first']!r} | {clean.loc[i, 'last']!r}")

clean.to_csv("contacts_clean.csv", index=False)
print("Saved contacts_clean.csv")

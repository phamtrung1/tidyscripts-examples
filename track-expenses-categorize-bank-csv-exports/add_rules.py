"""Teach the rules file three merchants found in the 'To review' list."""
import pandas as pd

NEW = [
    ("NOTION LABS", "Software", "Business"),
    ("KJSTUDIO", "Contractors", "Business"),
    ("FARMERS MKT", "Groceries", "Personal"),
]
rules = pd.read_csv("rules.csv")
fresh = [r for r in NEW if r[0] not in set(rules["pattern"])]
if fresh:
    extra = pd.DataFrame(fresh, columns=rules.columns)
    pd.concat([rules, extra]).to_csv("rules.csv", index=False)
for pattern, category, group in fresh:
    print(f"+ {pattern:<12} -> {category} ({group})")
print(f"rules.csv now has {len(rules) + len(fresh)} rules")

"""Creates a synthetic survey export where one cell holds many tools."""
import random
import pandas as pd

random.seed(86)
TOOLS = ["Excel", "Python", "SQL", "Power BI", "Tableau", "Google Sheets",
         "R", "Access"]
DEPTS = ["Finance", "Sales", "Operations", "HR", "Marketing"]
SEPS = [", ", ",", "; ", " / ", ", "]

rows = []
for i in range(1, 121):
    picked = random.sample(TOOLS, random.choice([0, 1, 2, 2, 3, 4]))
    picked = [random.choice([t, t.lower(), t.upper(), t]) for t in picked]
    if picked and random.random() < 0.15:
        picked.append(picked[0])  # the same tool typed twice
    cell = random.choice(SEPS).join(picked)
    if cell and random.random() < 0.2:
        cell = "  " + cell + " ,"  # stray spaces and a trailing comma
    rows.append({"respondent_id": f"R{i:03d}",
                 "department": random.choice(DEPTS),
                 "tools": cell})

pd.DataFrame(rows).to_csv("survey.csv", index=False)
print(f"Wrote survey.csv with {len(rows)} respondents")

"""Split a multi-value survey column into one row per value."""
import pandas as pd

df = pd.read_csv("survey.csv")
print("Rows before:", len(df))
print("Empty cells:", int(df["tools"].isna().sum()))

df["tool"] = df["tools"].fillna("").str.split(r"[,;/]", regex=True)
long = df.explode("tool")
print("Rows after explode:", len(long))

NAMES = ["Excel", "Python", "SQL", "Power BI", "Tableau",
         "Google Sheets", "R", "Access"]
CANON = {n.lower(): n for n in NAMES}
clean = long["tool"].str.strip().str.lower()
long["tool"] = clean.map(lambda s: CANON.get(s, s.title()))
long = long[long["tool"] != ""]
print("Rows without blanks:", len(long))

before = len(long)
long = long.drop_duplicates(["respondent_id", "tool"])
print("Repeated answers removed:", before - len(long))

long = long.drop(columns="tools")
long.to_csv("survey_long.csv", index=False)
print("Rows in long table:", len(long))

counts = long["tool"].value_counts()
print()
print("Respondents per tool:")
print(counts.to_string())

by_dept = long.pivot_table(index="department", columns="tool",
                           values="respondent_id", aggfunc="count",
                           fill_value=0)
print()
print("Excel users by department:")
print(by_dept["Excel"].to_string())

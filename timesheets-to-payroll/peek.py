import pandas as pd
df = pd.read_csv("timesheets.csv", dtype=str, keep_default_na=False)
print(df[df["Employee"].isin(["Ben Carter", "Ana Silva"])].head(4).to_string(index=False))
print(df[(df["Out"] == "") | (df["In"] == "22:00")].to_string(index=False))

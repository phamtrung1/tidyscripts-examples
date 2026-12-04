import pandas as pd
df = pd.read_csv("sales.csv")
df["Revenue"] = df["Units"] * df["Unit price"]
print("pivot_table(values='Revenue', index='Region')  # no aggfunc")
print(pd.pivot_table(df, values="Revenue", index="Region").round(2).to_string())
print("\npivot_table(..., aggfunc='sum')")
print(pd.pivot_table(df, values="Revenue", index="Region", aggfunc="sum").to_string())

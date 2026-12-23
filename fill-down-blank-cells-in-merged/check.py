import pandas as pd

flat = pd.read_excel("q3_sales_flat.xlsx")
print(f"q3_sales_flat.xlsx: {len(flat)} rows x {len(flat.columns)} columns")
print("Blank Region/Rep:", int(flat[["Region", "Rep"]].isna().sum().sum()))
top = (flat.groupby(["Region", "Rep"])["Revenue"].sum()
       .sort_values(ascending=False).head(3).round(2))
print("\nTop 3 reps by revenue:")
print(top.to_string())
print("\nRows per region:")
print(flat["Region"].value_counts().to_string())

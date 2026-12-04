import pandas as pd

df = pd.read_csv("timesheets.csv", dtype=str, keep_default_na=False)
rates = pd.read_csv("rates.csv").set_index("Employee")["Hourly rate"]
review = df[(df["In"] == "") | (df["Out"] == "")]
df = df.drop(index=review.index)

def at(day, clock):
    return pd.to_datetime(day + " " + clock, format="mixed")

start = df.apply(lambda r: at(r["Date"], r["In"]), axis=1)
end = df.apply(lambda r: at(r["Date"], r["Out"]), axis=1)
end = end.where(end > start, end + pd.Timedelta(days=1))          # shift ends after midnight
df["Hours"] = (end - start).dt.total_seconds() / 3600 - df["Break min"].astype(int) / 60
df["Week"] = pd.to_datetime(df["Date"]).dt.to_period("W-SUN")      # workweek Mon-Sun

weekly = df.groupby(["Employee", "Week"])["Hours"].sum().reset_index()
weekly["Regular"] = weekly["Hours"].clip(upper=40)
weekly["Overtime"] = (weekly["Hours"] - 40).clip(lower=0)

pay = weekly.groupby("Employee")[["Regular", "Overtime"]].sum()
pay["Rate"] = rates
pay["Gross pay"] = (pay["Regular"] * pay["Rate"] + pay["Overtime"] * pay["Rate"] * 1.5).round(2)
print(pay.round(2).to_string())
print(f"\nTotal gross pay: ${pay['Gross pay'].sum():,.2f}")
print("NEEDS REVIEW (not paid until fixed):")
print(review.to_string(index=False))
pay.round(2).to_csv("payroll_summary.csv")
review.to_csv("needs_review.csv", index=False)

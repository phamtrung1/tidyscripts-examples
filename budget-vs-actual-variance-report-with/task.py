import json

import pandas as pd
from openpyxl.styles import Font, PatternFill

PCT, ABS = 10, 500  # flag a line only if BOTH limits are crossed
budget = pd.read_csv("data/budget.csv")
ledger = pd.read_csv("data/actuals.csv", parse_dates=["date"])
ledger["month"] = ledger["date"].dt.strftime("%Y-%m")
print(f"Loaded {len(budget)} budget lines, {len(ledger)} ledger lines")

keys = ["month", "department", "category"]
actual = (ledger.groupby(keys, as_index=False)["amount"].sum()
          .rename(columns={"amount": "actual"}))
df = budget.merge(actual, on=keys, how="outer", indicator=True)
missing = df[df["_merge"] == "right_only"]
print(f"Spend with no budget line: {len(missing)} rows, "
      f"${missing['actual'].sum():,.2f}")
df[["budget", "actual"]] = df[["budget", "actual"]].fillna(0)


def add_variance(d):
    d["variance"] = (d["actual"] - d["budget"]).round(2)
    d["var_pct"] = (d["variance"] / d["budget"].where(d["budget"] > 0)
                    * 100).round(1)
    return d


def status(r):
    if r["variance"] >= ABS and (r["budget"] == 0 or r["var_pct"] >= PCT):
        return "OVER"
    if r["variance"] <= -ABS and r["var_pct"] <= -PCT:
        return "UNDER"
    return "OK"


df = add_variance(df.drop(columns="_merge"))
df["status"] = df.apply(status, axis=1)
print(df["status"].value_counts().to_string())

dept = add_variance(df.groupby("department")[["budget", "actual"]]
                    .sum().reset_index())
line = add_variance(df.groupby(["department", "category"])
                    [["budget", "actual"]].sum().reset_index())
line = line.sort_values("variance", ascending=False)
print("\nBy department (Jan-Jun):")
print(dept.to_string(index=False))
tot_b, tot_a = df["budget"].sum(), df["actual"].sum()
print(f"\nTotal: budget ${tot_b:,.0f}, actual ${tot_a:,.0f}, "
      f"variance ${tot_a - tot_b:,.0f}")
print("\nTop 5 overruns:")
print(line.head(5).to_string(index=False))

with pd.ExcelWriter("variance_report.xlsx", engine="openpyxl") as xl:
    dept.to_excel(xl, sheet_name="By department", index=False)
    line.to_excel(xl, sheet_name="By line", index=False)
    df.to_excel(xl, sheet_name="Monthly detail", index=False)
    red = PatternFill("solid", start_color="F8CBAD")
    green = PatternFill("solid", start_color="C6E0B4")
    for ws in xl.book.worksheets:
        ws.freeze_panes = "A2"
        for c in ws[1]:
            c.font = Font(bold=True)
        for col in ws.columns:
            ws.column_dimensions[col[0].column_letter].width = 16
    ws = xl.book["Monthly detail"]
    for row in ws.iter_rows(min_row=2):
        fill = {"OVER": red, "UNDER": green}.get(row[-1].value)
        if fill:
            for cell in row:
                cell.fill = fill

top = line.head(6)
json.dump([{"label": f"{r.department} {r.category}",
            "value": round(float(r.variance))} for r in top.itertuples()],
          open("bars_overruns.json", "w"))
df[df["status"] == "OVER"].head(6)[keys + ["budget", "actual", "variance",
                                          "var_pct"]].to_csv(
    "flags_preview.csv", index=False, float_format="%.1f")
print("Saved variance_report.xlsx")

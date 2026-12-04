"""Check orders.xlsx against import rules and write an error report."""
import re

import pandas as pd

REQUIRED = ["order_id", "customer_email", "order_date", "qty", "unit_price",
            "country", "status"]
ALLOWED = {
    "country": {"US", "UK", "CA", "AU"},
    "status": {"new", "paid", "shipped"},
}
EMAIL = re.compile(r"^[^@\s]+@[^@\s]+\.[A-Za-z]{2,}$")

# dtype=object keeps every cell as typed; keep_default_na=False stops
# pandas from turning text like "n/a" into an empty value
df = pd.read_excel("orders.xlsx", dtype=object, keep_default_na=False)
problems = []


def flag(idx, column, rule, value):
    # +2: Excel row 1 is the header, and pandas starts at 0
    problems.append({"row": idx + 2, "column": column, "rule": rule,
                     "value": "" if pd.isna(value) else str(value)})


missing = [c for c in REQUIRED if c not in df.columns]
if missing:
    raise SystemExit(f"Missing columns: {missing}")

for idx, r in df.iterrows():
    for col in REQUIRED:
        v = r[col]
        if pd.isna(v) or str(v).strip() == "":
            flag(idx, col, "required", v)
    q = r["qty"]
    if not pd.isna(q) and str(q).strip():
        if not re.fullmatch(r"\d+", str(q).strip()) or int(q) < 1:
            flag(idx, "qty", "whole number >= 1", q)
    p = r["unit_price"]
    if not pd.isna(p) and str(p).strip():
        try:
            if float(p) <= 0:
                raise ValueError
        except ValueError:
            flag(idx, "unit_price", "number > 0", p)
    d = r["order_date"]
    if not pd.isna(d) and str(d).strip():
        if pd.isna(pd.to_datetime(str(d), format="%Y-%m-%d",
                                  errors="coerce")):
            flag(idx, "order_date", "date YYYY-MM-DD", d)
    e = r["customer_email"]
    if not pd.isna(e) and str(e).strip() and not EMAIL.match(str(e)):
        flag(idx, "customer_email", "email format", e)
    for col, ok in ALLOWED.items():
        v = r[col]
        if not pd.isna(v) and str(v).strip() and str(v) not in ok:
            flag(idx, col, "allowed values", v)

ids = df["order_id"].dropna()
ids = ids[ids.astype(str).str.strip() != ""]
for idx in ids[ids.duplicated(keep="first")].index:
    flag(idx, "order_id", "unique", df.loc[idx, "order_id"])

report = pd.DataFrame(problems, columns=["row", "column", "rule", "value"])
report = report.sort_values(["row", "column"]).reset_index(drop=True)
bad_rows = report["row"].nunique()

print(f"Checked {len(df)} rows, {len(REQUIRED)} columns")
print(f"Problems found: {len(report)} in {bad_rows} rows")
print(f"Clean rows: {len(df) - bad_rows}")
print()
print("By rule:")
for rule, n in report["rule"].value_counts().items():
    print(f"  {rule:<20}{n:>3}")
print()
print("First 8 problems:")
for _, p in report.head(8).iterrows():
    print(f"  row {p['row']:>3}  {p['column']:<15}{p['rule']:<18}"
          f"{p['value']!r}")

report.to_excel("import_errors.xlsx", index=False)
print()
print("Wrote import_errors.xlsx")
print("RESULT: BLOCK IMPORT" if len(report) else "RESULT: OK to import")

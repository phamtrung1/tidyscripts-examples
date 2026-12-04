"""Generate one Word offer letter per row of the spreadsheet."""
import csv
import re
import sys
import time
from datetime import date, timedelta
from pathlib import Path

import pandas as pd

from docx_fill import fill_docx, template_tags

TEMPLATE = Path(sys.argv[1] if len(sys.argv) > 1
                else "templates/offer_letter.docx")
OUT = Path("out/letters")
LETTER_DATE = date(2026, 1, 12)
REQUIRED = ["employee_id", "first_name", "last_name", "department",
            "job_title", "start_date", "manager", "salary"]


def long_date(d):
    return f"{d:%B} {d.day}, {d.year}"


def letter_values(row):
    return {
        "letter_date": long_date(LETTER_DATE),
        "first_name": row.first_name,
        "job_title": row.job_title,
        "department": row.department,
        "start_date": long_date(row.start_date),
        "salary": f"${row.salary:,.0f}",
        "manager": row.manager,
        "reply_by": long_date(LETTER_DATE + timedelta(days=14)),
    }


def safe(text):
    return re.sub(r"[^A-Za-z0-9]+", "-", text).strip("-")


def main():
    t0 = time.perf_counter()
    df = pd.read_excel("data/new_hires.xlsx")
    tags = template_tags(TEMPLATE)
    known = set(letter_values(df.dropna().iloc[0]))
    if tags - known:
        raise SystemExit(f"Unknown placeholders: {sorted(tags - known)}")

    OUT.mkdir(parents=True, exist_ok=True)
    log = []
    for n, row in enumerate(df.itertuples(index=False), start=2):
        who = f"{row.first_name} {row.last_name}"
        gaps = [c for c in REQUIRED if pd.isna(getattr(row, c))]
        if gaps:
            log.append([n, who, "skipped", "missing " + ", ".join(gaps)])
            continue
        name = f"{row.employee_id}_{safe(who)}"
        fill_docx(TEMPLATE, OUT / f"{name}.docx", letter_values(row))
        log.append([n, who, "created", f"{name}.docx"])

    with open("out/log.csv", "w", newline="") as f:
        csv.writer(f).writerows([["row", "person", "status", "detail"]]
                                + log)
    made = sum(1 for r in log if r[2] == "created")
    print(f"Template placeholders: {len(tags)}")
    print(f"Rows in spreadsheet:   {len(df)}")
    print(f"Letters created:       {made}")
    for r in log:
        if r[2] == "skipped":
            print(f"  skipped row {r[0]} ({r[1]}): {r[3]}")
    print(f"Saved to {OUT}/ in {time.perf_counter() - t0:.2f} s")


if __name__ == "__main__":
    main()

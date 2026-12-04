"""Fills one copy of the PDF form for every row of the spreadsheet."""
import csv
import re
from pathlib import Path

import pandas as pd
from fpdf import FPDF
from pypdf import PdfReader, PdfWriter

from make_form import FIELDS, FONT_SIZE, TEMPLATE

OUT = Path("out")
REQUIRED = ["Employee ID", "First name", "Last name", "Start date",
            "Manager"]
WIDTH = {name: w for name, _, _, _, w in FIELDS}     # box widths in mm


def form_values(row) -> dict:
    """Spreadsheet row -> {pdf field name: text to type into it}."""
    return {
        "employee_name": f"{row['First name']} {row['Last name']}",
        "employee_id": str(int(row["Employee ID"])).zfill(5),
        "department": row["Department"],
        "job_title": row["Job title"],
        "start_date": f"{row['Start date']:%d %b %Y}",
        "manager": row["Manager"],
        "salary": f"${row['Salary']:,.0f}",
        "email": row["Email"],
    }


def too_long(values: dict) -> list:
    ruler = FPDF()
    ruler.set_font("helvetica", size=FONT_SIZE)
    return [k for k, v in values.items()
            if ruler.get_string_width(v) > WIDTH[k] - 2]


def main():
    rows = pd.read_excel("data/new_hires.xlsx")
    gone = set(WIDTH) - set(PdfReader(TEMPLATE).get_fields() or {})
    if gone:
        raise SystemExit(f"Form no longer has fields: {sorted(gone)}")
    OUT.mkdir(exist_ok=True)
    log = []
    for i, row in rows.iterrows():
        who = f"{row['First name']} {row['Last name']}"
        missing = [c for c in REQUIRED if pd.isna(row[c])]
        if missing:
            log.append([i + 2, who, "skipped", "missing " + ", ".join(missing)])
            continue
        values = form_values(row)
        writer = PdfWriter(clone_from=TEMPLATE)
        writer.update_page_form_field_values(writer.pages[0], values)
        stem = re.sub(r"\W+", "_", f"{values['employee_id']} {who}")
        with open(OUT / f"{stem}.pdf", "wb") as f:
            writer.write(f)
        long = too_long(values)
        note = "may not fit: " + ", ".join(long) if long else ""
        log.append([i + 2, who, "filled", note])

    with open(OUT / "fill_log.csv", "w", newline="") as f:
        csv.writer(f).writerows([["Row", "Employee", "Status", "Note"], *log])
    filled = sum(r[2] == "filled" for r in log)
    print(f"Rows in spreadsheet: {len(rows)}")
    print(f"Forms filled: {filled}   skipped: {len(rows) - filled}")
    for r in log:
        if r[3]:
            print(f"  row {r[0]} {r[1]}: {r[2]}, {r[3]}")
    print(f"Saved to {OUT}/ with a log in {OUT}/fill_log.csv")


if __name__ == "__main__":
    main()

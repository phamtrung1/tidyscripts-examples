"""Generates one password-protected payslip PDF per employee."""
import os
import re
import time
from io import BytesIO
from pathlib import Path

import pandas as pd
from fpdf import FPDF
from pypdf import PdfWriter

COMPANY, PERIOD, PAY_DATE = "Brightside Supplies Ltd", "December 2026", \
    "31 Dec 2026"
EARN, DEDUCT = ["basic", "overtime", "bonus"], ["tax", "pension", "other"]
OWNER_PW = os.environ.get("PAYSLIP_OWNER_PW", "change-me")
t0 = time.time()

df = pd.read_excel("data/payroll_2026_12.xlsx")
df["gross"] = df[EARN].sum(axis=1).round(2)
df["deducted"] = df[DEDUCT].sum(axis=1).round(2)
df["net"] = (df["gross"] - df["deducted"]).round(2)


def problem(row):
    blank = [c for c in EARN + DEDUCT if pd.isna(row[c])]
    if blank:
        return "blank " + ", ".join(blank)
    if row["net"] < 0:
        return f"net pay is negative ({row['net']:,.2f})"
    return ""


def money(value):
    return f"${value:,.2f}"


def payslip(row):
    pdf = FPDF(format="A4")
    pdf.add_page()
    pdf.set_font("Helvetica", "B", 16)
    pdf.cell(0, 9, COMPANY, new_x="LMARGIN", new_y="NEXT")
    pdf.set_font("Helvetica", size=11)
    pdf.cell(0, 6, f"Payslip for {PERIOD} - paid {PAY_DATE}",
             new_x="LMARGIN", new_y="NEXT")
    pdf.ln(4)
    for label, key in [("Name", "name"), ("Employee ID", "emp_id"),
                       ("Department", "department")]:
        pdf.cell(35, 6, label)
        pdf.cell(0, 6, str(row[key]), new_x="LMARGIN", new_y="NEXT")
    pdf.ln(4)
    with pdf.table(col_widths=(45, 30, 45, 30),
                   text_align=("LEFT", "RIGHT", "LEFT", "RIGHT")) as table:
        table.row(["Earnings", "Amount", "Deductions", "Amount"])
        for e, d in zip(EARN, DEDUCT):
            table.row([e.title(), money(row[e]), d.title(), money(row[d])])
        table.row(["Gross pay", money(row["gross"]),
                   "Total deductions", money(row["deducted"])])
    pdf.ln(6)
    pdf.set_font("Helvetica", "B", 14)
    pdf.cell(0, 11, f"Net pay: {money(row['net'])}", border=1, align="C")
    return bytes(pdf.output())


def save_locked(pdf_bytes, path, password):
    writer = PdfWriter(clone_from=BytesIO(pdf_bytes))
    writer.encrypt(user_password=password, owner_password=OWNER_PW,
                   algorithm="RC4-128")
    writer.write(path)


out = Path("out/payslips")
out.mkdir(parents=True, exist_ok=True)
df["problem"] = df.apply(problem, axis=1)
good, bad = df[df["problem"] == ""], df[df["problem"] != ""]
for _, row in good.iterrows():
    slug = re.sub(r"[^a-z0-9]+", "-", row["name"].lower()).strip("-")
    path = out / f"{row['emp_id']}_{slug}_2026-12.pdf"
    save_locked(payslip(row), path, row["date_of_birth"].strftime("%d%m%Y"))

good[["emp_id", "name", "department", "net"]].to_csv(
    "out/register.csv", index=False)
bad[["emp_id", "name", "problem"]].to_csv("out/exceptions.csv", index=False)
print(f"Read {len(df)} employees from data/payroll_2026_12.xlsx")
print(f"Created {len(list(out.glob('*.pdf')))} payslips in {out}/")
print(f"Total net pay: {money(good['net'].sum())}")
print(f"Held back {len(bad)} for review (out/exceptions.csv):")
for _, row in bad.iterrows():
    print(f"  {row['emp_id']}  {row['name']:<14} {row['problem']}")
print(f"Done in {time.time() - t0:.1f}s")

"""Opens every payslip again with pypdf and checks it against the register."""
import csv
import json
import re
from pathlib import Path

import pandas as pd
from pypdf import PdfReader

staff = pd.read_excel("data/payroll_2026_12.xlsx").set_index("emp_id")
register = pd.read_csv("out/register.csv").set_index("emp_id")
LABELS = ["Basic", "Overtime", "Bonus", "Tax", "Pension", "Other",
          "Gross pay", "Total deductions", "Net pay:"]

locked, pdf_total, texts = 0, 0.0, {}
for path in sorted(Path("out/payslips").glob("*.pdf")):
    emp_id = path.name.split("_")[0]
    reader = PdfReader(path)
    locked += reader.is_encrypted and not reader.decrypt("wrong")
    reader.decrypt(staff.loc[emp_id, "date_of_birth"].strftime("%d%m%Y"))
    text = reader.pages[0].extract_text()
    net = re.search(r"Net pay: \$([\d,]+\.\d\d)", text).group(1)
    pdf_total += float(net.replace(",", ""))
    texts[emp_id] = text

expected = register["net"].sum()
print(f"Checked {len(texts)} PDFs, {locked} refuse a wrong password")
print(f"Net pay read from PDFs:  ${pdf_total:,.2f}")
print(f"Net pay in register:     ${expected:,.2f}")
print("MATCH" if round(pdf_total, 2) == round(expected, 2) else "MISMATCH")

first = next(iter(texts))
print(f"\nText inside {first}'s payslip (unlocked with the right password):")
print("\n".join(texts[first].splitlines()[:8]))

with open("payslip_lines.csv", "w", newline="") as f:   # for the video
    w = csv.writer(f)
    w.writerow(["Line on payslip", "Amount read from PDF"])
    for label in LABELS:
        m = re.search(re.escape(label) + r"\s+(\$[\d,]+\.\d\d)", texts[first])
        w.writerow([label.rstrip(":"), m.group(1)])
by_dept = register.groupby("department")["net"].sum().sort_values()
json.dump([{"label": d, "value": round(float(v))}
           for d, v in by_dept[::-1].items()], open("bars_dept.json", "w"))

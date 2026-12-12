"""Create 12 synthetic payslip PDFs and the employee sheet (fixed seed)."""
import random
from pathlib import Path

import pandas as pd
from fpdf import FPDF

rng = random.Random(42)
FIRST = ["Ava", "Liam", "Noah", "Emma", "Mia", "Leo",
         "Zoe", "Owen", "Ivy", "Jack", "Ruby", "Finn"]
LAST = ["Clark", "Reyes", "Nguyen", "Patel", "Hughes", "Moore",
        "Singh", "Baker", "Lopez", "Evans", "Young", "Hall"]
MONTH = "2025-05"

rows = []
for i in range(12):
    gross = rng.randrange(2800, 6200, 50)
    tax = round(gross * 0.18, 2)
    rows.append({
        "employee_id": f"E{1001 + i}",
        "name": f"{FIRST[i]} {LAST[i]}",
        "email": f"{FIRST[i]}.{LAST[i]}@example.com".lower(),
        "gross": gross,
        "tax": tax,
        "net": round(gross - tax, 2),
    })
df = pd.DataFrame(rows)
df.to_excel("employees.xlsx", index=False)

out = Path("payslips")
out.mkdir(exist_ok=True)
for r in rows:
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Helvetica", "B", 20)
    pdf.cell(0, 12, "PAYSLIP - May 2025", new_x="LMARGIN", new_y="NEXT")
    pdf.set_font("Helvetica", size=12)
    for label, val in [("Employer", "Harbor Lane Ltd"),
                       ("Employee", r["name"]),
                       ("Employee ID", r["employee_id"]),
                       ("Gross pay", f"${r['gross']:,.2f}"),
                       ("Tax withheld", f"${r['tax']:,.2f}"),
                       ("Net pay", f"${r['net']:,.2f}")]:
        pdf.cell(0, 9, f"{label}: {val}", new_x="LMARGIN", new_y="NEXT")
    pdf.output(out / f"payslip_{r['employee_id']}_{MONTH}.pdf")

print(f"Created {len(rows)} payslip PDFs in {out}/")
print(f"Created employees.xlsx with {len(df)} rows "
      f"(columns: {', '.join(df.columns)})")

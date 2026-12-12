"""Prove the protected PDFs really are locked and still hold the same text."""
import csv
from pathlib import Path

from pypdf import PdfReader
from pypdf.errors import FileNotDecryptedError

pw = {r["employee_id"]: r["password"]
      for r in csv.DictReader(open("passwords.csv"))}
files = sorted(Path("protected").glob("*.pdf"))
checks = {"flagged as encrypted": 0, "blocked without a password": 0,
          "wrong password rejected": 0, "right password opens": 0,
          "text identical to original": 0}

for path in files:
    emp_id = path.name.split("_")[1]
    r = PdfReader(path)
    checks["flagged as encrypted"] += r.is_encrypted
    try:
        r.pages[0].extract_text()
    except FileNotDecryptedError:
        checks["blocked without a password"] += 1
    checks["wrong password rejected"] += not r.decrypt("not-the-password")
    checks["right password opens"] += bool(r.decrypt(pw[emp_id]))
    original = PdfReader(Path("payslips") / path.name)
    same = r.pages[0].extract_text() == original.pages[0].extract_text()
    checks["text identical to original"] += same

print(f"Checked {len(files)} protected files")
for label, count in checks.items():
    print(f"  {label:<28}{count}/{len(files)}")

"""Create a sample 'Work' folder with documents (synthetic placeholder content, fixed seed)."""
import os, random
from pathlib import Path

random.seed(5)
root = Path("Work")
for sub in ["Invoices", "Contracts", "Reports"]:
    (root / sub).mkdir(parents=True, exist_ok=True)
names = {"Invoices": [f"invoice_{n}.pdf" for n in range(1041, 1049)],
         "Contracts": ["supplier_agreement.docx", "lease.docx", "nda_kestrel.docx"],
         "Reports": ["q1_report.xlsx", "q2_report.xlsx", "budget_2026.xlsx", "notes.txt"]}
total = 0
for sub, files in names.items():
    for f in files:
        data = os.urandom(random.randint(2000, 20000))
        (root / sub / f).write_bytes(data)
        total += len(data)
print(f"Created {sum(len(v) for v in names.values())} files in Work/ ({total / 1024:.0f} KB)")

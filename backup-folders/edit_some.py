"""Simulates a day of work: edit two files, add one, delete one."""
from pathlib import Path
Path("Work/Reports/notes.txt").write_text("Updated meeting notes\n")
Path("Work/Reports/budget_2026.xlsx").write_bytes(b"new budget version " * 500)
Path("Work/Invoices/invoice_1049.pdf").write_bytes(b"%PDF new invoice " * 300)
Path("Work/Contracts/lease.docx").unlink()
print("Edited 2 files, added invoice_1049.pdf, deleted lease.docx")

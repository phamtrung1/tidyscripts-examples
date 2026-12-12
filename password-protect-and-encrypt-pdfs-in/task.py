"""Encrypt every payslip with its own random password (AES-256)."""
import csv
import secrets
from pathlib import Path

import pandas as pd
from pypdf import PdfWriter
from pypdf.constants import UserAccessPermissions

SRC, DST = Path("payslips"), Path("protected")
MONTH = "2025-05"
# No 0/O/1/l/I, so passwords are easy to read out or type.
ALPHABET = "ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnpqrstuvwxyz23456789"


def make_password(length=12):
    return "".join(secrets.choice(ALPHABET) for _ in range(length))


def protect(src, dst, user_pw, owner_pw):
    writer = PdfWriter(clone_from=src)
    writer.encrypt(
        user_password=user_pw,
        owner_password=owner_pw,
        permissions_flag=UserAccessPermissions.PRINT,
        algorithm="AES-256",
    )
    with open(dst, "wb") as f:
        writer.write(f)


employees = pd.read_excel("employees.xlsx")
DST.mkdir(exist_ok=True)
owner_pw = make_password(24)
secrets_rows, mail_rows = [], []

print("Encrypting payslips: AES-256, printing allowed, copy/edit blocked")
for n, emp in enumerate(employees.itertuples(index=False), 1):
    name = f"payslip_{emp.employee_id}_{MONTH}.pdf"
    user_pw = make_password()
    protect(SRC / name, DST / name, user_pw, owner_pw)
    secrets_rows.append([emp.employee_id, emp.email, user_pw])
    mail_rows.append([emp.employee_id, emp.name, emp.email, name])
    if n <= 3:
        print(f"  {emp.employee_id}  {name}  password: {len(user_pw)} chars")
print("  ...")

with open("passwords.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["employee_id", "email", "password"])
    w.writerows(secrets_rows)
Path("owner_key.txt").write_text(owner_pw)
with open("mail_list.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["employee_id", "name", "email", "file"])
    w.writerows(mail_rows)

print(f"Encrypted {len(mail_rows)} of {len(employees)} files into {DST}/")
print("Saved passwords.csv and owner_key.txt (keep both private)")
print("Saved mail_list.csv (no passwords inside)")

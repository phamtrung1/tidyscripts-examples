"""Gotcha: an owner password alone does not stop anyone from opening a PDF."""
from pypdf import PdfReader, PdfWriter
from pypdf.constants import UserAccessPermissions

src = "payslips/payslip_E1001_2025-05.pdf"
writer = PdfWriter(clone_from=src)
writer.encrypt(
    user_password="",
    owner_password="owner-only-secret",
    permissions_flag=UserAccessPermissions.PRINT,
    algorithm="AES-256",
)
with open("owner_only.pdf", "wb") as f:
    writer.write(f)

r = PdfReader("owner_only.pdf")
print("Encrypted with an owner password only (empty user password):")
print("  is_encrypted:", r.is_encrypted)
opened = bool(r.decrypt(""))
print("  opens with an empty password:", opened)
first_line = r.pages[0].extract_text().splitlines()[0]
print("  first line of text:", first_line)

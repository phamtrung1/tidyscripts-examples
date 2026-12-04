"""Lists the fillable fields inside a PDF form: name, type and label."""
import sys

from pypdf import PdfReader

KINDS = {"/Tx": "text", "/Btn": "checkbox", "/Ch": "choice",
         "/Sig": "signature"}

path = sys.argv[1] if len(sys.argv) > 1 else "forms/onboarding_form.pdf"
fields = PdfReader(path).get_fields() or {}
print(f"{path}: {len(fields)} fillable fields")
for name, field in fields.items():
    kind = KINDS.get(field.get("/FT"), "other")
    print(f"  {name:<14} {kind:<6} label: {field.get('/TU', '-')}")

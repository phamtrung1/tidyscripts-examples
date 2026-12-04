from pathlib import Path
from pypdf import PdfReader
for prefix in ["contoso", "fabrikam"]:
    path = sorted(Path("invoices").glob(f"{prefix}_*.pdf"))[0]
    print(f"--- {path.name}")
    print(PdfReader(path).pages[0].extract_text())

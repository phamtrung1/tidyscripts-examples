"""Why a loose regex is risky: pages that mention a second invoice number."""
import re

from pypdf import PdfReader

reader = PdfReader("batch_scan.pdf")
for n, page in enumerate(reader.pages, start=1):
    found = re.findall(r"INV-\d+", page.extract_text() or "")
    if len(set(found)) > 1:
        print(f"page {n}: loose pattern finds {sorted(set(found))}")
        print("  anchored 'Invoice No:' pattern finds only the first one")

from pathlib import Path
from pdf_tools import merge
invoices = sorted(Path("pdfs").glob("INV-*.pdf"))
pages = merge(invoices, "invoices_march.pdf")
print(f"Merged {len(invoices)} invoices into invoices_march.pdf ({pages} pages)")

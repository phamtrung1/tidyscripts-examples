from pathlib import Path
from pdf_tools import extract_pages, split_all
n = extract_pages("pdfs/handbook.pdf", 3, 4, "policies_only.pdf")
print(f"Extracted pages 3-4 into policies_only.pdf ({n} pages)")
total = split_all("pdfs/handbook.pdf", Path("pages"))
print(f"Split handbook.pdf into {total} single-page files:")
for p in sorted(Path("pages").iterdir()):
    print("  ", p.name)

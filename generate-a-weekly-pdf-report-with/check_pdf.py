"""Opens the finished PDF with pypdf and checks what is inside it."""
from pathlib import Path

from pypdf import PdfReader

path = sorted(Path("out").glob("weekly_report_*.pdf"))[-1]
reader = PdfReader(path)
page = reader.pages[0]
text = page.extract_text()
print(f"{path.name}: {len(reader.pages)} page(s), "
      f"{len(page.images)} embedded chart image(s)")
print("Text found on page 1:")
for line in text.splitlines()[:6]:
    print("  " + line)
for needle in ("Revenue", "Orders", "Region", "page 1"):
    print(f"  contains {needle!r}: {needle in text}")

"""Looks at every scanned page before we change anything."""
from pathlib import Path
from pypdf import PdfReader
from pagelib import describe

for path in sorted(Path("scans").glob("*.pdf")):
    infos = [describe(p) for p in PdfReader(path).pages]
    sideways = sum(i["rot"] != 0 for i in infos)
    blanks = sum(i["kind"] == "blank" for i in infos)
    print(f"{path.name}: {len(infos)} pages, {sideways} rotated, "
          f"{blanks} blank")
    if path.name != "lease_packet.pdf":
        continue
    print("  pos  rotation  kind   printed")
    for pos, i in enumerate(infos, start=1):
        num = i["num"] if i["num"] else "-"
        print(f"  {pos:>3}  {i['rot']:>8}  {i['kind']:<6} {num:>7}")

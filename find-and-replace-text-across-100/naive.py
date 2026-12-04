"""Shows why searching the raw XML misses text that Word displays."""
import zipfile
from pathlib import Path

from docx_tools import PARTS, visible_text

OLD = "Northwind Traders Ltd"
raw_hits = seen_hits = short_docs = 0
files = sorted(Path("contracts").glob("*.docx"))
for path in files:
    with zipfile.ZipFile(path) as z:
        raw = sum(z.read(n).decode("utf-8").count(OLD)
                  for n in z.namelist() if PARTS.match(n))
    seen = visible_text(path).count(OLD)
    raw_hits += raw
    seen_hits += seen
    short_docs += raw < seen
print(f"Searching {len(files)} files for '{OLD}'")
print(f"  plain search of the XML:  {raw_hits} matches")
print(f"  text a reader can see:    {seen_hits} matches")
print(f"  missed by plain search:   {seen_hits - raw_hits} "
      f"(in {short_docs} documents)")

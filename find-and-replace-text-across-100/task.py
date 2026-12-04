"""Find and replace across every contract. Originals are never modified."""
import csv
import hashlib
import io
import zipfile
from collections import Counter
from pathlib import Path

from docx_tools import update_docx, visible_text

RULES = [
    ("Northwind Traders Ltd", "Northwind Group Ltd"),
    ("14 Harbour Road, Leeds LS1 4AB", "2 Quayside Court, Leeds LS2 7PQ"),
    ("legal@northwind-traders.example", "legal@northwind-group.example"),
]
SRC, OUT = Path("contracts"), Path("updated")
files = sorted(SRC.glob("*.docx"))


def fingerprint():
    return {f.name: hashlib.sha256(f.read_bytes()).hexdigest() for f in files}


before = fingerprint()

print("Dry run (nothing is written):")
plan = Counter()
touched = Counter()
for f in files:
    for old, n in update_docx(f, io.BytesIO(), RULES).items():
        plan[old] += n
        touched[old] += n > 0
for old, new in RULES:
    print(f"  {old[:31]:<31} {plan[old]:>3} in {touched[old]:>3} files")

OUT.mkdir(exist_ok=True)
rows = []
for f in files:
    for old, n in update_docx(f, OUT / f.name, RULES).items():
        if n:
            rows.append([f.name, old, n])
with open("changes_log.csv", "w", newline="") as fh:
    writer = csv.writer(fh)
    writer.writerow(["file", "find", "replacements"])
    writer.writerows(rows)
print(f"Applied: {len(files)} copies in {OUT}/, {len(rows)} log rows")

broken = sum(zipfile.ZipFile(OUT / f.name).testzip() is not None
             for f in files)
left = Counter()
other_case = 0
for f in files:
    text = visible_text(OUT / f.name)
    for old, new in RULES:
        left[old] += text.count(old)
    other_case += text.lower().count(RULES[0][0].lower()) - text.count(
        RULES[0][0])
print("Check:")
print(f"  corrupt output files:       {broken}")
print(f"  old text still present:     {sum(left.values())}")
print(f"  originals unchanged:        {before == fingerprint()}")
print(f"  other-case variants left:   {other_case}")

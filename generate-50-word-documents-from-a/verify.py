"""Re-open every generated letter and check it against the sheet."""
import json
import xml.etree.ElementTree as ET
import zipfile
from collections import Counter
from pathlib import Path

import pandas as pd

W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"


def paragraphs(path):
    with zipfile.ZipFile(path) as z:
        root = ET.fromstring(z.read("word/document.xml"))  # must parse
    return ["".join(t.text or "" for t in p.iter(W + "t"))
            for p in root.iter(W + "p")]


sheet = pd.read_excel("data/new_hires.xlsx").set_index("employee_id")
files = sorted(Path("out/letters").glob("*.docx"))
problems, depts = [], Counter()
for f in files:
    row = sheet.loc[f.name.split("_")[0]]
    text = "\n".join(paragraphs(f))
    expect = [f"Dear {row.first_name},", f"${row.salary:,.0f}",
              row.job_title, row.manager]
    missing = [e for e in expect if e not in text]
    if "{{" in text or "}}" in text or missing:
        problems.append((f.name, missing))
    depts[row.department] += 1

print(f"Letters opened and parsed: {len(files)}")
print(f"Letters with problems:     {len(problems)}")
twins = [f.name for f in files if f.name.endswith("_Alex-Kim.docx")]
print("Files for Alex Kim:       ", ", ".join(twins))
for name, missing in problems:
    print("  ", name, missing)
json.dump([{"label": d, "value": n} for d, n in sorted(depts.items())],
          open("out/by_department.json", "w"))

sample = next(f for f in files if "Brien" in f.name)
print(f"\n--- {sample.name} ---")
for line in paragraphs(sample):
    print(line)

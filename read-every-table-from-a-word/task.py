import re
import zipfile
import xml.etree.ElementTree as ET
import pandas as pd

NS = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"


def text_of(el):
    return "\n".join("".join(t.text or "" for t in p.iter(NS + "t"))
                     for p in el.iter(NS + "p"))


def read_table(tbl):
    rows = []
    for tr in tbl.findall(NS + "tr"):
        row = []
        for tc in tr.findall(NS + "tc"):
            span = tc.find(f"{NS}tcPr/{NS}gridSpan")
            n = int(span.get(NS + "val")) if span is not None else 1
            row += [text_of(tc).strip()] * n
        rows.append(row)
    return rows


def to_number(col):
    clean = col.str.replace(r"[$,%]", "", regex=True)
    nums = pd.to_numeric(clean, errors="coerce")
    return nums if nums.notna().all() else col


with zipfile.ZipFile("report.docx") as z:
    root = ET.fromstring(z.read("word/document.xml"))

heading, found = "Untitled", []
for el in root.find(NS + "body"):
    if el.tag == NS + "p":
        style = el.find(f"{NS}pPr/{NS}pStyle")
        if style is not None and style.get(NS + "val").startswith("Head"):
            heading = text_of(el)
    elif el.tag == NS + "tbl":
        rows = read_table(el)
        if len(rows) > 1 and len(set(rows[0])) == 1:
            print(f"  merged title row dropped: {rows[0][0]!r}")
            rows = rows[1:]
        df = pd.DataFrame(rows[1:], columns=rows[0])
        found.append((heading, df.apply(to_number)))

print(f"Found {len(found)} tables")
index = []
with pd.ExcelWriter("tables.xlsx", engine="openpyxl") as xl:
    for i, (title, df) in enumerate(found, 1):
        name = re.sub(r"^\d+\.\s*", "", title)[:25]
        name = f"T{i} {name}"
        df.to_excel(xl, sheet_name=name, index=False)
        index.append({"sheet": name, "rows": len(df), "cols": len(df.columns)})
        print(f"  {name}: {len(df)} rows x {len(df.columns)} cols")
    pd.DataFrame(index).to_excel(xl, sheet_name="Index", index=False)
    for ws in xl.book.worksheets:
        for col in ws.columns:
            ws.column_dimensions[col[0].column_letter].width = 18

total = sum(len(df) for _, df in found)
print(f"Saved tables.xlsx: {len(found) + 1} sheets, {total} data rows")

import re
from datetime import datetime
from pathlib import Path
import pandas as pd
from pypdf import PdfReader

PATTERNS = {
    "invoice": r"(?:Invoice No:|Number)\s*(INV-\d+)",
    "date": r"(?:Invoice Date:|Date)\s*([\d/-]{8,10})",
    "total": r"(?:Total Due:\s*\$|AMOUNT DUE\s*USD\s*)([\d,]+\.\d{2})",
}
LINE = re.compile(r"(\d+) x ([\d,]+\.\d{2})|(\d+) .+? @ ([\d,]+\.\d{2})")

def parse(path):
    text = PdfReader(path).pages[0].extract_text() or ""
    row = {"file": path.name, "vendor": text.split("\n")[0].split(" - ")[0].title() if text else ""}
    for field, pattern in PATTERNS.items():
        m = re.search(pattern, text)
        row[field] = m.group(1) if m else None
    if row["date"]:
        row["date"] = datetime.strptime(row["date"], "%m/%d/%Y" if "/" in row["date"] else "%Y-%m-%d").date()
    if row["total"]:
        row["total"] = float(row["total"].replace(",", ""))
        lines = [(int(a or c), float((b or d).replace(",", ""))) for a, b, c, d in LINE.findall(text)]
        row["lines_sum"] = round(sum(q * p for q, p in lines), 2)
    return row

df = pd.DataFrame(parse(p) for p in sorted(Path("invoices").glob("*.pdf")))
problem = df["total"].isna() | (df["total"] != df["lines_sum"])
df["status"] = "ok"
df.loc[df["total"].isna(), "status"] = "no text (scanned?)"
df.loc[df["total"].notna() & problem, "status"] = "total != line items"

print(f"PDFs: {len(df)} · extracted OK: {(df['status'] == 'ok').sum()} · need review: {problem.sum()}")
print(df[df["status"] == "ok"].head(5).drop(columns="file").to_string(index=False))
print("\nNEED REVIEW")
print(df[problem][["file", "total", "lines_sum", "status"]].to_string(index=False))
with pd.ExcelWriter("invoices.xlsx") as xl:
    df[~problem].drop(columns="status").to_excel(xl, sheet_name="Invoices", index=False)
    df[problem].to_excel(xl, sheet_name="Review", index=False)

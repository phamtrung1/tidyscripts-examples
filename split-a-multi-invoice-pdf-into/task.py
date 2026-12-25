"""Split batch_scan.pdf into one PDF per invoice number."""
import csv
import re
from pathlib import Path

from pypdf import PdfReader, PdfWriter

INV = re.compile(r"Invoice No:\s*(INV-\d+)")
PAGE = re.compile(r"Page (\d+) of (\d+)")
VENDOR = re.compile(r"Vendor:\s*(.+)")
OUT = Path("invoices")


def classify(text, current):
    """Return (invoice number or None, why)."""
    m = INV.search(text)
    if m:
        return m.group(1), "number"
    p = PAGE.search(text)
    if p and int(p.group(1)) > 1 and current:
        return current, "continued"
    return None, "no text" if not text.strip() else "unreadable"


def group_pages(reader):
    groups, review, current = [], [], None
    for n, page in enumerate(reader.pages, start=1):
        text = page.extract_text() or ""
        inv, why = classify(text, current)
        if inv is None:
            review.append((n, why))
            current = None
            continue
        if inv != current:
            of = PAGE.search(text)
            vendor = VENDOR.search(text)
            groups.append({"no": inv, "pages": [], "of": int(of.group(2)),
                           "vendor": vendor.group(1).strip()})
            current = inv
        groups[-1]["pages"].append(n)
        if why == "continued":
            print(f"  page {n}: no number, joined {inv} (Page k of N)")
    return groups, review


def save(reader, pages, path):
    writer = PdfWriter()
    for n in pages:
        writer.add_page(reader.pages[n - 1])
    writer.write(path)


reader = PdfReader("batch_scan.pdf")
print(f"Reading batch_scan.pdf: {len(reader.pages)} pages")
groups, review = group_pages(reader)

OUT.mkdir(exist_ok=True)
seen, index, written = {}, [], 0
for g in groups:
    seen[g["no"]] = seen.get(g["no"], 0) + 1
    suffix = "" if seen[g["no"]] == 1 else f"_copy{seen[g['no']]}"
    name = f"{g['no']}{suffix}.pdf"
    save(reader, g["pages"], OUT / name)
    ok = len(g["pages"]) == g["of"]
    written += len(g["pages"])
    status = "OK" if ok else f"CHECK (expected {g['of']})"
    index.append([name, g["no"], g["vendor"], len(g["pages"]), status])
    print(f"{name:<20} {g['vendor']:<20} {len(g['pages'])} pg  {status}")

for n, why in review:
    name = f"REVIEW_page{n:02d}.pdf"
    save(reader, [n], OUT / name)
    written += 1
    index.append([name, "", "", 1, f"REVIEW ({why})"])
    print(f"{name:<20} {'-':<20} 1 pg  REVIEW ({why})")

with open(OUT / "index.csv", "w", newline="") as f:
    wr = csv.writer(f)
    wr.writerow(["file", "invoice", "vendor", "pages", "status"])
    wr.writerows(index)

print(f"\nPages in: {len(reader.pages)}  pages out: {written}  "
      f"{'MATCH' if written == len(reader.pages) else 'MISMATCH'}")
print(f"Unique invoices: {len(seen)}  duplicate copies: "
      f"{len(groups) - len(seen)}  need review: {len(review)}")

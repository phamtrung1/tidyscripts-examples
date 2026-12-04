import re
from pathlib import Path
from pypdf import PdfReader, PdfWriter

def merge(paths, target):
    writer = PdfWriter()
    for path in paths:
        writer.append(path)
    writer.write(target)
    return len(writer.pages)

def extract_pages(source, first, last, target):
    reader, writer = PdfReader(source), PdfWriter()
    for page in reader.pages[first - 1:last]:
        writer.add_page(page)
    writer.write(target)
    return len(writer.pages)

def split_all(source, folder):
    folder.mkdir(exist_ok=True)
    reader = PdfReader(source)
    for i, page in enumerate(reader.pages, 1):
        writer = PdfWriter()
        writer.add_page(page)
        writer.write(folder / f"{Path(source).stem}_p{i}.pdf")
    return len(reader.pages)

FIELDS = {"number": r"Invoice number: (\S+)", "client": r"Client: (.+)",
          "date": r"Date: (\d{4}-\d{2}-\d{2})", "total": r"Total due: \$([\d,.]+)"}

def read_invoice(path):
    text = "\n".join(page.extract_text() or "" for page in PdfReader(path).pages)
    row = {}
    for field, pattern in FIELDS.items():
        match = re.search(pattern, text)
        row[field] = match.group(1).strip() if match else None
    return row

from pypdf import PdfReader
path = "invoices/tailspin_INV-20260018.pdf"
page = PdfReader(path).pages[0]
print(f"{path}: extract_text() -> {page.extract_text()!r}")
print("images on the page:", len(page.images))

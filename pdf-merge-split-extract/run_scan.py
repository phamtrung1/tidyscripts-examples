from pypdf import PdfReader
text = PdfReader("pdfs/scanned_receipt.pdf").pages[0].extract_text()
print(f"Characters of text found: {len(text.strip())}")
print("This page is an image. Text extraction needs OCR (for example Tesseract).")

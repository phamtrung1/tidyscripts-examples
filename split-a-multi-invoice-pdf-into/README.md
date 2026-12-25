# Split a Multi-Invoice PDF into Separate Files by Invoice Number with Python (pypdf)

▶ **Video:** https://www.youtube.com/watch?v=2ALGzJV_eg8 (published 2026-12-30)

A scanner or an email export gives you one big PDF with many invoices inside, and someone has to cut it up by hand. In this video we write a short Python script with pypdf that reads every page, finds the invoice number, groups the pages, and saves one PDF per invoice. It also checks page counts, keeps resent duplicates instead of overwriting them, and flags pages with no text layer for review (where OCR such as Tesseract comes in). The PDF is synthetic and generated with a fixed seed, so you can reproduce every number shown.

## Run it

```bash
pip install -r ../requirements.txt
cd split-a-multi-invoice-pdf-into
python make_data.py
python gotcha.py
python task.py
python export_visuals.py
```

Python 3.10+, pip install pypdf fpdf2 pillow. The demo PDF has a text layer; the photo-style page shows why OCR (for example Tesseract) is a separate step that is not run here.

Every demo creates its own synthetic sample data, so you can run it safely in this folder.

## Further reading

- [pypdf: PdfReader and extract_text](https://pypdf.readthedocs.io/en/stable/modules/PdfReader.html)
- [pypdf: PdfWriter](https://pypdf.readthedocs.io/en/stable/modules/PdfWriter.html)
- [pypdf: Extract text from a PDF](https://pypdf.readthedocs.io/en/stable/user/extract-text.html)
- [Python re module](https://docs.python.org/3/library/re.html)
- [Tesseract OCR documentation](https://tesseract-ocr.github.io/tessdoc/)

---
More tutorials: [Tidy Scripts on YouTube](https://www.youtube.com/@tidyscripts) · Subscribe for new Python office-automation tutorials every day.

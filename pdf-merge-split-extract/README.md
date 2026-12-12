# Merge, Split and Extract Text from PDFs with Python (pypdf) — Invoices to CSV

▶ **Video:** https://www.youtube.com/watch?v=T-rEExsX9k4 (published 2026-12-01)

PDF chores eat time in every office: combining invoices for the accountant, pulling two pages out of a long handbook, or typing totals from a stack of PDFs into a spreadsheet. In this video we write four small Python functions with pypdf that merge, extract, split and read PDFs, then turn three invoices into a CSV file. We also show where text extraction stops working: a scanned page that contains no text at all. The sample PDFs are generated for the demo, and every result on screen is the real output of the run.

## Run it

```bash
pip install -r ../requirements.txt
cd pdf-merge-split-extract
python make_pdfs.py
python run_merge.py
python run_split.py
python run_extract.py
python run_scan.py
```

Requires pypdf (pip install pypdf). Sample PDFs were generated with fpdf2 and Pillow.

Every demo creates its own synthetic sample data, so you can run it safely in this folder.

## Further reading

- [pypdf documentation](https://pypdf.readthedocs.io/en/stable/)
- [pypdf: Merging PDF files](https://pypdf.readthedocs.io/en/stable/user/merging-pdfs.html)
- [pypdf: Extract text from a PDF](https://pypdf.readthedocs.io/en/stable/user/extract-text.html)
- [Python re module](https://docs.python.org/3/library/re.html)
- [Tesseract OCR](https://github.com/tesseract-ocr/tesseract)

---
More tutorials: [Tidy Scripts on YouTube](https://www.youtube.com/@tidyscripts) · Subscribe for a new Python office-automation video every Monday, Wednesday and Friday.

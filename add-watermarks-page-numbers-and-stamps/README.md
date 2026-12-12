# Add Watermarks, Page Numbers and Stamps to PDFs with Python (pypdf + fpdf2)

▶ **Video:** https://www.youtube.com/watch?v=zSUgz50hjUw (published 2027-02-24)

Contracts need a CONFIDENTIAL watermark, minutes need Page X of N, and invoices need a PAID or APPROVED stamp. Doing that file by file in a PDF editor is slow and easy to get wrong. In this video we write one short Python script with fpdf2 and pypdf that builds a transparent overlay for every page, merges it onto the original and processes a whole folder in one run. The PDFs are synthetic (generated with a fixed seed), and every number on screen comes from the real run.

## Run it

```bash
pip install -r ../requirements.txt
cd add-watermarks-page-numbers-and-stamps
python make_data.py
python task.py
python export_visuals.py
```

Runs with Python 3.10+, pypdf and fpdf2 (pip install pypdf fpdf2). Originals are never modified.

Every demo creates its own synthetic sample data, so you can run it safely in this folder.

## Further reading

- [pypdf: Merging PDF files and pages (merge_page)](https://pypdf.readthedocs.io/en/stable/user/merging-pdfs.html)
- [pypdf: Adding a watermark / stamp](https://pypdf.readthedocs.io/en/stable/user/add-watermark.html)
- [fpdf2 documentation](https://py-pdf.github.io/fpdf2/)
- [fpdf2: Transformations (rotation)](https://py-pdf.github.io/fpdf2/Transformations.html)
- [fpdf2: Transparency (local_context, fill_opacity)](https://py-pdf.github.io/fpdf2/Transparency.html)

---
More tutorials: [Tidy Scripts on YouTube](https://www.youtube.com/@tidyscripts) · Subscribe for a new Python office-automation video every Monday, Wednesday and Friday.

# Compress Large PDFs with Python Before Emailing Them (pypdf + Pillow)

▶ **Video:** https://www.youtube.com/watch?v=FSn2OIaVS5A (published 2026-12-30)

Scanned PDFs are often too large to email, because a scanner stores a high-resolution photo of every page. In this video we write a short Python script with pypdf and Pillow that opens a copy of each PDF, resizes and re-encodes the page images, checks the result against a 10 MB attachment budget, and never makes a file bigger than it was. We verify page counts afterwards, compare five size/quality settings on the same scan, and cover the real limits: lossy images, OCR, digital signatures and text-only PDFs. All sample files are synthetic (fixed seed), and every number on screen comes from the real run.

## Run it

```bash
pip install -r ../requirements.txt
cd compress-large-pdfs-with-python-before
python make_data.py
python task.py
python check.py
python sweep.py
```

Python 3.10+ with pypdf and Pillow (pip install pypdf pillow). fpdf2 is only used to generate the sample files.

Every demo creates its own synthetic sample data, so you can run it safely in this folder.

## Further reading

- [pypdf: Reduce file size](https://pypdf.readthedocs.io/en/stable/user/file-size.html)
- [pypdf: PdfWriter (clone_from, compress_identical_objects)](https://pypdf.readthedocs.io/en/stable/modules/PdfWriter.html)
- [pypdf: Working with images](https://pypdf.readthedocs.io/en/stable/user/extract-images.html)
- [Pillow: Image.thumbnail](https://pillow.readthedocs.io/en/stable/reference/Image.html#PIL.Image.Image.thumbnail)
- [Pillow: JPEG save options (quality)](https://pillow.readthedocs.io/en/stable/handbook/image-file-formats.html#jpeg)
- [fpdf2 documentation](https://py-pdf.github.io/fpdf2/)

---
More tutorials: [Tidy Scripts on YouTube](https://www.youtube.com/@tidyscripts) · Subscribe for new Python office-automation tutorials every day.

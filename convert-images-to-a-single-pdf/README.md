# Images to PDF with Python: Combine Receipt Photos and Scans into One PDF (Pillow)

▶ **Video:** https://www.youtube.com/watch?v=kcp1UgzIbi8 (published 2026-12-29)

Expense claims usually want one PDF, but receipts arrive as phone photos, scans and screenshots. In this video we write one short Python script with Pillow that turns a whole folder of receipt images into a single PDF: numbers sorted like a human would (2 before 10), sideways phone photos turned upright using their EXIF tag, transparent screenshots put on a white background, huge photos shrunk onto identical Letter pages, broken files skipped and reported, plus a CSV index of which page came from which file. We then open the result with pypdf to check it. The receipts are synthetic (generated with a fixed seed), so every number on screen is the real output of the run. Limitations covered: the PDF is image-only (not searchable without OCR such as Tesseract), pages are JPEG-compressed, and iPhone HEIC files need an extra plugin.

## Run it

```bash
pip install -r ../requirements.txt
cd convert-images-to-a-single-pdf
python make_receipts.py
python images_to_pdf.py
python check_pdf.py
python alpha_gotcha.py
```

Python 3.10+, Pillow for the conversion and pypdf for the check (pip install pillow pypdf). Use A4 by changing the PAGE line.

Every demo creates its own synthetic sample data, so you can run it safely in this folder.

## Further reading

- [Pillow: Image file formats, PDF (save_all, append_images, resolution)](https://pillow.readthedocs.io/en/stable/handbook/image-file-formats.html#pdf)
- [Pillow: ImageOps.exif_transpose](https://pillow.readthedocs.io/en/stable/reference/ImageOps.html#PIL.ImageOps.exif_transpose)
- [Pillow: Image.thumbnail](https://pillow.readthedocs.io/en/stable/reference/Image.html#PIL.Image.Image.thumbnail)
- [Pillow: Image.paste with a mask](https://pillow.readthedocs.io/en/stable/reference/Image.html#PIL.Image.Image.paste)
- [pypdf: PdfReader](https://pypdf.readthedocs.io/en/stable/modules/PdfReader.html)
- [pillow-heif (opening HEIC photos in Pillow)](https://pypi.org/project/pillow-heif/)
- [Tesseract OCR documentation](https://tesseract-ocr.github.io/)

---
More tutorials: [Tidy Scripts on YouTube](https://www.youtube.com/@tidyscripts) · Subscribe for new Python office-automation tutorials every day.

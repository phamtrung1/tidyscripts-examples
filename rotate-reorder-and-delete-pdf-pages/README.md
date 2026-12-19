# pypdf Rotate Pages: Rotate, Reorder and Delete PDF Pages in Bulk

▶ **Video:** https://www.youtube.com/watch?v=bTnhl9__PMQ (published 2026-12-27)

Scanners hand you PDFs with sideways pages, blank backs of sheets and pages in the wrong order. In this video we write a short Python script with pypdf that audits every page of a batch of scans, rotates flagged pages upright, deletes blank pages, puts pages back in order by their printed page number, and then reopens the result to verify it. We also cover the limits: the rotation flag only fixes what the scanner flagged, blank detection needs a threshold you should test, and real scans need OCR such as Tesseract before page numbers can be read. The scans are synthetic (generated with a fixed seed) so every number on screen is reproducible.

## Run it

```bash
pip install -r ../requirements.txt
cd rotate-reorder-and-delete-pdf-pages
python make_data.py
python audit.py
python task.py
python export_visuals.py
```

Requires pypdf and Pillow (pip install pypdf pillow). fpdf2 is only used to generate the sample scans.

Every demo creates its own synthetic sample data, so you can run it safely in this folder.

## Further reading

- [pypdf documentation](https://pypdf.readthedocs.io/en/stable/)
- [pypdf: PageObject (rotate, rotation, images)](https://pypdf.readthedocs.io/en/stable/modules/PageObject.html)
- [pypdf: PdfWriter](https://pypdf.readthedocs.io/en/stable/modules/PdfWriter.html)
- [Pillow documentation](https://pillow.readthedocs.io/en/stable/)
- [Python re module](https://docs.python.org/3/library/re.html)
- [Tesseract OCR](https://github.com/tesseract-ocr/tesseract)

---
More tutorials: [Tidy Scripts on YouTube](https://www.youtube.com/@tidyscripts) · Subscribe for new Python office-automation tutorials every day.

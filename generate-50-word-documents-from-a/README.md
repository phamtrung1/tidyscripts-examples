# Generate 50 Word Documents from a Template with Python (No Word Needed)

▶ **Video:** https://www.youtube.com/watch?v=X_KO7Tf3fYo (published 2027-01-11)

Offer letters, certificates and contracts usually start as one Word template and a spreadsheet of names. In this video we write a short Python script that fills a {{placeholder}} template once for every spreadsheet row and saves one .docx per person: 50 letters from 52 rows, with the 2 incomplete rows skipped and logged. Along the way we open up a .docx to see what it really is (a zip of XML files), deal with the two classic traps, placeholders that Word splits into pieces and characters like & that break the file, refuse to run when the template contains a misspelled placeholder, and re-open every finished letter to check it against the spreadsheet. We build and fill the Word files with Python's standard library rather than python-docx; python-docx is the better tool when you need to add tables or change styles. The template and the people are synthetic (fixed seed), so you can reproduce every number shown. Limitations covered: formatting inside a placeholder, text boxes, tracked changes, and PDF conversion.

## Run it

```bash
pip install -r ../requirements.txt
cd generate-50-word-documents-from-a
python make_template.py
python make_data.py
python gotcha_split.py
python gotcha_escape.py
python generate.py
python verify.py
python make_typo.py
```

Runs with Python 3.10+ plus pandas and openpyxl (pip install pandas openpyxl) for reading the spreadsheet. The Word files are built and filled with the standard library only (zipfile, re, xml).

Every demo creates its own synthetic sample data, so you can run it safely in this folder.

## Further reading

- [Microsoft Learn: Structure of a WordprocessingML document](https://learn.microsoft.com/en-us/office/open-xml/word/structure-of-a-wordprocessingml-document)
- [Microsoft Learn: Working with runs (Open XML)](https://learn.microsoft.com/en-us/office/open-xml/word/working-with-runs)
- [ECMA-376 Office Open XML File Formats](https://ecma-international.org/publications-and-standards/standards/ecma-376/)
- [Python zipfile module](https://docs.python.org/3/library/zipfile.html)
- [Python xml.sax.saxutils (escape, unescape)](https://docs.python.org/3/library/xml.sax.utils.html)
- [Python xml.etree.ElementTree](https://docs.python.org/3/library/xml.etree.elementtree.html)
- [pandas.read_excel](https://pandas.pydata.org/docs/reference/api/pandas.read_excel.html)
- [python-docx documentation (alternative for tables and styles)](https://python-docx.readthedocs.io/en/latest/)

---
More tutorials: [Tidy Scripts on YouTube](https://www.youtube.com/@tidyscripts) · Subscribe for a new Python office-automation video every Monday, Wednesday and Friday.

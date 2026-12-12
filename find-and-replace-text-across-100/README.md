# Find and Replace Text Across 100 Word Documents with Python (Safely, No Extra Libraries)

▶ **Video:** https://www.youtube.com/watch?v=r6dkeZSgtYM (published 2027-02-19)

Your company changes its legal name, moves office, or switches the contact email, and now a hundred contracts and templates are out of date. Opening them one by one is slow, and a simple text search quietly misses text that Word has split into pieces. In this video we write a short Python script, using only the standard library, that replaces text in body, headers and footers across a whole folder of .docx files. It runs a dry run first, writes updated copies, never touches the originals, and keeps a CSV log of every change. The contracts are synthetic (generated with a fixed seed) so you can reproduce every number shown.

## Run it

```bash
pip install -r ../requirements.txt
cd find-and-replace-text-across-100
python make_data.py
python naive.py
python task.py
head -n 6 changes_log.csv
python export_visuals.py
```

Standard library only (zipfile, re, html, csv). Python 3.10+. A .docx file is a zip archive of XML parts.

Every demo creates its own synthetic sample data, so you can run it safely in this folder.

## Further reading

- [zipfile — Work with ZIP archives](https://docs.python.org/3/library/zipfile.html)
- [re — Regular expression operations](https://docs.python.org/3/library/re.html)
- [html.escape and html.unescape](https://docs.python.org/3/library/html.html)
- [Working with runs (Open XML SDK)](https://learn.microsoft.com/en-us/office/open-xml/word/working-with-runs)
- [ECMA-376: Office Open XML file formats](https://ecma-international.org/publications-and-standards/standards/ecma-376/)
- [python-docx documentation](https://python-docx.readthedocs.io/en/latest/)

---
More tutorials: [Tidy Scripts on YouTube](https://www.youtube.com/@tidyscripts) · Subscribe for a new Python office-automation video every Monday, Wednesday and Friday.

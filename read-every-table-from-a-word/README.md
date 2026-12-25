# Word Tables to Excel with Python: Extract Every Table from a .docx

▶ **Video:** https://www.youtube.com/watch?v=mqwAX-OaTUE (published 2026-12-30)

Someone sends you a Word report with five tables inside, and you need the numbers in Excel. Copying each table by hand is slow, and the numbers arrive as text with dollar signs. In this video we write a short Python script that opens a .docx file, finds every table, keeps the heading above it as the sheet name, converts text like $54,000 into real numbers and writes one Excel sheet per table. The report is synthetic (generated with a fixed seed), and every number shown comes from the real run.

## Run it

```bash
pip install -r ../requirements.txt
cd read-every-table-from-a-word
python make_data.py
python task.py
python export_visuals.py
```

Standard library (zipfile, xml.etree) plus pandas and openpyxl (pip install pandas openpyxl). No python-docx needed.

Every demo creates its own synthetic sample data, so you can run it safely in this folder.

## Further reading

- [zipfile - Work with ZIP archives](https://docs.python.org/3/library/zipfile.html)
- [xml.etree.ElementTree](https://docs.python.org/3/library/xml.etree.elementtree.html)
- [pandas.to_numeric](https://pandas.pydata.org/docs/reference/api/pandas.to_numeric.html)
- [pandas.ExcelWriter](https://pandas.pydata.org/docs/reference/api/pandas.ExcelWriter.html)
- [python-docx: Working with tables](https://python-docx.readthedocs.io/en/latest/user/quickstart.html#adding-a-table)
- [Office Open XML (ECMA-376) overview](https://ecma-international.org/publications-and-standards/standards/ecma-376/)

---
More tutorials: [Tidy Scripts on YouTube](https://www.youtube.com/@tidyscripts) · Subscribe for new Python office-automation tutorials every day.

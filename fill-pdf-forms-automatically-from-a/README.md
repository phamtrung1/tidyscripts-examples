# Fill PDF Forms Automatically from a Spreadsheet with Python (pypdf)

▶ **Video:** https://www.youtube.com/watch?v=nQQJpqBBxSc (published 2027-01-08)

Typing the same spreadsheet rows into the same PDF form, one copy per person, is slow and easy to get wrong. In this video we use pandas and pypdf to fill one copy of a fillable PDF form for every row of an Excel sheet. We start by listing the form's real field names, map spreadsheet columns to them, skip rows with missing required data, flag text that is too long for its box, read every finished PDF back to check it, and finally flatten a form so the values can no longer be edited. We also cover a common snag: employee IDs that lose their leading zeros. The form and the spreadsheet are synthetic (generated with a fixed seed), so you can reproduce every number shown. Limitations covered: XFA forms, checkboxes, non-Latin characters and signatures.

## Run it

```bash
pip install -r ../requirements.txt
cd fill-pdf-forms-automatically-from-a
python make_form.py
python list_fields.py
python make_data.py
python gotcha_ids.py
python fill_forms.py
python check_forms.py
python flatten_one.py
```

Everything runs with Python 3.12, pandas, openpyxl, pypdf and fpdf2 (pip install pandas openpyxl pypdf fpdf2). fpdf2 is only used to draw the demo form and to measure text width.

Every demo creates its own synthetic sample data, so you can run it safely in this folder.

## Further reading

- [pypdf: Interactions with PDF Forms](https://pypdf.readthedocs.io/en/stable/user/forms.html)
- [pypdf PdfWriter (update_page_form_field_values, remove_annotations)](https://pypdf.readthedocs.io/en/stable/modules/PdfWriter.html)
- [pypdf PdfReader (get_fields, get_form_text_fields)](https://pypdf.readthedocs.io/en/stable/modules/PdfReader.html)
- [pandas.read_excel](https://pandas.pydata.org/docs/reference/api/pandas.read_excel.html)
- [Python str.zfill](https://docs.python.org/3/library/stdtypes.html#str.zfill)
- [fpdf2 API reference (get_string_width)](https://py-pdf.github.io/fpdf2/fpdf/fpdf.html)
- [PDF 32000-1:2008, section 12.7 Interactive Forms (Adobe)](https://opensource.adobe.com/dc-acrobat-sdk-docs/pdfstandards/PDF32000_2008.pdf)

---
More tutorials: [Tidy Scripts on YouTube](https://www.youtube.com/@tidyscripts) · Subscribe for a new Python office-automation video every Monday, Wednesday and Friday.

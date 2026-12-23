# Generate PDF Invoices from Excel with Python (fpdf2 + pandas)

▶ **Video:** https://www.youtube.com/watch?v=O-uYcXnrJgM (published 2026-12-27)

If you send invoices from an Excel sheet, you can stop retyping them into a Word template. In this video we generate a PDF invoice in Python for every invoice number in a workbook: pandas reads the rows and groups them, fpdf2 draws the logo, the address block, a line-item table with automatic page breaks, a page-number footer, tax and a total. Then pypdf reads every PDF back and checks each total against the spreadsheet. The data is synthetic (fixed seed) and every result on screen is the real output of the run. The tax rate and layout are demo choices, not legal or tax advice.

## Run it

```bash
pip install -r ../requirements.txt
cd create-professional-pdf-invoices-from-excel
python make_data.py
python task.py
python verify.py
ls invoices
```

Python 3 with pandas, openpyxl, fpdf2, pypdf and pillow (pip install pandas openpyxl fpdf2 pypdf pillow). The sample data is synthetic.

Every demo creates its own synthetic sample data, so you can run it safely in this folder.

## Further reading

- [fpdf2 documentation](https://py-pdf.github.io/fpdf2/)
- [fpdf2: Tables](https://py-pdf.github.io/fpdf2/Tables.html)
- [fpdf2: Page breaks, headers and footers](https://py-pdf.github.io/fpdf2/PageBreaks.html)
- [fpdf2: Unicode and TrueType fonts](https://py-pdf.github.io/fpdf2/Unicode.html)
- [pandas.read_excel](https://pandas.pydata.org/docs/reference/api/pandas.read_excel.html)
- [pypdf: Extract text from a PDF](https://pypdf.readthedocs.io/en/stable/user/extract-text.html)
- [Python decimal module](https://docs.python.org/3/library/decimal.html)

---
More tutorials: [Tidy Scripts on YouTube](https://www.youtube.com/@tidyscripts) · Subscribe for new Python office-automation tutorials every day.

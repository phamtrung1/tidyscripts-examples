# Turn 100 Invoice PDFs into One Spreadsheet with Python (pypdf + regex) — and Catch the Errors

▶ **Video:** https://www.youtube.com/watch?v=e_1We_0eXIE (published 2027-02-01)

A folder of 100 supplier invoices, and someone has to type the invoice number, date and total of each one into a spreadsheet. In this video Python does it: pypdf extracts the text, a few regular expressions find the fields in two different invoice layouts, the line items are added up to check each total, and the result goes into an Excel file with a separate Review sheet. On camera, the script finds a vendor's arithmetic error worth exactly 100 dollars and two scanned invoices that contain no text at all. All vendors and invoices in the demo are fictional; every result on screen is the real output.

## Run it

```bash
pip install -r ../requirements.txt
cd invoice-pdfs-to-spreadsheet
python make_invoices.py
python peek_text.py
python scan_gotcha.py
python extract.py
python by_vendor.py
```

Requires pypdf, pandas and openpyxl (pip install pypdf pandas openpyxl). Works for PDFs exported from software (with a text layer); scanned invoices need OCR or manual entry.

Every demo creates its own synthetic sample data, so you can run it safely in this folder.

## Further reading

- [pypdf: Extract text from a PDF](https://pypdf.readthedocs.io/en/stable/user/extract-text.html)
- [Python re module](https://docs.python.org/3/library/re.html)
- [datetime.strptime format codes](https://docs.python.org/3/library/datetime.html#format-codes)
- [pandas.ExcelWriter](https://pandas.pydata.org/docs/reference/api/pandas.ExcelWriter.html)

---
More tutorials: [Tidy Scripts on YouTube](https://www.youtube.com/@tidyscripts) · Subscribe for a new Python office-automation video every Monday, Wednesday and Friday.

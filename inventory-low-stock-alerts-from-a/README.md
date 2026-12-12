# Inventory Low-Stock Alerts from a Spreadsheet with Python (pandas + openpyxl)

▶ **Video:** https://www.youtube.com/watch?v=ccPsPjPAPqU (published 2027-01-15)

If your stock lives in a spreadsheet, the usual way to find out something ran out is a customer asking for it. In this video we write a short Python script that reads the stock sheet, cleans the numbers people type by hand, works out how many days each item will last, and flags anything out of stock, below its reorder point, or impossible to judge. It writes a colour-coded Excel file, drafts an alert email only for items that are new since the last run, and stays quiet when nothing has changed. The workbook is synthetic, so you can rebuild it and reproduce every number on screen.

## Run it

```bash
pip install -r ../requirements.txt
cd inventory-low-stock-alerts-from-a
python make_data.py
python peek.py
python naive.py
python alerts.py
python export_visuals.py
python alerts.py
python next_day.py
python alerts.py
```

Python 3.10+ with pandas and openpyxl (pip install pandas openpyxl). The email is drafted to a .eml file, not sent.

Every demo creates its own synthetic sample data, so you can run it safely in this folder.

## Further reading

- [pandas.read_excel (dtype, na_values)](https://pandas.pydata.org/docs/reference/api/pandas.read_excel.html)
- [pandas.to_numeric (errors='coerce')](https://pandas.pydata.org/docs/reference/api/pandas.to_numeric.html)
- [pandas.ExcelWriter](https://pandas.pydata.org/docs/reference/api/pandas.ExcelWriter.html)
- [openpyxl styles: PatternFill](https://openpyxl.readthedocs.io/en/stable/styles.html)
- [email.message.EmailMessage](https://docs.python.org/3/library/email.message.html)
- [smtplib (for actually sending the email)](https://docs.python.org/3/library/smtplib.html)

---
More tutorials: [Tidy Scripts on YouTube](https://www.youtube.com/@tidyscripts) · Subscribe for a new Python office-automation video every Monday, Wednesday and Friday.

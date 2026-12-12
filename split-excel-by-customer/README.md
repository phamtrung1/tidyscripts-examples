# Split One Big Excel File into a File per Customer with Python (pandas + openpyxl)

▶ **Video:** https://www.youtube.com/watch?v=46CuLfMa8es (published 2026-12-04)

Every month someone exports all orders into one giant spreadsheet, and someone else has to cut it into a separate file for each customer, region or sales rep. In this video we write a 30-line Python script that does it in one pass: one formatted Excel file per customer, a live total row, safe file names, and a reconciliation check that proves no order was lost or duplicated. The order data is synthetic (fixed seed), and every number on screen comes from the real run.

## Run it

```bash
pip install -r ../requirements.txt
cd split-excel-by-customer
python make_data.py
mkdir -p by_customer && python bad_name.py
python split.py
python verify.py
python chart_data.py
```

Requires pandas and openpyxl (pip install pandas openpyxl).

Every demo creates its own synthetic sample data, so you can run it safely in this folder.

## Further reading

- [pandas.DataFrame.groupby](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.groupby.html)
- [pandas.ExcelWriter](https://pandas.pydata.org/docs/reference/api/pandas.ExcelWriter.html)
- [openpyxl styles (Font, PatternFill)](https://openpyxl.readthedocs.io/en/stable/styles.html)
- [Windows file naming rules (reserved characters)](https://learn.microsoft.com/en-us/windows/win32/fileio/naming-a-file)

---
More tutorials: [Tidy Scripts on YouTube](https://www.youtube.com/@tidyscripts) · Subscribe for a new Python office-automation video every Monday, Wednesday and Friday.

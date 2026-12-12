# Validate Excel Data with Python Before You Import It (pandas)

▶ **Video:** https://www.youtube.com/watch?v=SaJ99XZy1sE (published 2027-02-05)

Before you import a spreadsheet into a CRM, accounting tool or database, check it. In this video we write a short Python validator with pandas that tests required fields, types, allowed values and duplicate IDs, then prints a summary and saves an Excel error report with the row, column and value of every problem. The data is synthetic (fixed seed) so you can reproduce every number shown.

## Run it

```bash
pip install -r ../requirements.txt
cd validate-a-spreadsheet-before-import-required
python make_data.py
python validate.py
python export_visuals.py
```

Everything runs with Python 3.12, pandas and openpyxl (pip install pandas openpyxl).

Every demo creates its own synthetic sample data, so you can run it safely in this folder.

## Further reading

- [pandas.read_excel documentation](https://pandas.pydata.org/docs/reference/api/pandas.read_excel.html)
- [pandas.to_datetime](https://pandas.pydata.org/docs/reference/api/pandas.to_datetime.html)
- [pandas.Series.duplicated](https://pandas.pydata.org/docs/reference/api/pandas.Series.duplicated.html)
- [Python re module](https://docs.python.org/3/library/re.html)
- [openpyxl documentation](https://openpyxl.readthedocs.io/en/stable/)

---
More tutorials: [Tidy Scripts on YouTube](https://www.youtube.com/@tidyscripts) · Subscribe for a new Python office-automation video every Monday, Wednesday and Friday.

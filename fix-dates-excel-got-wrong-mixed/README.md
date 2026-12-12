# Fix Dates Excel Got Wrong: Mixed Formats, Serial Numbers and Text Dates

▶ **Video:** https://www.youtube.com/watch?v=V52sAILxDMc (published 2027-02-03)

You import a spreadsheet and the date column is a mix of real dates, five-digit numbers like 45550, and text in half a dozen formats. In this video we look at exactly what is inside such a column, see what a quick pandas conversion gets wrong, and then write a small openpyxl script that turns every kind of date into a real Excel date and sets aside the cells it cannot read. The data is synthetic (fixed seed) and every number on screen comes from a real run, including a check against an answer key.

## Run it

```bash
pip install -r ../requirements.txt
cd fix-dates-excel-got-wrong-mixed
python make_data.py
python naive.py
python task.py
python visuals.py
```

Python 3.10+ with pandas and openpyxl (pip install pandas openpyxl). The cleaning script itself needs only openpyxl and the standard library.

Every demo creates its own synthetic sample data, so you can run it safely in this folder.

## Further reading

- [openpyxl: working with dates and times](https://openpyxl.readthedocs.io/en/stable/datetime.html)
- [pandas.to_datetime](https://pandas.pydata.org/docs/reference/api/pandas.to_datetime.html)
- [pandas.read_excel](https://pandas.pydata.org/docs/reference/api/pandas.read_excel.html)
- [Python datetime: strftime and strptime format codes](https://docs.python.org/3/library/datetime.html#strftime-and-strptime-format-codes)
- [Microsoft: DATE function and how Excel stores dates as serial numbers](https://support.microsoft.com/en-us/office/date-function-e36c0c8c-4104-49da-ab83-82328b832349)

---
More tutorials: [Tidy Scripts on YouTube](https://www.youtube.com/@tidyscripts) · Subscribe for a new Python office-automation video every Monday, Wednesday and Friday.

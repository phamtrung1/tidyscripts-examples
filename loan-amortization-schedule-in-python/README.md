# Amortization Schedule in Python: Build a Loan Table and Verify It Against Excel PMT

▶ **Video:** https://www.youtube.com/watch?v=X4Rq6lzkDGI (published 2026-12-29)

Need an amortization schedule in Python that you can trust? In this video we build a month-by-month loan schedule with pandas, split every payment into interest and principal, round to cents the way a ledger does, and check the result against the Excel PMT function. We also write a workbook with real PMT formulas, and test what an extra monthly payment does to the total interest. The loans are synthetic (fixed seed), and every number on screen comes from the real run. This is a learning demo, not financial advice, and real loan contracts can use different day-count and rounding rules.

## Run it

```bash
pip install -r ../requirements.txt
cd loan-amortization-schedule-in-python
python make_data.py
python task.py
head -n 7 schedule_preview.csv
ls
```

Python 3.10+, pandas and openpyxl (pip install pandas openpyxl). The schedule logic itself uses only the standard library.

Every demo creates its own synthetic sample data, so you can run it safely in this folder.

## Further reading

- [Microsoft Support: PMT function](https://support.microsoft.com/en-us/office/pmt-function-0214da64-9a63-4996-bc20-214433fa6441)
- [Python decimal module](https://docs.python.org/3/library/decimal.html)
- [pandas.DataFrame.to_excel](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.to_excel.html)
- [openpyxl documentation: simple usage and formulas](https://openpyxl.readthedocs.io/en/stable/simple_usage.html)

---
More tutorials: [Tidy Scripts on YouTube](https://www.youtube.com/@tidyscripts) · Subscribe for new Python office-automation tutorials every day.

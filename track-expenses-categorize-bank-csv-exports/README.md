# Categorize Expenses with Python: Turn Bank CSV Exports into a Spending Report

▶ **Video:** https://www.youtube.com/watch?v=36wwq96OFuE (published 2027-01-25)

Your bank and your credit card both let you download transactions as CSV, but the files never look the same, every coffee shop has a different store number in its name, and card payments show up twice. In this video we build a small pandas script that loads three months of checking and card exports, categorizes every transaction with a plain rules file you can edit in Excel, keeps transfers out of your spending, lists what it could not categorize so you can review it, and writes a three-sheet Excel workbook. The data is synthetic (generated with a fixed seed), so every number on screen is reproducible. This is a bookkeeping helper, not tax or financial advice.

## Run it

```bash
pip install -r ../requirements.txt
cd track-expenses-categorize-bank-csv-exports
python make_data.py
head -n 8 bank/card_2026_09.csv
head -n 4 bank/checking_2026_09.csv
python categorize.py
python order_gotcha.py
python add_rules.py
python categorize.py
python export_visuals.py
```

Runs with Python 3.10+, pandas and openpyxl (pip install pandas openpyxl). Rules live in rules.csv: one keyword, category and group per line.

Every demo creates its own synthetic sample data, so you can run it safely in this folder.

## Further reading

- [pandas.read_csv documentation](https://pandas.pydata.org/docs/reference/api/pandas.read_csv.html)
- [pandas.Series.str.contains (regex=False)](https://pandas.pydata.org/docs/reference/api/pandas.Series.str.contains.html)
- [pandas.to_datetime (explicit format)](https://pandas.pydata.org/docs/reference/api/pandas.to_datetime.html)
- [pandas.DataFrame.pivot_table](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.pivot_table.html)
- [pandas.ExcelWriter](https://pandas.pydata.org/docs/reference/api/pandas.ExcelWriter.html)
- [openpyxl documentation](https://openpyxl.readthedocs.io/en/stable/)

---
More tutorials: [Tidy Scripts on YouTube](https://www.youtube.com/@tidyscripts) · Subscribe for a new Python office-automation video every Monday, Wednesday and Friday.

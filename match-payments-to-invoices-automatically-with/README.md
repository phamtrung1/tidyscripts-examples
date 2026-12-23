# Match Payments to Invoices Automatically with Python (Fuzzy Matching)

▶ **Video:** https://www.youtube.com/watch?v=2F3HVv1MdWY (published 2026-12-28)

Bank payments rarely arrive with a clean invoice number. The reference is typed three different ways, the payer name is shortened or misspelled, and some payments carry no reference at all. In this video we write a small Python matcher that first looks for an invoice number with a regular expression, then falls back to fuzzy name matching (difflib) plus an exact amount check, and sends everything uncertain to a review list. It writes a three-sheet Excel workbook for the accounts receivable clerk. The data is synthetic, generated with a fixed seed, and every number on screen is the real output of the run.

## Run it

```bash
pip install -r ../requirements.txt
cd match-payments-to-invoices-automatically-with
python make_data.py
head -n 5 payments.csv
python task.py
python check.py
```

Python 3.10+, pandas and openpyxl (pip install pandas openpyxl). Fuzzy matching uses difflib from the standard library.

Every demo creates its own synthetic sample data, so you can run it safely in this folder.

## Further reading

- [difflib.SequenceMatcher](https://docs.python.org/3/library/difflib.html#difflib.SequenceMatcher)
- [re - Regular expression operations](https://docs.python.org/3/library/re.html)
- [pandas.read_csv documentation](https://pandas.pydata.org/docs/reference/api/pandas.read_csv.html)
- [pandas.ExcelWriter](https://pandas.pydata.org/docs/reference/api/pandas.ExcelWriter.html)
- [openpyxl documentation](https://openpyxl.readthedocs.io/en/stable/)

---
More tutorials: [Tidy Scripts on YouTube](https://www.youtube.com/@tidyscripts) · Subscribe for new Python office-automation tutorials every day.

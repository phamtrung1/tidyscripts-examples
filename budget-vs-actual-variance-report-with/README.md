# Budget vs Actual Variance Report in Python with pandas (Excel Output)

▶ **Video:** https://www.youtube.com/watch?v=Hj1f0A2OxKo (published 2026-12-25)

Every month finance and ops teams compare the budget with what was actually spent, usually by pasting ledger exports into a spreadsheet and fixing formulas. In this video we build the same comparison in Python with pandas: aggregate a ledger export, merge it with the budget, catch spend that has no budget line, calculate variance in dollars and percent, flag only the lines that matter, and write a formatted Excel workbook. We finish by reconciling the report back to the raw ledger. All data is synthetic, generated with a fixed seed, and every number on screen comes from the real run.

## Run it

```bash
pip install -r ../requirements.txt
cd budget-vs-actual-variance-report-with
python make_data.py
head -n 5 data/actuals.csv
head -n 4 data/budget.csv
python task.py
python check.py
```

Python 3.10+ with pandas and openpyxl (pip install pandas openpyxl). The data is synthetic.

Every demo creates its own synthetic sample data, so you can run it safely in this folder.

## Further reading

- [pandas.DataFrame.merge (how='outer', indicator=True)](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.merge.html)
- [pandas.DataFrame.groupby](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.groupby.html)
- [pandas.DataFrame.where](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.where.html)
- [pandas.ExcelWriter](https://pandas.pydata.org/docs/reference/api/pandas.ExcelWriter.html)
- [openpyxl: working with styles](https://openpyxl.readthedocs.io/en/stable/styles.html)

---
More tutorials: [Tidy Scripts on YouTube](https://www.youtube.com/@tidyscripts) · Subscribe for new Python office-automation tutorials every day.

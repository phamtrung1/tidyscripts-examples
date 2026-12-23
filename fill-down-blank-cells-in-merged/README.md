# Fill Down Blank Cells in Merged-Cell Excel Reports with Python (pandas ffill)

▶ **Video:** https://www.youtube.com/watch?v=MOmEenIx1TA (published 2026-12-28)

You export a report from your ERP or accounting system, the Region and Rep columns are merged cells, and pandas reads almost all of them as blank. In this video we use pandas ffill to fill down the blank cells in a merged-cell Excel report, but only in the columns where it is safe. We also see why a plain ffill on the whole table can quietly corrupt your totals, cross-check the result with openpyxl's merged ranges, and save a flat workbook you can sort, filter and pivot. The data is synthetic (generated with a fixed seed), so every number on screen is reproducible.

## Run it

```bash
pip install -r ../requirements.txt
cd fill-down-blank-cells-in-merged
python make_data.py
python task.py
python check.py
```

Python 3.10+, pandas and openpyxl (pip install pandas openpyxl).

Every demo creates its own synthetic sample data, so you can run it safely in this folder.

## Further reading

- [pandas.DataFrame.ffill documentation](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.ffill.html)
- [pandas.read_excel documentation](https://pandas.pydata.org/docs/reference/api/pandas.read_excel.html)
- [pandas groupby: fill missing values within groups](https://pandas.pydata.org/docs/user_guide/groupby.html)
- [openpyxl: merged cells (worksheet.merged_cells)](https://openpyxl.readthedocs.io/en/stable/api/openpyxl.worksheet.worksheet.html)

---
More tutorials: [Tidy Scripts on YouTube](https://www.youtube.com/@tidyscripts) · Subscribe for new Python office-automation tutorials every day.

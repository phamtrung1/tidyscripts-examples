# Compare Two Excel Files with Python: Find Added, Removed and Changed Rows

▶ **Video:** https://www.youtube.com/watch?v=LCJxoisb5MU (published 2026-12-25)

Someone sends you an updated spreadsheet and asks you to check what changed. Comparing row by row fails as soon as the file is sorted. In this video we build a short Python script with pandas that matches rows by a key, finds added, removed and changed rows, ignores stray spaces, and writes a four-sheet Excel report with every changed cell highlighted. The data is synthetic (generated with a fixed seed), so you can reproduce every number shown.

## Run it

```bash
pip install -r ../requirements.txt
cd detect-changes-between-two-versions-of
python make_data.py
python task.py
python check.py
```

Runs with Python 3.10+, pandas and openpyxl (pip install pandas openpyxl).

Every demo creates its own synthetic sample data, so you can run it safely in this folder.

## Further reading

- [pandas.read_excel documentation](https://pandas.pydata.org/docs/reference/api/pandas.read_excel.html)
- [pandas.DataFrame.set_index](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.set_index.html)
- [pandas.Index.difference](https://pandas.pydata.org/docs/reference/api/pandas.Index.difference.html)
- [pandas.DataFrame.compare](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.compare.html)
- [pandas.ExcelWriter](https://pandas.pydata.org/docs/reference/api/pandas.ExcelWriter.html)
- [openpyxl documentation (cell styles and fills)](https://openpyxl.readthedocs.io/en/stable/styles.html)

---
More tutorials: [Tidy Scripts on YouTube](https://www.youtube.com/@tidyscripts) · Subscribe for new Python office-automation tutorials every day.

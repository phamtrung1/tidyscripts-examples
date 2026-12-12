# Combine 12 Messy CSV Files into One Excel Report with Python (pandas)

▶ **Video:** https://www.youtube.com/watch?v=XWUHNCUTQ94 (published 2026-11-24)

Every month someone sends you a CSV export, and every month the headers are slightly different, the amounts have dollar signs, the regions are typed three different ways, and a few rows appear twice. In this video we write one short Python script with pandas that loads all 12 files, cleans them, removes duplicates and writes a formatted Excel report with three sheets. The data is synthetic (generated with a fixed seed) so you can reproduce every number shown.

## Run it

```bash
pip install -r ../requirements.txt
cd csv-to-excel-report
python make_data.py
head -n 6 data/sales_2025_03.csv
python report.py
python export_visuals.py
python simulate_new_header.py
```

Everything runs with Python 3.12, pandas and openpyxl (pip install pandas openpyxl).

Every demo creates its own synthetic sample data, so you can run it safely in this folder.

## Further reading

- [pandas.read_csv documentation](https://pandas.pydata.org/docs/reference/api/pandas.read_csv.html)
- [pandas.to_datetime (format='mixed')](https://pandas.pydata.org/docs/reference/api/pandas.to_datetime.html)
- [pandas.DataFrame.drop_duplicates](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.drop_duplicates.html)
- [pandas.ExcelWriter](https://pandas.pydata.org/docs/reference/api/pandas.ExcelWriter.html)
- [openpyxl worksheet docs](https://openpyxl.readthedocs.io/en/stable/)

---
More tutorials: [Tidy Scripts on YouTube](https://www.youtube.com/@tidyscripts) · Subscribe for a new Python office-automation video every Monday, Wednesday and Friday.

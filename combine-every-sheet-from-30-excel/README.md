# Combine Every Sheet from 30 Excel Workbooks into One Table with Python

▶ **Video:** https://www.youtube.com/watch?v=jOxIvSxmSH4 (published 2027-02-17)

Thirty branch workbooks, each with several sheets, different column names, and a few title rows in the way. In this video we write one short Python script with pandas that reads every sheet of every workbook, finds the real header row, standardizes the columns, skips the summary and empty tabs, and writes one master table. Then we check the result against the totals the workbooks state themselves. The data is synthetic (generated with a fixed seed) so you can reproduce every number shown.

## Run it

```bash
pip install -r ../requirements.txt
cd combine-every-sheet-from-30-excel
python make_data.py
python task.py
python export_visuals.py
head -n 4 master_preview.csv
```

Everything runs with Python 3.12, pandas and openpyxl (pip install pandas openpyxl).

Every demo creates its own synthetic sample data, so you can run it safely in this folder.

## Further reading

- [pandas.read_excel documentation (sheet_name=None)](https://pandas.pydata.org/docs/reference/api/pandas.read_excel.html)
- [pandas.concat documentation](https://pandas.pydata.org/docs/reference/api/pandas.concat.html)
- [pandas.DataFrame.to_excel documentation](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.to_excel.html)
- [pandas.DataFrame.rename documentation](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.rename.html)
- [openpyxl documentation](https://openpyxl.readthedocs.io/en/stable/)

---
More tutorials: [Tidy Scripts on YouTube](https://www.youtube.com/@tidyscripts) · Subscribe for a new Python office-automation video every Monday, Wednesday and Friday.

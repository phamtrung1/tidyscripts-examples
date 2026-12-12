# JSON to Excel in Python: Flatten Nested Exports with pandas json_normalize

▶ **Video:** https://www.youtube.com/watch?v=FXtyxSk_vkU (published 2027-02-15)

Web apps love to export JSON, and JSON does not fit in a spreadsheet: customers are nested inside orders, items are lists, and some keys are simply missing. In this video we use pandas json_normalize to turn a messy nested export into two clean Excel sheets, one row per order and one row per line item. The data is synthetic (generated with a fixed seed) so you can reproduce every number shown.

## Run it

```bash
pip install -r ../requirements.txt
cd flatten-messy-json-exports-into-a
python make_data.py
head -n 14 export.json
python task.py
python export_visuals.py
```

Everything runs with Python 3.12, pandas and openpyxl (pip install pandas openpyxl).

Every demo creates its own synthetic sample data, so you can run it safely in this folder.

## Further reading

- [pandas.json_normalize documentation](https://pandas.pydata.org/docs/reference/api/pandas.json_normalize.html)
- [pandas.DataFrame.to_excel](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.to_excel.html)
- [pandas.ExcelWriter](https://pandas.pydata.org/docs/reference/api/pandas.ExcelWriter.html)
- [Python json module](https://docs.python.org/3/library/json.html)
- [openpyxl documentation](https://openpyxl.readthedocs.io/en/stable/)

---
More tutorials: [Tidy Scripts on YouTube](https://www.youtube.com/@tidyscripts) · Subscribe for a new Python office-automation video every Monday, Wednesday and Friday.

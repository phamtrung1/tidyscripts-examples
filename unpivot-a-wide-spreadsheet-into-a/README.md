# Unpivot a Wide Spreadsheet into a Tidy Table with pandas melt

▶ **Video:** https://www.youtube.com/watch?v=ErpZRnJpfsE (published 2027-02-10)

Reports often arrive wide: one row per store and one column per month, with a Total column and a Total row bolted on. That layout is fine to read but awkward to filter, group or chart. In this video we use pandas melt to unpivot a wide Excel sheet into a tidy table with one row per store and month, check that no money was lost on the way, deal with blank and text cells, and pivot back to prove the round trip. The data is synthetic (generated with a fixed seed) so you can reproduce every number shown.

## Run it

```bash
pip install -r ../requirements.txt
cd unpivot-a-wide-spreadsheet-into-a
python make_data.py
python task.py
python export_visuals.py
head -n 4 tidy_sales.csv
```

Everything runs with Python 3.10+, pandas and openpyxl (pip install pandas openpyxl).

Every demo creates its own synthetic sample data, so you can run it safely in this folder.

## Further reading

- [pandas.DataFrame.melt](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.melt.html)
- [pandas.DataFrame.pivot](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.pivot.html)
- [pandas.read_excel (header, na_values)](https://pandas.pydata.org/docs/reference/api/pandas.read_excel.html)
- [pandas.to_numeric](https://pandas.pydata.org/docs/reference/api/pandas.to_numeric.html)
- [pandas user guide: Reshaping and pivot tables](https://pandas.pydata.org/docs/user_guide/reshaping.html)

---
More tutorials: [Tidy Scripts on YouTube](https://www.youtube.com/@tidyscripts) · Subscribe for a new Python office-automation video every Monday, Wednesday and Friday.

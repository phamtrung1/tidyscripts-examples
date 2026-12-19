# Pandas: Split Comma Separated Values into Rows (explode a Survey Column)

▶ **Video:** https://www.youtube.com/watch?v=U1Z4_oVAEfo (published 2026-12-27)

Survey exports and tag columns often cram several answers into one cell: Excel, Python; SQL / Tableau. You cannot count or filter that. In this video we use pandas str.split and DataFrame.explode to split comma separated values into rows, clean the spaces, casing and repeated answers, and then count respondents per tool. The data is synthetic (generated with a fixed seed) so you can reproduce every number shown.

## Run it

```bash
pip install -r ../requirements.txt
cd explode-a-cell-with-multiple-values
python make_data.py
head -n 6 survey.csv
python task.py
python export_visuals.py
head -n 6 survey_long.csv
```

Everything runs with Python 3.12 and pandas (pip install pandas).

Every demo creates its own synthetic sample data, so you can run it safely in this folder.

## Further reading

- [pandas.DataFrame.explode documentation](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.explode.html)
- [pandas.Series.str.split documentation](https://pandas.pydata.org/docs/reference/api/pandas.Series.str.split.html)
- [pandas.DataFrame.drop_duplicates](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.drop_duplicates.html)
- [pandas.DataFrame.pivot_table](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.pivot_table.html)

---
More tutorials: [Tidy Scripts on YouTube](https://www.youtube.com/@tidyscripts) · Subscribe for new Python office-automation tutorials every day.

# Build an Excel Dashboard with Python: Pivot Tables, Charts and KPIs (pandas + openpyxl)

▶ **Video:** https://www.youtube.com/watch?v=Il4vcO7SmME (published 2027-01-29)

Every month someone rebuilds the same Excel dashboard: refresh the pivot tables, fix the chart ranges, format the numbers. In this video we generate the whole thing with Python: pandas pivot tables for revenue by region and by month, KPI cells, a bar chart and a line chart created with openpyxl, number formats, and a data sheet with a filter and a frozen header row. We hit two real gotchas on camera: pandas pivot_table averaging instead of summing by default, and a 'grand total' row that would wreck the chart if it is included in the range. All sales in the demo are fictional; every number on screen is the real output.

## Run it

```bash
pip install -r ../requirements.txt
cd excel-dashboard
python make_sales.py
python pivot_gotcha.py
python margins_gotcha.py
python dashboard.py
python check_dashboard.py
```

Requires pandas and openpyxl (pip install pandas openpyxl). Charts created by openpyxl are drawn by Excel when the file is opened.

Every demo creates its own synthetic sample data, so you can run it safely in this folder.

## Further reading

- [pandas.pivot_table (aggfunc default is 'mean')](https://pandas.pydata.org/docs/reference/api/pandas.pivot_table.html)
- [openpyxl: Charts](https://openpyxl.readthedocs.io/en/stable/charts/introduction.html)
- [pandas.ExcelWriter](https://pandas.pydata.org/docs/reference/api/pandas.ExcelWriter.html)
- [openpyxl: Worksheet freeze_panes and auto_filter](https://openpyxl.readthedocs.io/en/stable/api/openpyxl.worksheet.worksheet.html)

---
More tutorials: [Tidy Scripts on YouTube](https://www.youtube.com/@tidyscripts) · Subscribe for a new Python office-automation video every Monday, Wednesday and Friday.

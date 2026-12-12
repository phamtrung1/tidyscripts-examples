# Find Errors in Excel with Python: Outliers, Duplicates and Broken Totals (pandas)

▶ **Video:** https://www.youtube.com/watch?v=m6gBuwJc7GM (published 2027-01-18)

A price with one zero too many, an invoice entered twice, a total with two digits swapped: these are the errors someone else always seems to spot first. In this video we write a short Python script with pandas and openpyxl that checks every row of an expense sheet against explicit rules, finds outliers per category with the median-based modified z-score, and writes a review copy with every suspicious row highlighted and explained. We also show why the classic z-score can miss outliers in small groups, why money must be compared with a tolerance, and what this kind of check cannot catch. The data is synthetic (fixed seed), so every result on screen is reproducible.

## Run it

```bash
pip install -r ../requirements.txt
cd detect-outliers-and-errors-in-spreadsheets
python make_data.py
python peek.py
python exact_match.py
python zscore_vs_mad.py
python find_errors.py
python export_visuals.py
```

Everything runs with Python 3.10+, pandas and openpyxl (pip install pandas openpyxl).

Every demo creates its own synthetic sample data, so you can run it safely in this folder.

## Further reading

- [pandas.read_excel](https://pandas.pydata.org/docs/reference/api/pandas.read_excel.html)
- [pandas.to_numeric](https://pandas.pydata.org/docs/reference/api/pandas.to_numeric.html)
- [pandas.DataFrame.duplicated](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.duplicated.html)
- [pandas GroupBy.transform](https://pandas.pydata.org/docs/reference/api/pandas.core.groupby.DataFrameGroupBy.transform.html)
- [openpyxl: working with styles (PatternFill)](https://openpyxl.readthedocs.io/en/stable/styles.html)
- [NIST/SEMATECH e-Handbook: Detection of Outliers (modified Z-score)](https://www.itl.nist.gov/div898/handbook/eda/section3/eda35h.htm)
- [Python tutorial: Floating-Point Arithmetic, Issues and Limitations](https://docs.python.org/3/tutorial/floatingpoint.html)
- [Microsoft Support: SUM function](https://support.microsoft.com/en-us/office/sum-function-043e1c7d-7726-4e80-8f32-07b23e057f89)

---
More tutorials: [Tidy Scripts on YouTube](https://www.youtube.com/@tidyscripts) · Subscribe for a new Python office-automation video every Monday, Wednesday and Friday.

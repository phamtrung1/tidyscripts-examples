# Compare Two Excel Files and Highlight Every Change with Python (pandas + openpyxl)

▶ **Video:** https://www.youtube.com/watch?v=5WuTjZJFP-M (published 2026-12-11)

A supplier sends a new version of their price list, and you need to know exactly what changed: which prices moved, which products are new, which were dropped. Comparing cell by cell sounds right, but one inserted row makes almost every cell look different. In this video we compare the two files by a key column instead, list every real change, and save a copy of the new file with changed cells highlighted in yellow and new rows in green. The price lists are synthetic, and every result on screen is the real output.

## Run it

```bash
pip install -r ../requirements.txt
cd compare-excel-files
python make_versions.py
python naive_compare.py
python compare.py
python check_highlights.py
python float_check.py
```

Requires pandas and openpyxl (pip install pandas openpyxl).

Every demo creates its own synthetic sample data, so you can run it safely in this folder.

## Further reading

- [pandas.DataFrame.set_index](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.set_index.html)
- [pandas Index.difference / intersection](https://pandas.pydata.org/docs/reference/api/pandas.Index.difference.html)
- [pandas.isna (missing values)](https://pandas.pydata.org/docs/reference/api/pandas.isna.html)
- [openpyxl: PatternFill and cell styles](https://openpyxl.readthedocs.io/en/stable/styles.html)

---
More tutorials: [Tidy Scripts on YouTube](https://www.youtube.com/@tidyscripts) · Subscribe for a new Python office-automation video every Monday, Wednesday and Friday.

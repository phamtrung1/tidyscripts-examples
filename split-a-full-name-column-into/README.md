# Split a Full Name Column into First and Last Name Correctly in Python (pandas)

▶ **Video:** https://www.youtube.com/watch?v=v4mzB3byls0 (published 2026-12-26)

A CRM export keeps every name in one column: some as 'King, Wei', some with Dr. in front, some in ALL CAPS, some with a PhD at the end. The popular one-liner, str.split on a space, gets 161 of 400 rows right in our test. In this video we build a short rule-based splitter in Python and pandas that handles comma order, middle names, titles, suffixes, credentials, surname particles like 'de la Cruz', stray spaces and shouting names, and flags single names for manual review. The data is synthetic (fixed seed) and comes with an answer key, so every accuracy number on screen is measured, not guessed.

## Run it

```bash
pip install -r ../requirements.txt
cd split-a-full-name-column-into
python make_data.py
head -n 8 contacts.csv
python naive.py
python task.py
python export_visuals.py
```

Python 3.10+ and pandas (pip install pandas). The splitter itself uses only the standard library.

Every demo creates its own synthetic sample data, so you can run it safely in this folder.

## Further reading

- [pandas.Series.str.split documentation](https://pandas.pydata.org/docs/reference/api/pandas.Series.str.split.html)
- [pandas.read_csv (dtype and keep_default_na)](https://pandas.pydata.org/docs/reference/api/pandas.read_csv.html)
- [pandas.concat](https://pandas.pydata.org/docs/reference/api/pandas.concat.html)
- [Python str.split, str.title and str.isupper](https://docs.python.org/3/library/stdtypes.html#string-methods)
- [pandas.read_excel and DataFrame.to_excel](https://pandas.pydata.org/docs/reference/api/pandas.read_excel.html)

---
More tutorials: [Tidy Scripts on YouTube](https://www.youtube.com/@tidyscripts) · Subscribe for new Python office-automation tutorials every day.

# VLOOKUP vs pandas merge: Join Spreadsheets Without Silent Errors (Python)

▶ **Video:** https://www.youtube.com/watch?v=HZtovgGmq1M (published 2026-12-16)

Looking up customer details for a list of orders is the classic VLOOKUP job, and it has two quiet failure modes: a duplicate key in the lookup table, and keys that look the same but are not, like a trailing space. In this video we reproduce both with real data, see how a careless pandas merge can inflate totals by more than 20 percent, and then build a safe merge that cleans the keys, resolves duplicates on purpose, refuses to run if the lookup table is ambiguous, and reports every order it could not match. The data is synthetic; the VLOOKUP behaviour is simulated in Python and labelled as such; every result on screen is the real output.

## Run it

```bash
pip install -r ../requirements.txt
cd vlookup-vs-merge
python make_data.py
python first_match.py
python merge_naive.py
python merge_safe.py
```

Requires pandas and openpyxl (pip install pandas openpyxl). VLOOKUP's first-match rule is reproduced in Python for illustration, not run in Excel.

Every demo creates its own synthetic sample data, so you can run it safely in this folder.

## Further reading

- [Microsoft Support: VLOOKUP function](https://support.microsoft.com/en-us/office/vlookup-function-0bbc8083-26fe-4963-8ab8-93a18ad188a1)
- [pandas.DataFrame.merge (validate, indicator)](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.merge.html)
- [pandas.DataFrame.drop_duplicates](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.drop_duplicates.html)
- [pandas string methods (str.strip, str.upper)](https://pandas.pydata.org/docs/user_guide/text.html)

---
More tutorials: [Tidy Scripts on YouTube](https://www.youtube.com/@tidyscripts) · Subscribe for a new Python office-automation video every Monday, Wednesday and Friday.

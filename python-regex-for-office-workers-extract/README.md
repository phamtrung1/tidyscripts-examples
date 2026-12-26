# Python Regex Tutorial for Office Work: Extract IDs, Dates and Amounts

▶ **Video:** https://www.youtube.com/watch?v=qdq7cMTiwUQ (published 2026-12-31)

In this Python regex tutorial for office workers we take a pile of messy notes and emails and pull out invoice IDs, due dates and dollar amounts with the re module. You will learn how to write a pattern for an ID, how to handle amounts written three different ways, how to match dates in three formats, and how to put the results into a pandas table and an Excel file. The notes are synthetic (generated with a fixed seed) so every number in the video is reproducible. We also cover what regex cannot do, like guessing an amount that is not in the text or telling 03/04/2025 apart from 3 April.

## Run it

```bash
pip install -r ../requirements.txt
cd python-regex-for-office-workers-extract
python make_data.py
head -n 3 inbox_notes.txt
python task.py
python export_visuals.py
```

Everything runs with Python 3.12, pandas and openpyxl (pip install pandas openpyxl). The re module is part of the standard library.

Every demo creates its own synthetic sample data, so you can run it safely in this folder.

## Further reading

- [Python re module documentation](https://docs.python.org/3/library/re.html)
- [Python Regular Expression HOWTO](https://docs.python.org/3/howto/regex.html)
- [pandas.to_datetime](https://pandas.pydata.org/docs/reference/api/pandas.to_datetime.html)
- [pandas.DataFrame.to_excel](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.to_excel.html)

---
More tutorials: [Tidy Scripts on YouTube](https://www.youtube.com/@tidyscripts) · Subscribe for new Python office-automation tutorials every day.

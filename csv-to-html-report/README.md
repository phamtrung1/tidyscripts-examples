# Turn a CSV into a Clean HTML Report You Can Email (Python, No Extra Libraries)

▶ **Video:** https://www.youtube.com/watch?v=t4Kb9k6EnkI (published 2026-12-18)

Every Monday someone pastes last week's numbers into an email. In this video we turn a CSV of support tickets into a small, self-contained HTML report with headline numbers, a summary table and simple bar charts, using pandas and plain HTML with inline styles so it survives email clients. We check that the file has no external images or links, look at the real rendered result, and fix a real bug on the way: integers that showed up as 138.0. The ticket data is synthetic; every result on screen is the real output.

## Run it

```bash
pip install -r ../requirements.txt
cd csv-to-html-report
python make_data.py
head -n 4 tickets_week47.csv
python report.py
python check_html.py
```

Requires pandas (pip install pandas). The report uses inline styles only, because many email clients ignore or strip <style> blocks and block external images.

Every demo creates its own synthetic sample data, so you can run it safely in this folder.

## Further reading

- [pandas: named aggregation with groupby().agg](https://pandas.pydata.org/docs/user_guide/groupby.html#named-aggregation)
- [pandas.DataFrame.itertuples](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.itertuples.html)
- [pandas.DataFrame.iterrows (notes on dtypes)](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.iterrows.html)
- [Can I email: CSS support in email clients](https://www.caniemail.com/)

---
More tutorials: [Tidy Scripts on YouTube](https://www.youtube.com/@tidyscripts) · Subscribe for a new Python office-automation video every Monday, Wednesday and Friday.

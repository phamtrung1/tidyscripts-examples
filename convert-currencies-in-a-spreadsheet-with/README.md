# Currency Conversion in pandas: Convert a Spreadsheet to USD with a Rates Table

▶ **Video:** https://www.youtube.com/watch?v=_OChA_7LdBQ (published 2026-12-26)

Currency conversion in pandas, done properly: a sales export in six currencies is converted to US dollars with a monthly rates table. We clean the currency codes, merge each order with the rate for its own month, flag orders that have no rate instead of guessing, build a summary by currency and region, and write a formatted Excel workbook. The data is synthetic (fixed seed), every number on screen is the real output of the run, and the video is upfront about the limits of monthly average rates.

## Run it

```bash
pip install -r ../requirements.txt
cd convert-currencies-in-a-spreadsheet-with
python make_data.py
head -n 4 sales.csv
head -n 4 rates.csv
python task.py
python export_visuals.py
```

Python 3.10+ with pandas and openpyxl (pip install pandas openpyxl). Rates in the demo are synthetic, not real market data.

Every demo creates its own synthetic sample data, so you can run it safely in this folder.

## Further reading

- [pandas.DataFrame.merge (validate and indicator options)](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.merge.html)
- [pandas.DataFrame.groupby](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.groupby.html)
- [pandas.ExcelWriter](https://pandas.pydata.org/docs/reference/api/pandas.ExcelWriter.html)
- [pandas Series.str.upper and str.strip](https://pandas.pydata.org/docs/reference/api/pandas.Series.str.upper.html)
- [openpyxl documentation](https://openpyxl.readthedocs.io/en/stable/)
- [ECB euro foreign exchange reference rates (an example of a public rates source)](https://www.ecb.europa.eu/stats/policy_and_exchange_rates/euro_reference_exchange_rates/html/index.en.html)

---
More tutorials: [Tidy Scripts on YouTube](https://www.youtube.com/@tidyscripts) · Subscribe for new Python office-automation tutorials every day.
